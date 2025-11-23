# Docker Lab - .NET Development Environments

Containerized .NET/C# development environments using official Microsoft Docker images.

## Quick Start

```bash
# Build and run the development environment
cd dotnet-dev
./build.sh
./run.sh

# Inside the container
dotnet new console -n MyApp
cd MyApp
dotnet run
```

## Available Images

### 1. dotnet-sdk (Lightweight)

Minimal .NET 8 SDK image for building and running .NET applications.

```bash
cd dotnet-sdk
./build.sh
docker run -it --rm -v $(pwd):/workspace dotnet-sdk:latest
```

**Includes:**
- .NET 8 SDK
- Git, curl, wget, vim
- Non-root `developer` user

### 2. dotnet-dev (Full Environment)

Complete development environment with additional tools.

```bash
cd dotnet-dev
./build.sh
./run.sh
```

**Includes:**
- Everything in dotnet-sdk
- Entity Framework CLI (`dotnet-ef`)
- Outdated package checker (`dotnet-outdated`)
- Code formatter (`dotnet-format`)
- Code coverage (`coverlet`)
- NuGet cache mounting

## Usage Examples

### Create a new project

```bash
./run.sh dotnet new webapi -n MyApi
```

### Build existing project

```bash
cd /path/to/your/project
/path/to/dockerlab/dotnet-dev/run.sh dotnet build
```

### Run tests with coverage

```bash
./run.sh dotnet test --collect:"XPlat Code Coverage"
```

### Interactive development

```bash
./run.sh  # Opens bash shell
# Now you're inside the container with full .NET tooling
```

## Customization

### Using a different .NET version

Edit the `FROM` line in the Dockerfile:

```dockerfile
# .NET 9 (preview)
FROM mcr.microsoft.com/dotnet/sdk:9.0

# .NET 6 (LTS)
FROM mcr.microsoft.com/dotnet/sdk:6.0
```

### Custom user ID

If you encounter permission issues, rebuild with your user ID:

```bash
./build.sh  # Automatically uses your UID/GID
```

Or manually:

```bash
docker build --build-arg USER_ID=$(id -u) --build-arg GROUP_ID=$(id -g) -t dotnet-dev .
```

### Adding more tools

Edit `dotnet-dev/Dockerfile` and add to the `dotnet tool install` section:

```dockerfile
RUN dotnet tool install --global <tool-name>
```

## VS Code Dev Containers

To use with VS Code Dev Containers, create `.devcontainer/devcontainer.json`:

```json
{
  "name": ".NET Development",
  "build": {
    "dockerfile": "../dotnet-dev/Dockerfile"
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-dotnettools.csharp",
        "ms-dotnettools.csdevkit"
      ]
    }
  }
}
```

## Legacy Files

The `mono-c-sharp/` and `monodevelop/` directories contain legacy Docker configurations from 2016 for Mono/.NET Framework development. These are **obsolete** and kept only for historical reference:

- Based on Ubuntu 16.04 (EOL April 2021)
- MonoDevelop IDE (discontinued)
- Mono runtime (superseded by .NET Core/.NET 5+)

**Do not use the legacy images for new development.**

## Resources

- [Microsoft .NET Docker Images](https://hub.docker.com/_/microsoft-dotnet)
- [.NET Documentation](https://docs.microsoft.com/dotnet/)
- [VS Code C# Dev Kit](https://marketplace.visualstudio.com/items?itemName=ms-dotnettools.csdevkit)

## License

MIT
