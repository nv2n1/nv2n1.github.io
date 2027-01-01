---
title: "mksubvolume(8)"
name: "mksubvolume"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mksubvolume/"
description: "mksubvolume – Command-line program to create btrfs subvolume"
---

<p>mksubvolume – Command-line program to create btrfs subvolume</p> <h2>SYNOPSIS</h2>
<pre><code>mksubvolume [--nocow] [--verbose] {path}</code></pre><h2>DESCRIPTION</h2>
<p>Mksubvolume is a command-line program to create a btrfs subvolume including adding a fstab entry and mounting the subvolume at <i>path</i>.</p> <h2>OPTIONS</h2>
<p><b>--nocow</b></p>
<p>Set the no-copy-on-write flag for the subvolume.</p>
<p><b>-v, --verbose</b></p>
<p>Increase verbosity.</p> <h2>AUTHORS</h2>
<p>Arvin Schnell &lt;aschnell@suse.com&gt;</p> <h2>SEE ALSO</h2>
<p><b>snapper</b>(5), <b><a href="/docs/linux/man/8-btrfs/">btrfs</a></b>(8), <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p>
