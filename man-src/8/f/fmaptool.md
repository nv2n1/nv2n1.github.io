---
title: "fmaptool(8)"
name: "fmaptool"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fmaptool/"
description: "fmaptool – Converts plaintext fmd files into fmap blobs"
---

<p>fmaptool – Converts plaintext fmd files into fmap blobs</p> <h2>SYNOPSIS</h2>
<pre><code>fmaptool [-h &lt;header output file&gt;] [-R &lt;region output file&gt;] &lt;fmd input file&gt; &lt;binary output file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Compiler for fmd (flashmap descriptor) files. A successful invocation prints a summary of work done to standard error, and a comma-separated list of those sections that contain CBFSes, starting with the primary such section, to standard output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> &lt;header output files&gt;</dt> 

</dl>
<p>Also produce a C header defining FMAP_OFFSET to the FMAP section's flash offset</p>
<p><b>-R</b> &lt;region output file&gt;</p>
<p>Also produce a text file listing the CBFS regions, comma separated</p> <h2>AUTHORS</h2>
<pre>coresystems GmbH.
Man page written by Ahmad Khalifa.</pre>
