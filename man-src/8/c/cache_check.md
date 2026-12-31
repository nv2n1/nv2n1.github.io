---
title: "cache_check(8)"
name: "cache_check"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cache_check/"
description: "cache_check – validates cache metadata on a device or file."
---

<p><b>cache_check </b>- validates cache metadata on a device or file. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>cache_check [options] {device|file}</code></pre><h2>DESCRIPTION</h2>
<p><b>cache_check</b> checks cache metadata created by the device-mapper cache target on a device or file.</p>
<p>This tool cannot be run on live metadata.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Output version information and exit.</dd> 
<dt><b><b>-q</b>, <b>--quiet</b></b></dt> 
<dd>Suppress output messages, return only exit code.</dd> 
<dt><b><b>--super-block-only</b></b></dt> 
<dd>Only check the superblock.</dd> 
<dt><b><b>--skip-hints</b></b></dt> 
<dd>Skip checking of the policy hint values metadata.</dd> 
<dt><b><b>--skip-discards</b></b></dt> 
<dd>Skip checking of the discard bits in the metadata.</dd> 
<dt><b><b>--clear-needs-check-flag</b></b></dt> 
<dd>Clears the 'needs_check' flag in the superblock.</dd>
</dl>

<pre>    The kernel may set a flag to force the pool to be checked before it's next
    activated.  Set this switch to clear the flag if the check is successful.
    If the metadata check failed, the flag is not cleared and a cache_repair run
    is needed to fix any issues. After cache_repair succeeded, you may run
    cache_check again.
</pre> <h2>EXAMPLE</h2>
<p>Analyses and repairs cache metadata on logical volume /dev/vg/metadata:</p>

<pre>    $ cache_check /dev/vg/metadata
</pre><p>The device may not be actively used by the target when running.</p><h2>DIAGNOSTICS</h2>
<p><b>cache_check</b> returns an exit code of 0 for success or 1 for error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-cache_dump/">cache_dump</a></b>(8), <b><a href="/docs/linux/man/8-cache_repair/">cache_repair</a></b>(8), <b><a href="/docs/linux/man/8-cache_restore/">cache_restore</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Joe Thornber &lt;ejt@redhat.com&gt;, Heinz Mauelshagen &lt;HeinzM@RedHat.com&gt;</p>
