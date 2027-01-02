---
title: "vcfsample2info(1)"
name: "vcfsample2info"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfsample2info/"
description: "vcfsample2info"
---

<p><b>vcfsample2info</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfsample2info options</code></pre><h2>DESCRIPTION</h2>
<p>Take annotations given in the per-sample fields and add the mean, median, min, or max to the site-level INFO.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>options:
    -f, --field         Add information about this field in samples to INFO column
    -i, --info          Store the computed statistic in this info field
    -a, --average       Take the mean of samples for field (default)
    -m, --median        Use the median
    -n, --min           Use the min
    -x, --max           Use the max
    </pre> </dd>
</dl> <h2>EXIT VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>not 0</b></dt> 
<dd>Failure</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vcflib</b>(1)</p>  <h2>LICENSE</h2>
<p>Copyright 2011-2024 (C) Erik Garrison and vcflib contributors. MIT licensed. Copyright 2020-2024 (C) Pjotr Prins.</p> <h2>AUTHORS</h2>
<p>Erik Garrison and vcflib contributors.</p>
