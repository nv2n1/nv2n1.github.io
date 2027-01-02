---
title: "edje_cc(1)"
name: "edje_cc"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edje_cc/"
description: "edje_cc – an edje compiler"
---

<p>edje_cc – an edje compiler</p> <h2>SYNOPSIS</h2>
<pre><code>edje_cc [OPTIONS] input_file.edc [output_file.edj]</code></pre><h2>DESCRIPTION</h2>
<p>edje_cc is a compiler for edje files</p> <h2>EXAMPLES</h2>
<p>edje_cc -v file.edc</p> <h2>OPTIONS</h2>
<p><b>-id</b><i> image/directory</i> Add a directory to look in for relative path images</p>
<p><b>-fd</b><i> font/directory</i> Add a directory to look in for relative path fonts</p>
<p><b>-v</b> Verbose output</p>
<p><b>-no-lossy</b> Do NOT allow images to be lossy</p>
<p><b>-no-comp</b> Do NOT allow images to be stored with lossless compression</p>
<p><b>-no-raw</b> Do NOT allow images to be stored with zero compression (raw)</p>
<p><b>-min-quality</b><i> VAL</i> Do NOT allow lossy images with quality &lt; VAL (0-100)</p>
<p><b>-max-quality</b><i> VAL</i> Do NOT allow lossy images with quality &gt; VAL (0-100)</p>
<p><b>-Ddefine_val=</b><i> to</i> CPP style define to define input macro definitions to the .edc source</p> <h2>SEE ALSO</h2>
<p>edje_decc(1) edje_recc(1)</p> <h2>BUGS</h2>
<p>Please reports bugs to the Pkg-E Team &lt;pkg-e-devel@lists.alioth.debian.org&gt;</p> <h2>AUTHOR</h2>
<p>This man page was written by Ronald Claveau for the Debian GNU/Linux system (but may be used by others).</p>
