#!/bin/sh
# Check a release archive on the machine that will use it.   sh verify.sh ARCHIVE SIGNERS_FILE [EXPECTED_SHA256]
# 1. the archive's SHA-256 is the one in ARCHIVE.sha256 (and the one expected, when given);
# 2. ARCHIVE.sig is a signature of the archive by a key listed in SIGNERS_FILE (packaging/release-signers).
set -eu
A=$1; S=$2; WANT=${3:-}
sum() { if command -v sha256sum >/dev/null 2>&1; then sha256sum "$1" | cut -d' ' -f1; else shasum -a 256 "$1" | cut -d' ' -f1; fi; }
GOT=$(sum "$A"); NOTED=$(cut -d' ' -f1 "$A.sha256")
[ "$GOT" = "$NOTED" ] || { echo "VERIFY FAILED: the archive's SHA-256 is $GOT, its note says $NOTED" >&2; exit 1; }
[ -z "$WANT" ] || [ "$GOT" = "$WANT" ] || { echo "VERIFY FAILED: the archive's SHA-256 is $GOT, expected $WANT" >&2; exit 1; }
ssh-keygen -Y verify -q -f "$S" -I daspe-meter-release -n daspe-meter-release -s "$A.sig" < "$A" \
  || { echo "VERIFY FAILED: the signature is not of this archive by a listed key" >&2; exit 1; }
echo "VERIFIED $(basename "$A") sha256 $GOT signed by $(cut -d' ' -f2-3 "$S" | ssh-keygen -l -f - | cut -d' ' -f2)"
