---
title: "genfstab(8)"
name: "genfstab"
section: "8"
letter: "g"
url: "/docs/linux/man/8-genfstab/"
description: "genfstab – generate output suitable for addition to an fstab file"
---

<p>genfstab – generate output suitable for addition to an fstab file</p> <h2>SYNOPSIS</h2>
<pre><code>genfstab [options] root</code></pre><h2>DESCRIPTION</h2>
<p>genfstab helps fill in an fstab file by autodetecting all the current mounts below a given mountpoint and printing them in fstab-compatible format to standard output. It can be used to persist a manually mounted filesystem hierarchy and is often used during the initial install and configuration of an OS.</p> <h2>OPTIONS</h2>
<p><b>-f</b> &lt;filter&gt;</p>
<p>Restrict output to mountpoints matching the prefix <i>filter</i>.</p>
<p><b>-L</b></p>
<p>Use labels for source identifiers (shortcut for <i>-t LABEL</i>).</p>
<p><b>-p</b></p>
<p>Exclude pseudofs mounts (default behavior).</p>
<p><b>-P</b></p>
<p>Include pseudofs mounts.</p>
<p><b>-t</b> &lt;tag&gt;</p>
<p>Use <i>tag</i> for source identifiers (should be one of: <i>LABEL</i>, <i>UUID</i>, <i>PARTLABEL</i>, <i>PARTUUID</i>).</p>
<p><b>-U</b></p>
<p>Use UUIDs for source identifiers (shortcut for <i>-t UUID</i>).</p>
<p><b>-h</b></p>
<p>Output syntax and command line options.</p> <h2>SEE ALSO</h2>
<p><b>pacman</b>(8)</p>
