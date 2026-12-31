---
title: "era_check(8)"
name: "era_check"
section: "8"
letter: "e"
url: "/docs/linux/man/8-era_check/"
description: "era_check – validate era metadata on device or file."
---

<p><b>era_check </b>- validate era metadata on device or file. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>era_check [options] {device|file}</code></pre><h2>DESCRIPTION</h2>
<p><b>era_check</b> checks era metadata created by the device-mapper era target on a device or file.</p>
<p>This tool cannot be run on live metadata.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b><b>-q</b>, <b>--quiet</b></b></dt> 
<dd>Suppress output messages, return only exit code.</dd> 
<dt><b><b>--super-block-only</b></b></dt> 
<dd>Only check the superblock is present.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Analyse thin provisioning metadata on logical volume /dev/vg/metadata:</p>

<pre>    $ era_check /dev/vg/metadata
</pre><p>The device may not be actively used by the target when running.</p><h2>DIAGNOSTICS</h2>
<p><b>era_check</b> returns an exit code of 0 for success or 1 for error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-era_dump/">era_dump</a></b>(8), <b><a href="/docs/linux/man/8-era_restore/">era_restore</a></b>(8), <b><a href="/docs/linux/man/8-era_invalidate/">era_invalidate</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Joe Thornber &lt;ejt@redhat.com&gt;</p>
