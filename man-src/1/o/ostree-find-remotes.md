---
title: "ostree-find-remotes(1)"
name: "ostree-find-remotes"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-find-remotes/"
description: "ostree-find-remotes – Find remotes to serve the given refs"
---

<p>ostree-find-remotes – Find remotes to serve the given refs</p> <h2>SYNOPSIS</h2>
<pre><code>ostree find-remotes [OPTIONS...] {COLLECTION-ID} {REF} [COLLECTION-ID REF...]</code></pre><h2>DESCRIPTION</h2>
<p>OSTree has the ability to pull not just from the configured remote servers but also from peer computers on the LAN and from mounted filesystems such as USB drives. This functionality requires the use of collection IDs and GPG verification.</p>
<p>The <b>find-remotes</b> command searches for remotes which claim to provide one or more of the given COLLECTION-ID REF pairs and prints information about them, with remotes sorted by latency (Mounts &gt; LAN &gt; Internet). By default, OSTree searches for remotes in configuration files, on mounted filesystems (in a well-known location), and on the LAN using Avahi. Searching for LAN remotes requires OSTree to have been compiled with Avahi support, and it requires an Avahi daemon to be running. You can override the default set of finders (sources for remotes) using the <b>--finders</b> option documented below.</p>
<p>The <b>create-usb</b> command is the recommended way to put refs on a USB such that <b>find-remotes</b> will discover them. See <b>ostree-create-usb</b>(1).</p> <h2>OPTIONS</h2>
<p><b>--cache-dir</b>=DIR</p>
<p>Use an alternate cache directory in DIR.</p>
<p><b>--disable-fsync</b></p>
<p>Do not invoke fsync().</p>
<p><b>--finders</b>=FINDERS</p>
<p>Use the specified comma separated list of finders rather than the default set. Possible values: config, lan, and mount (or any combination thereof).</p>
<p><b>--pull</b></p>
<p>Pull the most recent commit found for each ref.</p>
<p><b>--mirror</b></p>
<p>Do a mirror pull (see the documentation for <b>ostree pull --mirror</b>). This option can only be used in combination with <b>--pull</b>.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree find-remotes --finders=mount,lan com.exampleos.Os exampleos/x86_64/standard</b></p>
 <pre>Result 0: http://10.0.64.202:43381/0
 - Finder: OstreeRepoFinderAvahi
 - Keyring: exampleos.trustedkeys.gpg
 - Priority: 60
 - Summary last modified: 2018-01-12T19:00:28Z
 - Refs:
    - (com.exampleos.Os, exampleos/x86_64/standard) = c91acd964b3fda561b87bfb7f7c80e36220d76b567f0ce90c0e60742ef33c360
1/1 refs were found.</pre>
