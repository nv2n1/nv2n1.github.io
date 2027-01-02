---
title: "vcfgenosummarize(1)"
name: "vcfgenosummarize"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfgenosummarize/"
description: "vcfgenosummarize"
---

<p><b>vcfgenosummarize</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfgenosummarize &lt;[input file] &gt;[output vcf]</code></pre><h2>DESCRIPTION</h2>
<p>Adds summary statistics to each record summarizing qualities reported in called genotypes. Uses: RO (reference observation count), QR (quality sum reference observations) AO (alternate observation count), QA (quality sum alternate observations)</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>Type: statistics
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
