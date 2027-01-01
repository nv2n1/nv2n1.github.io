---
title: "repo2solv(1)"
name: "repo2solv"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo2solv/"
description: "repo2solv – convert repository metadata into a solv file"
---

<p>repo2solv – convert repository metadata into a solv file</p> <h2>SYNOPSIS</h2>
<pre><code>repo2solv [OPTIONS] DIR</code></pre><h2>DESCRIPTION</h2>
<p>The repo2solv tool converts repository metadata in the directory <i>DIR</i> into a solv file written to standard output.</p>
<p>Note that repo2solv does not verify signatures or checksum, it is expected that this is done by the tool that downloads the metadata.</p>
<p>If no metadata is detected, repo2solv assumes the &quot;plaindir&quot; format and generates the solv file from all rpm files it finds.</p>
<p><b>-o</b> <i>OUTFILE</i></p>
<p>Write the solv file to <i>OUTFILE</i> instead of stdout.</p>
<p><b>-R</b></p>
<p>Also recurse into subdirectories in &quot;plaindir&quot; mode.</p>
<p><b>-F</b></p>
<p>Put the complete filelist in the output. The default is to just include the &quot;importent&quot; parts of the file list, except for &quot;plaindir&quot; mode, which always includes all files.</p>
<p><b>-C</b></p>
<p>Add changelog entires to the output.</p>
<p><b>-A</b></p>
<p>Add appdata pseudo packages to the output. This is an experimental feature.</p>
<p><b>-X</b></p>
<p>Autoexpand SUSE pattern and product provides into packages.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dumpsolv/">dumpsolv</a>(1)</p> <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
