---
title: "gm-describe_file(1)"
name: "gm-describe_file"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gm-describe_file/"
description: "gm-describe_file – describes files from within GNUmed"
---

<p><b>gm-describe_file</b> - describes files from within GNUmed</p>

 <h2>SYNOPSIS</h2>
<pre><code>gm-describe_file &lt;input file&gt; &lt;metadata file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>gm-describe_file</b> is a helper script which GNUmed uses to extract metadata from files for describing them to the user when needed.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>input file</b></dt> 
<dd>The file to describe.</dd> 
<dt><b>metadata file</b></dt> 
<dd>The file into which to store extracted metadata for description. <p>Defaults to (and overwrites) &lt;input file&gt;.txt if not given.</p>   </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-exiftool/">exiftool</a>(1)</b></dt> 

</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Karsten Hilbert &lt;karsten.hilbert@gmx.net&gt; for the Debian GNU/Linux system (but may be used by others).</p>
