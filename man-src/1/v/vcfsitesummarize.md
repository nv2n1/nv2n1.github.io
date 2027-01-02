---
title: "vcfsitesummarize(1)"
name: "vcfsitesummarize"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfsitesummarize/"
description: "vcfsitesummarize"
---

<p><b>vcfsitesummarize</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfsitesummarize</code></pre><h2>DESCRIPTION</h2>
<p>Summarize by site</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>Example:
**vcfsitesummarize** samples/sample.vcf
CHROM   POS     ID      REF     QUAL    FILTER  AA      AC      AF      AN      DP      NS      DB      H2
19      111     .       A       9.6     .                                                       0       0
19      112     .       A       10      .                                                       0       0
20      14370   rs6054257       G       29      PASS                    0.5             14      3       1 1
20      17330   .       T       3       q10                     0.017           11      3       0       0
20      1110696 rs6040355       A       67      PASS    T                               10      2       1 0
20      1230237 .       T       47      PASS    T                               13      3       0       0
20      1234567 microsat1       G       50      PASS    G                       6       9       3       0 0
20      1235237 .       T       0       .                                                       0       0
X       10      rsTest  AC      10      PASS
Type: statistics
      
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
