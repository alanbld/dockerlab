# DEPRECATED

This directory contains legacy Docker configurations from 2016.

**Do not use for new development.**

## Why is this deprecated?

- Based on Ubuntu 16.04 (reached End of Life in April 2021)
- Mono runtime has been superseded by .NET Core / .NET 5+
- No security updates available for the base image

## Modern alternative

Use the `dotnet-sdk/` or `dotnet-dev/` directories instead, which provide:
- Official Microsoft .NET 8 images
- Active security support
- Modern tooling
