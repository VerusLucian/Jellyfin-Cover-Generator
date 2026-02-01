# Jellyfin Cover Generator Web

Web interface for [jellyfin-tools](https://github.com/eebette/jellyfin-tools) to create Jellyfin-styled library covers from custom images.

**🌐 Live Demo:** [jellycover.softcone.nl](https://jellycover.softcone.nl/)

## Quick Start

### Using Docker Compose (build locally)

```bash
docker-compose up -d
```

### Using Pre-built Image from GitHub Container Registry

```bash
docker run -d -p 8080:8080 --name jellyfin-cover-web ghcr.io/veruslucian/jellyfin-cover-generator:latest
```

Access at `http://localhost:8080`

## Usage

1. Upload an image (recommended 16:9 aspect ratio)
2. Enter library title
3. Adjust shadow overlay (0-1, default 0.6)
4. Generate and download

## Configuration

**Change port:** Edit `ports` in `docker-compose.yml` (default: 8080)

**SEO:** Update the canonical URL in `templates/index.html` (line 24) with your domain

## Development

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

## Technical Details

- **Stack:** Flask + Gunicorn + Docker
- **Max upload:** 16MB
- **Formats:** PNG, JPG, JPEG, GIF, BMP, WEBP

## Credits

Powered by [jellyfin-tools](https://github.com/eebette/jellyfin-tools) by [@eebette](https://github.com/eebette)

## License

MIT License - see [LICENSE](LICENSE)
