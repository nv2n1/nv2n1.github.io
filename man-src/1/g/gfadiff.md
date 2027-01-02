---
title: "gfadiff(1)"
name: "gfadiff"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfadiff/"
description: "gfadiff – compare two GFA files"
---

<p>gfadiff – compare two GFA files</p> <h2>SYNOPSIS</h2>
<pre><code>gfadiff [-h] [-s] [-l] [-c] [-p] [-i] [-script] &lt;gfa1&gt; &lt;gfa2&gt;</code></pre><h2>DESCRIPTION</h2>
<p>If a combination of -h,-s,-l,-c and/or -p is specified, then only record of the specified type [h=headers, s=segments, l=links, c=containments, p=paths] are compared. (default: -h -s -l -c -p)</p> <h2>OTHER OPTIONS</h2>
<p><b>-i</b></p>
<p>output message if identical</p>
<p><b>-script</b></p>
<p>create Ruby script to transform gfa1 into gfa2</p> <h2>SEE ALSO</h2>
<p><b>rgfa-simdebruijn</b>(1), <b>rgfa-findcrispr</b>(1), <b>rgfa-mergelinear</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs to the RGFA issue tracker: <i></i> &lt;https://github.com/ggonnella/rgfa/issues&gt;</p>
