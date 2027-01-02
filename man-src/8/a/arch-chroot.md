---
title: "arch-chroot(8)"
name: "arch-chroot"
section: "8"
letter: "a"
url: "/docs/linux/man/8-arch-chroot/"
description: "arch-chroot – enhanced chroot command"
---

<p>arch-chroot – enhanced chroot command</p> <h2>SYNOPSIS</h2>
<pre><code>arch-chroot [options] chroot-dir [command] [arguments...]</code></pre><h2>DESCRIPTION</h2>
<p>arch-chroot wraps the <b><a href="/docs/linux/man/1-chroot/">chroot</a></b>(1) command while ensuring that important functionality is available, e.g. mounting <i>/dev/</i>, <i>/proc</i> and other API filesystems, or exposing <b><a href="/docs/linux/man/5-resolv-conf/">resolv.conf</a></b>(5) to the chroot.</p>
<p>If <i>command</i> is unspecified, arch-chroot will launch <b>/bin/bash</b>.</p>

<p><br/>
<b>Note</b></p><p>The target chroot-dir <b>should</b> be a mountpoint. This ensures that tools such as <b>pacman</b>(8) or <b><a href="/docs/linux/man/8-findmnt/">findmnt</a></b>(8) have an accurate hierarchy of the mounted filesystems within the chroot. If your chroot target is not a mountpoint, you can bind mount the directory on itself to make it a mountpoint, i.e.:</p>
<p><i>mount --bind /your/chroot /your/chroot</i></p>
 <h2>OPTIONS</h2>
<p><b>-S</b></p>
<p>Run in systemd mode. This will spawn a transient systemd service via <b><a href="/docs/linux/man/1-systemd-run/">systemd-run</a></b>(1) and delegates namespace/chroot management to the service manager.</p>
<p><b>-N</b></p>
<p>Run in unshare mode. This will use <b><a href="/docs/linux/man/1-unshare/">unshare</a></b>(1) to create a new mount and user namespace, allowing regular users to create new system installations.</p>
<p><b>-u &lt;user&gt;[:group]</b></p>
<p>Specify non-root user and optional group to use.</p>
<p><b>-r</b></p>
<p>Do not change the resolv.conf within the chroot. This means that the resolver might not work in the chroot, which could be the required state.</p>
<p><b>-h</b></p>
<p>Output syntax and command line options.</p> <h2>SEE ALSO</h2>
<p><b>pacman</b>(8)</p>
