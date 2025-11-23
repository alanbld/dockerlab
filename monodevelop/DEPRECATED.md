# DEPRECATED

This directory contains legacy Docker configurations from 2016.

**Do not use for new development.**

## Why is this deprecated?

- Based on Ubuntu 16.04 (reached End of Life in April 2021)
- MonoDevelop IDE development has been discontinued
- No security updates available for the base image

## Modern alternatives

Use the `dotnet-dev/` directory instead, which provides:
- Official Microsoft .NET 8 images
- Active security support
- Modern global tools (EF, formatters, coverage)

For IDE options, consider:
- **VS Code + C# Dev Kit** (free, cross-platform)
- **JetBrains Rider** (commercial, cross-platform)
- **Visual Studio** (Windows/Mac)
