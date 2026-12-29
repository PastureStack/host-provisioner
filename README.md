# PastureStack Host Provisioner

Host Provisioner handles machine-driver and physical-host lifecycle events, installs reviewed machine drivers, creates hosts, and bootstraps compatible node agents.

PastureStack is an independent community effort to preserve, audit, and modernize the Rancher 1.6 ecosystem. It is not affiliated with or endorsed by Rancher Labs or SUSE.

**Upstream:** [`rancher/go-machine-service`](https://github.com/rancher/go-machine-service). This GitHub fork preserves upstream history, authorship, dates, tags, licenses, and bundled dependency notices; PastureStack maintenance is consolidated into one commit after the preserved upstream boundary.

## Project status

This checkout targets `v0.39.14` with Ubuntu 26.04 and Go 1.27.5 on Linux/amd64.
It retains the driver checksums and jailer. Install the matching artifact from
[Releases](https://github.com/PastureStack/host-provisioner/releases) only
after verifying its signature and checksum.

## Configuration

Use `PLATFORM_URL`, `PLATFORM_ACCESS_KEY`, `PLATFORM_SECRET_KEY`, and `PASTURESTACK_HOME`. Existing `CATTLE_*` variables remain temporary compatibility aliases for established registration and event contracts. Set `PASTURESTACK_LOCALE=en-US` or `zh-TW` for operator lifecycle messages.

When upgrading from the historical Go Machine Service, the current subscriber verifies the legacy registration's name, priority, and process mappings. A matching registration is deactivated through the platform API after the new subscription connects. The inactive registration remains available for rollback.

## Build and test

From a Docker-capable Linux host:

```sh
make test
make build
make package
```

Dependencies are locked by `go.mod` and `go.sum`, and builds use the checked-in `vendor/` tree without network access. The machine RPC layer follows the maintained GitLab Docker Machine fork at `v0.16.2-gitlab.52`; only the packages used by Host Provisioner are shipped. The Rancher 1.6 event and API clients are retained as explicit compatibility modules under `third_party/`, so their frozen protocol surface is reviewable without treating abandoned upstream repositories as live package sources.

The build container does not receive the host Docker socket. For this recipe, build with `VERSION_OVERRIDE=v0.39.14` and `SOURCE_DATE_EPOCH=0`; packaging produces the deterministic asset `host-provisioner-0.39.14-linux-amd64.tar.xz`. Source changes alone are not publication proof: verify the official release assets and their SHA-256. Component publication and matching Server acceptance are separate evidence boundaries. The archive contains the executable, root license, origin record, and preserved bundled-dependency legal files. PastureStack Server downloads published assets from their versioned GitHub Release and verifies the new SHA-256 digest before installation. Users do not need to host a package mirror.

The Ubuntu 26.04 builder installs signed updates from the `20261228T000000Z` snapshot after bootstrapping. Check `ubuntu-current-security.lock` for the final package versions. The builder verifies that no packages were added or removed. Its header review covers only the exact installed `linux-libc-dev` files. Host kernels require their own updates.

See [COMPATIBILITY.md](COMPATIBILITY.md), [SECURITY.md](SECURITY.md), and [ORIGIN.md](ORIGIN.md).

## License and attribution

The inherited project remains licensed under [Apache License 2.0](LICENSE). Copyright and attribution for inherited work and vendored dependencies remain with their respective authors and contributors. PastureStack contributors claim authorship only for their own changes.

## Build security

Build and runtime versions are checksum-pinned in the build recipe. Release
checks verify the actual executable dependencies, package inventory and SBOM;
source declarations alone do not establish installed versions. Raw scan reports
and the exact vendor-unfixed review ledger remain part of the release evidence.

Future release gates retain and evaluate every product severity, including UNKNOWN.
No newly reported or officially fixable product vulnerability is accepted; this
policy-only update does not rebuild or replace the current immutable release.
