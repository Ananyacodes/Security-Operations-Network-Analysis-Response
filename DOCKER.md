# Docker Quick Reference

## Building

```bash
# Build the image
docker-compose build

# Build without cache
docker-compose build --no-cache

# Build with specific target
docker build --target rust-builder -t sonar-builder .
```

## Running Analysis

```bash
# Analyze single file
docker-compose run sonar analyze /evidence/file.jpg

# Analyze with specific mode
docker-compose run sonar analyze /evidence/file.jpg --mode stego

# Batch process directory
docker-compose run sonar analyze /evidence/ --output /app/reports

# Generate HTML report
docker-compose run sonar analyze /evidence/file.jpg --format html
```

## Interactive Shell

```bash
# Open bash shell
docker-compose run sonar /bin/bash

# Run Python interactively
docker-compose run sonar python

# Check version
docker-compose run sonar --version
```

## Volume Management

```bash
# Mount custom evidence directory
docker run -v /path/to/evidence:/evidence:ro \
           -v ./reports:/app/reports \
           sonar-forensics:latest analyze /evidence/file.jpg

# Check mounted volumes
docker-compose run sonar ls /evidence
docker-compose run sonar ls /app/reports
```

## Resource Management

```bash
# Run with custom memory limit
docker-compose run --memory="4g" sonar analyze /evidence/file.jpg

# Run with custom CPU limit
docker-compose run --cpus="2" sonar analyze /evidence/file.jpg

# Both limits
docker-compose run --memory="8g" --cpus="4" sonar analyze /evidence/large.bin
```

## Debugging

```bash
# View logs
docker-compose logs sonar

# Follow logs
docker-compose logs -f sonar

# Run with debug logging
docker-compose run -e SONAR_LOG_LEVEL=DEBUG sonar analyze /evidence/file.jpg

# Check container health
docker-compose ps
```

## Maintenance

```bash
# Stop all containers
docker-compose down

# Remove volumes
docker-compose down -v

# Clean up old images
docker system prune -a

# View disk usage
docker system df
```

## Advanced Usage

```bash
# Run specific service
docker-compose up sonar

# Scale services (if configured)
docker-compose up --scale sonar=3

# Override command
docker-compose run sonar python examples/01_basic_analysis.py /evidence/file.jpg

# Run tests
docker-compose run sonar pytest

# Install additional packages
docker-compose run sonar pip install package-name
```

## Environment Variables

```bash
# Set environment variable
docker-compose run -e SONAR_RUST_ENGINE=0 sonar analyze /evidence/file.jpg

# Use .env file
cp .env.example .env
# Edit .env with your settings
docker-compose run sonar analyze /evidence/file.jpg
```

## Troubleshooting

```bash
# Rebuild if having issues
docker-compose build --no-cache

# Check if container is running
docker-compose ps

# Inspect container
docker-compose exec sonar ls -la

# View container logs
docker-compose logs --tail=50 sonar

# Check resource usage
docker stats
```

## Production Deployment

```bash
# Use production compose file
docker-compose -f docker-compose.prod.yml up -d

# Update image
docker-compose pull
docker-compose up -d

# Backup volumes
docker run --rm -v sonar_cache:/source -v $(pwd):/backup \
    alpine tar czf /backup/cache-backup.tar.gz -C /source .

# Restore volumes
docker run --rm -v sonar_cache:/target -v $(pwd):/backup \
    alpine tar xzf /backup/cache-backup.tar.gz -C /target
```

## Common Workflows

### First Time Setup
```bash
git clone https://github.com/Ananyacodes/Security-Operations-Network-Analysis-Response.git
cd Security-Operations-Network-Analysis-Response/sonar
docker-compose build
mkdir -p evidence reports
docker-compose run sonar --help
```

### Daily Use
```bash
# Place files in evidence/
cp suspicious_file.jpg evidence/

# Run analysis
docker-compose run sonar analyze /evidence/suspicious_file.jpg --format html

# Check reports/
ls -lh reports/
```

### Batch Processing
```bash
# Copy multiple files to evidence/
cp -r /path/to/case_files/* evidence/

# Process all files
docker-compose run sonar analyze /evidence/ --output /app/reports --format json

# Review consolidated report
cat reports/batch_analysis.json
```

## Tips & Best Practices

1. **Always use read-only mounts for evidence**
   ```bash
   -v /evidence:/evidence:ro
   ```

2. **Set appropriate resource limits**
   ```bash
   --memory="8g" --cpus="4"
   ```

3. **Use named volumes for persistence**
   ```yaml
   volumes:
     sonar-cache:
       driver: local
   ```

4. **Regular cleanup**
   ```bash
   docker system prune -f
   ```

5. **Monitor logs for errors**
   ```bash
   docker-compose logs -f sonar | grep ERROR
   ```

6. **Keep images updated**
   ```bash
   docker-compose pull && docker-compose up -d
   ```
