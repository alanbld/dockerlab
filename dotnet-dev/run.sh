#!/bin/bash
# Run the .NET Development Environment container

IMAGE_NAME="dotnet-dev"
WORKSPACE="${DOTNET_WORKSPACE:-$(pwd)}"

# Check if image exists
if ! docker image inspect "${IMAGE_NAME}:latest" &>/dev/null; then
    echo "Image ${IMAGE_NAME}:latest not found. Building..."
    ./build.sh
fi

echo "Starting .NET development environment..."
echo "Workspace: ${WORKSPACE}"
echo ""

# Run container with workspace mounted
docker run -it --rm \
    -v "${WORKSPACE}:/workspace" \
    -v "${HOME}/.nuget:/home/developer/.nuget" \
    -w /workspace \
    "${IMAGE_NAME}:latest" \
    "$@"
