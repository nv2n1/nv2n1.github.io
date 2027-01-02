---
title: "pfs_automerge(1)"
name: "pfs_automerge"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfs_automerge/"
description: "pfs_automerge – Script for scanning all subdirectories of a given directory and merging RAW files into HDR images"
---

<p>pfs_automerge – Script for scanning all subdirectories of a given directory and merging RAW files into HDR images</p> <h2>SYNOPSIS</h2>
<pre><code>pfs_automerge [--align|-a] [--dest &lt;dir&gt;|-d &lt;dir&gt;] [--format (exr|hdr)|-f (exr|hdr)]</code></pre><h2>DESCRIPTION</h2>
<p>This command can be used to mass-merge multiple HDR images from RAW files, where each exposure stack is stored in a separate directory. pfs_split_exposures can be used to automatically group RAW images into individual directories.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--<b>align</b>, -<b>a</b></dt> 
<dd>When set, the images will be aligned with pfsalign before merging.</dd> 
<dt>--<b>dest</b> &lt;dir&gt;, -<b>d</b> &lt;dir&gt;</dt> 
<dd>Write merged HDR images into the directory &lt;dir&gt;. Default: &quot;merged&quot;.</dd> 
<dt>--<b>format</b> (exr|hdr)|-<b>f</b> (exr|hdr)</dt> 
<dd>Store HDR images in OpenEXR format (exr) or Radiance RGBE (hdr). Default: &quot;exr&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsinme</b>(1),<b>pfs_split_exposures</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments to the pfstools discussion group (http://groups.google.com/group/pfstools).</p>
