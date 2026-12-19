"""Build editable draw.io diagrams and report images from the reviewed use cases."""
from pathlib import Path
import math
import textwrap
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
FONT = 'C:/Windows/Fonts/arial.ttf'
BOLD = 'C:/Windows/Fonts/arialbd.ttf'
PAGES = []

def page(name, actors, cases, notes, inheritance=(), relations=()):
    PAGES.append(dict(name=name, actors=actors, cases=cases, notes=notes,
                      inheritance=inheritance, relations=relations))

U = ('user', 'Người dùng\nđã đăng nhập')
V = ('viewer', 'Viewer\n(người xem)')
M = ('member', 'Member\n(thành viên)')
L = ('leader', 'Leader\n(trưởng nhóm)')
O = ('owner', 'Owner\n(chủ bảng)')
A = ('admin', 'Admin\n(quản trị hệ thống)')
CHAIN = [('viewer', 'user'), ('member', 'viewer'), ('leader', 'member'), ('owner', 'leader')]

page('01 - Tổng quát', [('guest', 'Khách'), U, V, M, L, O, A], [
    ('auth', 'Đăng ký / Đăng nhập', ['guest']),
    ('personal', 'Quản lý hồ sơ / Đăng xuất', ['user']),
    ('boards', 'Xem danh sách / Tạo bảng', ['user']),
    ('invites', 'Xem và phản hồi lời mời', ['user']),
    ('read', 'Xem bảng, thành viên và thẻ', ['viewer']),
    ('content', 'Thêm, sửa, xóa danh sách;\nthêm, sửa, di chuyển thẻ', ['member']),
    ('collab', 'Mời thành viên / Giao việc /\nBình luận / Đính kèm tệp', ['member']),
    ('manage', 'Sửa thông tin bảng / Gỡ thành viên /\nĐặt hạn / Xóa thẻ / Gỡ giao việc', ['leader']),
    ('slides', 'Tạo và xuất slide từ tài liệu', ['leader', 'admin']),
    ('delete', 'Xóa bảng', ['owner']),
    ('zalo', 'Bật / Tắt trợ lý Zalo cho bảng', ['owner']),
    ('console', 'Theo dõi và quản trị toàn hệ thống', ['admin']),
], [
    'Sơ đồ tổng quát: các nhóm chức năng được phân rã ở trang 02–06.',
    'Tam giác rỗng trỏ về actor tổng quát. Actor chuyên biệt kế thừa các UC của actor tổng quát.',
    'Vai trò Owner/Leader/Member/Viewer được xác định riêng trên từng bảng.',
    'Admin không tự có quyền vào mọi bảng; chức năng slide vẫn yêu cầu là thành viên của bảng.',
], CHAIN + [('admin', 'user')])

page('02 - Tài khoản', [('guest', 'Khách'), U, ('github', 'GitHub\n(dịch vụ ngoài)'),
                           ('email', 'Dịch vụ email\n(dịch vụ ngoài)')], [
    ('signup', 'Đăng ký bằng email', ['guest']),
    ('email_login', 'Đăng nhập bằng mã email', ['guest']),
    ('verify', 'Kiểm tra mã xác thực email', []),
    ('send', 'Yêu cầu gửi mã xác thực email', ['guest', 'email']),
    ('github_login', 'Đăng nhập bằng GitHub', ['guest', 'github']),
    ('profile', 'Xem / Cập nhật hồ sơ cá nhân', ['user']),
    ('logout', 'Đăng xuất', ['user']),
], [
    'Luồng email: nhập email → yêu cầu gửi mã → nhập mã → đăng ký hoặc đăng nhập.',
    'Đăng ký thành công: giao diện chuyển về đăng nhập; người dùng yêu cầu mã mới để đăng nhập.',
    'Luồng GitHub: chuyển đến GitHub → xác thực → quay về ứng dụng → tạo phiên đăng nhập.',
    'Hệ thống hiện không có mật khẩu, quên mật khẩu hoặc đổi mật khẩu.',
], relations=[('signup', 'verify', 'include'), ('email_login', 'verify', 'include')])

