#!/bin/bash
# Use --host 0.0.0.0 so the server is reachable from Apple containers
# (and other machines) via host.internal / 192.168.64.1 as well as localhost.
# See pumping_python/bin/start-apple-devcontainer.sh for host reachability details.
#
# Note on live reload:
# When viewing from inside the container (host.internal), automatic refresh
# may require the small WebSocket fix in source/_templates/layout.html.
# If auto-reload doesn't work, a manual refresh in the container browser
# will pick up the latest build.
# uv run sphinx-autobuild --host 0.0.0.0 source build/html -j auto
uv run sphinx-autobuild --host 192.168.64.1 source build/html -j auto