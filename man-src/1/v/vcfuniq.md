---
title: "vcfuniq(1)"
name: "vcfuniq"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfuniq/"
description: "vcfuniq"
---

<p><b>vcfuniq</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfuniq</code></pre><h2>DESCRIPTION</h2>
<p>List unique genotypes. Similar to GNU uniq, but aimed at VCF records. <b>vcfuniq</b> removes records which have the same position, ref, and alt as the previous record on a sorted VCF file. Note that it does not adjust/combine genotypes in the output, but simply takes the first record. See also vcfcreatemulti for combining records.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>Type: filter
      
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
