# ProxyNodes SHADOW VPS

**Developer:** Made by ShadowBossALT

A modular Discord VPS management and infrastructure automation bot.

## Status
Initial repository bootstrap. The implementation is being built in modules; infrastructure features must be configured and tested against authorized nodes before production use.

## Requirements
- Ubuntu 22.04/24.04 host for the bot
- Python 3.11+
- Discord bot token and a Discord application with the required intents
- An authorized LXC/LXD node for VPS operations
- SSH access for remote installer workflows

## Installation
`bash install.sh`

The installer collects configuration interactively and stores it in a private `config.json` (mode 0600). No `.env` file is used.

## Security
Never share `config.json`, bot tokens, Cloudflare tunnel tokens, SSH keys, or SSHX session links. Run the bot with the least privileges required. Review all infrastructure actions before production deployment.