page('03 - Bảng và thành viên', [U, V, M, L, O], [
    ('list', 'Xem danh sách bảng của mình', ['user']),
    ('create', 'Tạo bảng', ['user']),
    ('pending', 'Xem lời mời đang chờ', ['user']),
    ('resolve', 'Chấp nhận / Từ chối lời mời', ['user']),
    ('view', 'Xem bảng và cập nhật trực tiếp', ['viewer']),
    ('members', 'Xem thành viên và vai trò', ['viewer']),
    ('invite', 'Mời thành viên và chọn vai trò', ['member']),
    ('settings', 'Sửa tên / Mô tả bảng', ['leader']),
    ('remove', 'Gỡ thành viên khỏi bảng', ['leader']),
    ('delete', 'Xóa bảng và nội dung thuộc bảng', ['owner']),
    ('toggle', 'Bật / Tắt trợ lý Zalo cho bảng', ['owner']),
], [
    'Tạo bảng → người tạo trở thành Owner. Lời mời phải được chấp nhận trước khi người nhận có quyền vào bảng.',
    'Member chỉ mời vai trò Member/Viewer; Owner và Leader được mời thêm vai trò Leader.',
    'Leader chỉ gỡ Member/Viewer; Owner được gỡ cả Leader. Không gỡ Owner và không tự gỡ mình.',
    'Hiện chưa có rời bảng, chuyển chủ bảng hoặc đổi vai trò của thành viên sau khi đã tham gia.',
], CHAIN)

page('04 - Danh sách và thẻ', [V, M, L, O], [
    ('lists', 'Xem danh sách và các thẻ', ['viewer']),
    ('detail', 'Xem chi tiết thẻ / Bình luận / Tệp', ['viewer']),
    ('preview', 'Xem trước tệp đính kèm', ['viewer']),
    ('list_edit', 'Thêm / Sửa / Xóa danh sách', ['member']),
    ('task_edit', 'Thêm / Sửa nội dung thẻ', ['member']),
    ('move', 'Di chuyển thẻ / Đổi trạng thái', ['member']),
    ('assign', 'Giao việc cho thành viên bảng', ['member']),
    ('comment', 'Thêm / Xóa bình luận', ['member']),
    ('attach', 'Thêm / Xóa tệp đính kèm', ['member']),
    ('deadline', 'Đặt / Sửa / Xóa hạn hoàn thành', ['leader']),
    ('unassign', 'Gỡ thành viên được giao việc', ['leader']),
    ('delete', 'Xóa thẻ', ['leader']),
], [
    'Thuật ngữ báo cáo: Danh sách tương ứng collection cards; Thẻ công việc tương ứng collection tasks.',
    'Member xóa được bình luận do mình viết; Owner/Leader xóa được mọi bình luận trong bảng.',
    'Di chuyển thẻ diễn ra trên bảng; không bắt buộc mở chi tiết. Chỉ di chuyển giữa danh sách cùng bảng.',
    'Xóa danh sách sẽ xóa các thẻ bên trong. Hiện chưa có sắp xếp/di chuyển vị trí danh sách.',
    'Khi sửa thẻ, Member được cập nhật danh sách người được giao; thao tác gỡ giao việc riêng dành Owner/Leader.',
], [('member', 'viewer'), ('leader', 'member'), ('owner', 'leader')])

page('05 - Tạo slide', [L, O, A], [
    ('sources', 'Xem và chọn tài liệu nguồn của bảng', ['leader', 'admin']),
    ('outline', 'Tạo dàn ý slide từ tài liệu đã chọn', ['leader', 'admin']),
    ('review', 'Xem / Chỉnh sửa dàn ý slide', ['leader', 'admin']),
    ('export', 'Xuất và tải tệp PowerPoint', ['leader', 'admin']),
], [
    'Tiền điều kiện: đã đăng nhập, có quyền truy cập bảng và là Owner/Leader hoặc Admin.',
    'Luồng chính: chọn tài liệu → tạo dàn ý → xem/chỉnh sửa → xuất PowerPoint.',
    'Tài liệu nguồn lấy từ tệp đính kèm của các thẻ trong bảng; việc đọc được phụ thuộc định dạng tệp.',
    'Xuất PowerPoint sử dụng dàn ý đã duyệt, không bắt buộc tạo lại dàn ý bằng AI.',
], [('owner', 'leader')])

page('06 - Quản trị và Zalo', [A, ('group', 'Người dùng\ntrong nhóm Zalo'),
                                 ('scheduler', 'Bộ lập lịch\nngoài hệ thống'),
                                 ('zalo', 'Dịch vụ Zalo\n(dịch vụ ngoài)')], [
    ('overview', 'Xem thống kê tổng quan hệ thống', ['admin']),
    ('accounts', 'Xem tài khoản và khối lượng công việc', ['admin']),
    ('allwork', 'Xem bảng / Tìm và lọc thẻ toàn hệ thống', ['admin']),
    ('delete', 'Xóa bảng / Thẻ toàn hệ thống', ['admin']),
    ('mail', 'Kiểm tra email / Gửi email thử', ['admin']),
    ('status', 'Kiểm tra kết nối và thử trợ lý Zalo', ['admin']),
    ('preview', 'Xem trước báo cáo tiến độ Zalo', ['admin']),
    ('report', 'Gửi báo cáo tiến độ qua Zalo', ['admin', 'scheduler', 'zalo']),
    ('ask', 'Hỏi đáp tiến độ công việc qua Zalo', ['group', 'zalo']),
    ('notify', 'Nhận thông báo thay đổi công việc\nqua nhóm Zalo', ['group', 'zalo']),
], [
    'Admin hệ thống xác định qua cấu hình ADMIN_EMAILS, độc lập với các vai trò trong bảng.',
    'Bộ lập lịch ngoài gọi API gửi báo cáo bằng bí mật tích hợp; máy chủ cũng có lịch gửi tự động nội bộ.',
    'Zalo chỉ tổng hợp dữ liệu các bảng đã bật trợ lý; người trong nhóm Zalo không mặc nhiên là thành viên bảng.',
    'Thông báo phát sinh theo sự kiện và cấu hình; không coi phát thông báo là một bước người dùng thao tác.',
])

