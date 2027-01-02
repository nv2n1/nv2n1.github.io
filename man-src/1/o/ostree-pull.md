---
title: "ostree-pull(1)"
name: "ostree-pull"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-pull/"
description: "ostree-pull – Download data from a remote repository"
---

<p>ostree-pull – Download data from a remote repository</p> <h2>SYNOPSIS</h2>
<pre><code>ostree pull {REMOTE} [BRANCH]</code></pre><h2>OPTIONS</h2>
<p><b>--commit-metadata-only</b></p>
<p>Fetch only the commit metadata.</p>
<p><b>--cache-dir</b>=DIR</p>
<p>Use an alternate cache directory in DIR.</p>
<p><b>--disable-fsync</b></p>
<p>Do no invoke fsync().</p>
<p><b>--localcache-repo</b></p>
<p>Like git's clone --reference. Reuse the provided OSTree repo as a local object cache when doing HTTP fetches. May be specified multiple times.</p>
<p><b>--untrusted</b></p>
<p>Do not trust local sources, verify checksums and don't hardlink into source.</p>
<p><b>--disable-static-deltas</b></p>
<p>Do not use static deltas.</p>
<p><b>--mirror</b></p>
<p>Write refs suitable for a mirror, i.e. refs are stored in the heads/ directory rather than the remotes/ directory. This makes the target repo suitable to be exported for other clients to pull from as an ostree remote. If no specific refs are specified, all refs will be fetched (the remote must have a summary file present).</p>
<p><b>--subpath</b>=SUBPATH</p>
<p>Only pull the provided subpath.</p>
<p><b>--depth</b>=DEPTH</p>
<p>Traverse DEPTH parents (-1=infinite) (default: 0).</p>
<p><b>--network-retries</b>=N</p>
<p>Specifies how many times each download should be retried upon error (default: 5)</p>
<p><b>--disable-retry-on-network-errors</b></p>
<p>Do not retry when network issues happen, instead fail automatically. (Currently only affects libcurl)</p>
<p><b>--low-speed-limit-bytes</b>=N</p>
<p>The average transfer speed per second of a transfer during the time set via 'low-speed-time-seconds' for libcurl to abort (default: 1000)</p>
<p><b>--low-speed-time-seconds</b>=N</p>
<p>The time in number seconds that the transfer speed should be below the 'low-speed-limit-bytes' setting for libcurl to abort (default: 30)</p>
<p><b>--max-outstanding-fetcher-requests</b>=N</p>
<p>The max amount of concurrent connections allowed. (default: 8)</p>
<p><b>--disable-verify-bindings</b></p>
<p>Disable verification of commit metadata bindings.</p> <h2>DESCRIPTION</h2>
<p>Without --mirror, this command will create new refs under remotes/REMOTE/ directory for each pulled branch unless they are already created. Such refs can be then referenced by REMOTE:BRANCH in ostree subcommands (e.g. ostree log origin:exampleos/x86_64/standard).</p>
<p>This command can retrieve just a specific commit, or go all the way to performing a full mirror of the remote repository. If no BRANCH is specified, all configured branches are retrieved.</p>
<p>A special syntax in the @ character allows specifying a specific commit to retrieve from a branch. The use cases for this are somewhat similar to pulling a specific git tag; one could e.g. script a system upgrade to a known-good version, rather than the latest from the content provider.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree --repo=repo pull --depth=-1 --mirror remote_name</b></p>
<p>Perform a complete mirror of the remote. (This is likely most useful if your repository is also archive mode)</p>
<p><b>$ ostree --repo=repo pull remote_name exampleos/x86_64/standard</b></p>
<p>Fetch the most recent commit to exampleos/x86_64/standard.</p>
<p><b>$ ostree --repo=repo pull remote_name exampleos/x86_64/standard@98ea6e4f216f2fb4b69fff9b3a44842c38686ca685f3f55dc48c5d3fb1107be4</b></p>
<p>Download the specific commit starting with 98ea6e as if it was the latest commit for exampleos/x86_64/standard.</p>
