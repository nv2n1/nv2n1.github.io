---
title: "vcfafpath(1)"
name: "vcfafpath"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfafpath/"
description: "vcfafpath"
---

<p><b>vcfafpath</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfafpath</code></pre><h2>DESCRIPTION</h2>
<p>Display genotype paths</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>Example:
    **vcfafpath** samples/scaffold612.vcf
    </pre> </dd>
</dl>
<p>T -&gt; A A -&gt; G T -&gt; C C -&gt; A C -&gt; T A -&gt; G T -&gt; C G -&gt; C C -&gt; CAGA A -&gt; G</p>
<dl> 
 
<dd> <pre>Type: transformation
      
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