def font(size=21, bold=False):
    return ImageFont.truetype(BOLD if bold else FONT, size)

def wrapped(text, width=84):
    return '\n'.join('\n'.join(textwrap.wrap(line, width=width)) for line in text.split('\n'))

def build():
    mxfile = ET.Element('mxfile', host='app.diagrams.net', type='device')
    images = []
    for number, data in enumerate(PAGES, 1):
        cases, actors = data['cases'], data['actors']
        area = max(650, len(cases) * 100 + 40)
        note_text = '\n\n'.join(data['notes'])
        note_lines = wrapped(note_text, 60).count('\n') + 1
        height = area + note_lines * 26 + 200
        diagram = ET.SubElement(mxfile, 'diagram', id=f'page-{number}', name=data['name'])
        model = ET.SubElement(diagram, 'mxGraphModel', dx='1500', dy=str(height), grid='1',
                              gridSize='10', page='1', pageWidth='1500', pageHeight=str(height))
        root = ET.SubElement(model, 'root')
        ET.SubElement(root, 'mxCell', id='0')
        ET.SubElement(root, 'mxCell', id='1', parent='0')
        img = Image.new('RGB', (1500, height), 'white')
        draw = ImageDraw.Draw(img)
        coords = {}

        def vertex(id_, label, style, x, y, w, h):
            assert id_ not in coords
            cell = ET.SubElement(root, 'mxCell', id=id_, value=label, style=style,
                                 vertex='1', parent='1')
            ET.SubElement(cell, 'mxGeometry', x=str(x), y=str(y), width=str(w), height=str(h), **{'as':'geometry'})
            coords[id_] = (x, y, w, h)

        vertex('boundary', 'LuluTrello — ' + data['name'],
               'rounded=0;fillColor=none;verticalAlign=top;spacingTop=14;fontSize=22;fontStyle=1;fontFamily=Arial;',
               390, 20, 720, height-40)
        draw.rectangle((390, 20, 1110, height-20), outline='#273443', width=2)
        draw.text((750, 53), 'LuluTrello — ' + data['name'], font=font(23, True), fill='#16283d', anchor='mm')

        # Keep human roles to the left and external actors to the right.
        external_ids = {'github', 'email', 'group', 'scheduler', 'zalo'}
        left = [a for a in actors if a[0] not in external_ids]
        right = [a for a in actors if a[0] in external_ids]
        for side, items in [('left', left), ('right', right)]:
            for i, (id_, label) in enumerate(items):
                x = 135 if side == 'left' else 1265
                y = 120 + (area-200) * i / max(1, len(items)-1)
                vertex(id_, label, 'shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;fontSize=20;fontFamily=Arial;fillColor=#ffffff;',
                       x, y, 50, 85)
                cx = x+25
                draw.ellipse((cx-13,y,cx+13,y+26), outline='#172c43', width=2)
                draw.line((cx,y+26,cx,y+59), fill='#172c43', width=2)
                draw.line((cx-23,y+39,cx+23,y+39), fill='#172c43', width=2)
                draw.line((cx,y+59,cx-22,y+84), fill='#172c43', width=2)
                draw.line((cx,y+59,cx+22,y+84), fill='#172c43', width=2)
                draw.multiline_text((cx,y+92), label, font=font(20), fill='#172c43', anchor='ma', align='center', spacing=4)
        for i, (id_, label, _) in enumerate(cases):
            y = 105 + 100*i
            vertex(id_, label, 'ellipse;whiteSpace=wrap;fontFamily=Arial;fontSize=20;fillColor=#ffffff;strokeColor=#273443;',
                   515, y, 470, 76)

        edge_count = 0
        def edge(source, target, kind='association'):
            nonlocal edge_count
            assert source in coords and target in coords
            edge_count += 1
            style = 'edgeStyle=orthogonalEdgeStyle;rounded=0;endArrow=none;strokeColor=#52677b;'
            label = ''
            sx,sy,sw,sh = coords[source]
            tx,ty,tw,th = coords[target]
            if kind == 'generalization':
                style += 'endArrow=block;endFill=0;'
                points = [(sx,sy+sh/2),(65,sy+sh/2),(65,ty+th/2),(tx,ty+th/2)]
            elif kind == 'include':
                style += 'dashed=1;endArrow=open;endFill=0;fontSize=18;labelBackgroundColor=#ffffff;'
                label = '«include»'
                points = [(sx+sw,sy+sh/2),(1050,sy+sh/2),(1050,ty+th/2),(tx+tw,ty+th/2)]
            else:
                if sx > tx:
                    points = [(sx,sy+sh/2),(tx+tw,ty+th/2)]
                else:
                    points = [(sx+sw,sy+sh/2),(tx,ty+th/2)]
                style = style.replace('orthogonalEdgeStyle', 'none')
            cell = ET.SubElement(root, 'mxCell', id=f'edge-{edge_count}', source=source, target=target,
                                 value=label, edge='1', parent='1', style=style)
            geom = ET.SubElement(cell, 'mxGeometry', relative='1', **{'as':'geometry'})
            if len(points)>2:
                arr = ET.SubElement(geom, 'Array', **{'as':'points'})
                for x,y in points[1:-1]:
                    ET.SubElement(arr, 'mxPoint', x=str(x), y=str(y))
            if kind == 'include':
                geom.set('x', '-0.6')
                geom.set('y', '-14')
                for (x1,y1),(x2,y2) in zip(points,points[1:]):
                    distance = math.hypot(x2-x1,y2-y1)
                    for start in range(0,int(distance),13):
                        end = min(start+7,distance)
                        draw.line((x1+(x2-x1)*start/distance,y1+(y2-y1)*start/distance,
                                   x1+(x2-x1)*end/distance,y1+(y2-y1)*end/distance), fill='#7a8795', width=2)
            else:
                draw.line(points, fill='#7a8795', width=2)
            if kind != 'association':
                x,y = points[-1]
                px,py = points[-2]
                angle = math.atan2(y-py,x-px)
                triangle = [(x,y),(x-17*math.cos(angle-.40),y-17*math.sin(angle-.40)),
                            (x-17*math.cos(angle+.40),y-17*math.sin(angle+.40))]
                if kind == 'generalization':
                    draw.polygon(triangle, fill='white', outline='#52677b', width=2)
                else:
                    draw.line([triangle[1],triangle[0],triangle[2]], fill='#52677b', width=2)
                    label_xy = (1035,sy+sh/2+34)
                    box = draw.textbbox(label_xy, label, font=font(16), anchor='mm')
                    draw.rectangle((box[0]-3,box[1]-3,box[2]+3,box[3]+3), fill='white')
                    draw.text(label_xy, label, font=font(16), fill='#273443', anchor='mm')

        for child,parent in data['inheritance']:
            edge(child,parent,'generalization')
        for id_,_,allowed in cases:
            for actor in allowed:
                edge(actor,id_)
        for source,target,kind in data['relations']:
            edge(source,target,kind)
        # Paint use cases last so connector endpoints stay outside their labels.
        for id_,label,_ in cases:
            x,y,w,h = coords[id_]
            draw.ellipse((x,y,x+w,y+h), fill='white', outline='#273443', width=2)
            draw.multiline_text((x+w/2,y+h/2), label, font=font(20), fill='#16283d', anchor='mm', align='center', spacing=3)
        note_y = area+100
        vertex('notes', note_text,
               'shape=note;whiteSpace=wrap;align=left;verticalAlign=top;spacing=12;fontFamily=Arial;fontSize=18;fillColor=#fffbea;strokeColor=#c6b96d;',
               415,note_y,670,height-note_y-65)
        draw.rounded_rectangle((415,note_y,1085,height-65), radius=8, fill='#fffbea', outline='#c6b96d', width=1)
        draw.multiline_text((431,note_y+15), wrapped(note_text,60), font=font(18), fill='#3f3a25', spacing=5)
        img.save(OUT / f'UC_{number:02}.png')
        images.append(img)
    ET.indent(mxfile)
    target = OUT / 'UseCase_LuluTrello_BaoCao.drawio'
    ET.ElementTree(mxfile).write(target, encoding='utf-8', xml_declaration=True)
    images[0].save(OUT / 'UseCase_LuluTrello_BaoCao.pdf', 'PDF', save_all=True, append_images=images[1:], resolution=150)
    parsed = ET.parse(target)
    for diagram in parsed.findall('diagram'):
        cells = diagram.findall('./mxGraphModel/root/mxCell')
        ids = {c.attrib['id'] for c in cells}
        assert len(ids) == len(cells)
        for cell in cells:
            if cell.get('edge') == '1':
                assert cell.get('source') in ids and cell.get('target') in ids
    print(f'Built and validated {len(PAGES)} pages: {target}')

if __name__ == '__main__':
    build()
