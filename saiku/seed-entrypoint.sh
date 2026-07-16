#!/usr/bin/env sh
set -e

SAIKU_HOME=${SAIKU_HOME:-/opt/saiku-home}
SEED_DIR=/opt/saiku-seed
MARKER_FILE="$SAIKU_HOME/.repo_version"

mkdir -p "$SAIKU_HOME/data"
mkdir -p "$SAIKU_HOME/datasources"
mkdir -p "$SAIKU_HOME/homes-admin"

# Copy seeded data files into the persistent Saiku volume if they are missing or stale.
cp -n "$SEED_DIR/data/Vietnam_Trade_Analysis_Cube.mondrian.xml" "$SAIKU_HOME/data/"
cp -n "$SEED_DIR/datasources/tradedw.sds" "$SAIKU_HOME/datasources/"

# Prepare dashboard content only when the marker dashboard does not exist.
if [ ! -f "$SAIKU_HOME/homes-admin/Trade/01-tongquan.saikudash" ]; then
  mkdir -p "$SAIKU_HOME/homes-admin/Trade"
  cp -R "$SEED_DIR/homes-admin/"* "$SAIKU_HOME/homes-admin/"
fi

# Ensure repo marker exists to avoid repeated seeding issues.
if [ ! -f "$MARKER_FILE" ]; then
  echo "seeded" > "$MARKER_FILE"
fi

# Execute the original Saiku entrypoint with the provided command.
exec /entrypoint.sh "$@"
