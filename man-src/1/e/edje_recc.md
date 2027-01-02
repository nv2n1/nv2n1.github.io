---
title: "edje_recc(1)"
name: "edje_recc"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edje_recc/"
description: "edje_recc – an edje recompiler"
---

<p>edje_recc – an edje recompiler</p> <h2>SYNOPSIS</h2>
<pre><code>edje_recc [OPTIONS] input_file.edj</code></pre><h2>DESCRIPTION</h2>
<p>edje_recc is a recompiler for edje files.</p> <h2>EXAMPLES</h2>
<p>edje_recc -v file.edj</p> <h2>OPTIONS</h2>
<p><b>-v</b> Verbose output</p>
<p><b>-no-lossy</b> Do NOT allow images to be lossy</p>
<p><b>-no-comp</b> Do NOT allow images to be stored with lossless compression</p>
<p><b>-no-raw</b> Do NOT allow images to be stored with zero compression (raw)</p>
<p><b>-min-quality</b><i> VAL</i> Do NOT allow lossy images with quality &lt; VAL (0-100)</p>
<p><b>-max-quality</b><i> VAL</i> Do NOT allow lossy images with quality &gt; VAL (0-100)</p> <h2>SEE ALSO</h2>
<p>edje_cc(1) edje_decc(1)</p> <h2>BUGS</h2>
<p>Please reports bugs to the Pkg-E Team &lt;pkg-e-devel@lists.alioth.debian.org&gt;</p> <h2>AUTHOR</h2>
<p>This man page was written by Ronald Claveau for the Debian GNU/Linux system (but may be used by others).</p>
