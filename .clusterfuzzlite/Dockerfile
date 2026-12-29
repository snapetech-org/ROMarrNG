# Build image for the ClusterFuzzLite fuzzers (see .github/workflows/clusterfuzzlite.yml).
FROM gcr.io/oss-fuzz-base/base-builder-python@sha256:41fc29dfffff39ad900d784f24371df5cce64ccf4c6711f671be3a28bb46ec08
COPY . $SRC/romarr
WORKDIR $SRC/romarr
COPY .clusterfuzzlite/build.sh $SRC/
