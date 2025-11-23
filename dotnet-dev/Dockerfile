# Full .NET Development Environment
# Includes SDK + additional development tools
# Suitable for VS Code Dev Containers or standalone use

FROM mcr.microsoft.com/dotnet/sdk:8.0

LABEL maintainer="dockerlab"
LABEL description="Full .NET 8 development environment with tools"
LABEL version="1.0"

# Set environment variables
ENV DOTNET_CLI_TELEMETRY_OPTOUT=1 \
    DOTNET_NOLOGO=1 \
    DOTNET_GENERATE_ASPNET_CERTIFICATE=false \
    PATH="${PATH}:/home/developer/.dotnet/tools"

# Install development tools and dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    curl \
    wget \
    vim \
    nano \
    jq \
    unzip \
    openssh-client \
    procps \
    # For GUI apps (optional - comment out if not needed)
    # libx11-6 \
    # libxext6 \
    && rm -rf /var/lib/apt/lists/*

# Create non-root developer user
ARG USER_ID=1000
ARG GROUP_ID=1000
RUN groupadd -g ${GROUP_ID} developer \
    && useradd -m -u ${USER_ID} -g developer -s /bin/bash developer \
    && mkdir -p /home/developer/.dotnet/tools \
    && chown -R developer:developer /home/developer

# Switch to developer user for tool installation
USER developer
WORKDIR /home/developer

# Install useful .NET global tools
RUN dotnet tool install --global dotnet-ef \
    && dotnet tool install --global dotnet-outdated-tool \
    && dotnet tool install --global dotnet-format \
    && dotnet tool install --global coverlet.console

# Set working directory
WORKDIR /workspace

# Default command - interactive shell
CMD ["/bin/bash"]
