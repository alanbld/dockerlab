#!/bin/bash
# Build the .NET Development Environment Docker image

set -e

IMAGE_NAME="dotnet-dev"
TAG="${1:-latest}"

# Get current user's UID and GID for proper file permissions
USER_ID=$(id -u)
GROUP_ID=$(id -g)

echo "Building ${IMAGE_NAME}:${TAG}..."
echo "Using USER_ID=${USER_ID}, GROUP_ID=${GROUP_ID}"

docker build \
    --build-arg USER_ID="${USER_ID}" \
    --build-arg GROUP_ID="${GROUP_ID}" \
    -t "${IMAGE_NAME}:${TAG}" \
    .

echo ""
echo "Done! Image built as ${IMAGE_NAME}:${TAG}"
echo ""
echo "Quick start:"
echo "  ./run.sh                    # Interactive shell"
echo "  ./run.sh dotnet new console # Create new project"
echo "  ./run.sh dotnet build       # Build project"
