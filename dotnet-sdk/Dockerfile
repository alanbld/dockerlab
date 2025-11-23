# Modern .NET SDK Docker Image
# Based on official Microsoft .NET images
# https://hub.docker.com/_/microsoft-dotnet-sdk

FROM mcr.microsoft.com/dotnet/sdk:8.0

LABEL maintainer="dockerlab"
LABEL description="Modern .NET 8 SDK for C# development"
LABEL version="1.0"

# Set environment variables
ENV DOTNET_CLI_TELEMETRY_OPTOUT=1 \
    DOTNET_NOLOGO=1 \
    DOTNET_GENERATE_ASPNET_CERTIFICATE=false

# Install common development tools
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    curl \
    wget \
    vim \
    && rm -rf /var/lib/apt/lists/*

# Create non-root developer user
ARG USER_ID=1000
ARG GROUP_ID=1000
RUN groupadd -g ${GROUP_ID} developer \
    && useradd -m -u ${USER_ID} -g developer -s /bin/bash developer

# Set working directory
WORKDIR /workspace

# Switch to non-root user
USER developer

# Default command
CMD ["dotnet", "--info"]
