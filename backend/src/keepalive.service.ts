import { Injectable, Logger } from '@nestjs/common';
import { ConfigService } from '@nestjs/config';
import { Cron } from '@nestjs/schedule';

@Injectable()
export class KeepaliveService {
  private readonly logger = new Logger(KeepaliveService.name);

  constructor(private readonly config: ConfigService) {}

  @Cron('*/10 * * * *')
  async ping() {
    const port = this.config.get<number>('PORT') || 5090;
    try {
      await fetch(`http://localhost:${port}/health`);
    } catch (err) {
      this.logger.warn(`Keepalive ping failed: ${err}`);
    }
  }
}
