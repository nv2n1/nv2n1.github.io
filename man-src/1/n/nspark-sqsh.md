---
title: "nspark-sqsh(1)"
name: "nspark-sqsh"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nspark-sqsh/"
description: "nspark-sqsh – decompress RISC OS Squash files"
---

<p>nspark-sqsh – decompress RISC OS Squash files</p> <h2>SYNOPSIS</h2>
<pre><code>nspark-sqsh [options] file</code></pre><h2>DESCRIPTION</h2>
<p><b>nspark-sqsh</b> can unpack files created by the RISC OS Squash utility.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-c</dt> 
<dd>Decompress to stdout.</dd> 
<dt>-f</dt> 
<dd>Force file overwrite if a file already exists with the same name as the one being extracted. If not using -f then you are prompted whether you want to overwrite the original, skip this file, give it a different name, or overwrite this and all others that already exist.</dd> 
<dt>-s</dt> 
<dd>No filestamp. Does not set the timestamp when extracting files.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>nspark(1)</b></p>
