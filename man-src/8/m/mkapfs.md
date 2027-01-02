---
title: "mkapfs(8)"
name: "mkapfs"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mkapfs/"
description: "mkapfs – create an APFS filesystem"
---

<p>mkapfs – create an APFS filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>mkapfs [-sv] [-L label] [-U UUID] [-u UUID] [-F tier2] [-B tier2-blocks] device [blocks]</code></pre><h2>DESCRIPTION</h2>
<p><b>mkapfs</b> is an experimental tool to create an APFS filesystem with a single volume on the given <i>device</i>. The number of blocks for the device can be specified in <i>blocks</i>, otherwise the whole disk is used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b></dt> 
<dd>Enable case sensitivity for the volume.</dd> 
<dt><b>-z</b></dt> 
<dd>Enable normalization sensitivity for the volume.</dd> 
<dt><b>-L</b><i> label</i></dt> 
<dd>Set a label for the volume, with a maximum length of 255 bytes.</dd> 
<dt><b>-U</b><i> UUID</i></dt> 
<dd>Specify a UUID for the container, in the standard format. By default the value is chosen by /proc/sys/kernel/random/uuid.</dd> 
<dt><b>-u</b><i> UUID</i></dt> 
<dd>Specify a UUID for the volume, in the standard format. By default the value is chosen by /proc/sys/kernel/random/uuid.</dd> 
<dt><b>-v</b></dt> 
<dd>Print the version number of <b>mkapfs</b> and exit.</dd> 
<dt><b>-F</b><i> tier2</i></dt> 
<dd>Specify the tier 2 device for a fusion drive.</dd> 
<dt><b>-B</b><i> tier2-blocks</i></dt> 
<dd>Specify the size (in blocks) for the tier 2 device given by the <b>-F</b> option. By default the whole disk is used.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Please report bugs via email or, if preferred, file a github issue at https://github.com/eafer/apfsprogs/issues.</p> <h2>AUTHOR</h2>
<p>Written by Ernesto A. Fernández &lt;ernesto.mnd.fernandez@gmail.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b>apfsck</b>(8)</p>
