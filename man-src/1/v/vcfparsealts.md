---
title: "vcfparsealts(1)"
name: "vcfparsealts"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfparsealts/"
description: "vcfparsealts"
---

<p><b>vcfparsealts</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfparsealts</code></pre><h2>DESCRIPTION</h2>
<p>Alternate allele parsing method. This method uses pairwise alignment of REF and ALTs to determine component allelic primitives for each alternate allele.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>Example:
**vcfparsealts** samples/sample.vcf
##fileformat=VCFv4.0
(...)
#CHROM  POS     ID      REF     ALT     QUAL    FILTER  INFO    FORMAT  NA00001 NA00002 NA00003
19      111     .       A       C       9.6     .       .       GT:HQ   0|0:10,10       0|0:10,10       0/1:3,3
 ( A :: 111 A -&gt; A;  )  ( C :: 111 A -&gt; C;  )
19      112     .       A       G       10      .       .       GT:HQ   0|0:10,10       0|0:10,10       0/1:3,3
 ( A :: 112 A -&gt; A;  )  ( G :: 112 A -&gt; G;  )
20      14370   rs6054257       G       A       29      PASS    AF=0.5;DP=14;NS=3;DB;H2 GT:GQ:DP:HQ     0|0:48:1:51,51     1|0:48:8:51,51  1/1:43:5:.,.
 ( A :: 14370 G -&gt; A;  )  ( G :: 14370 G -&gt; G;  )
20      17330   .       T       A       3       q10     AF=0.017;DP=11;NS=3     GT:GQ:DP:HQ     0|0:49:3:58,50     0|1:3:5:65,3    0/0:41:3:.,.
 ( A :: 17330 T -&gt; A;  )  ( T :: 17330 T -&gt; T;  )
20      1110696 rs6040355       A       G,T     67      PASS    AA=T;AF=0.333,0.667;DP=10;NS=2;DB       GT:GQ:DP:HQ        1|2:21:6:23,27  2|1:2:0:18,2    2/2:35:4:.,.
 ( A :: 1110696 A -&gt; A;  )  ( G :: 1110696 A -&gt; G;  )  ( T :: 1110696 A -&gt; T;  )
20      1230237 .       T       .       47      PASS    AA=T;DP=13;NS=3 GT:GQ:DP:HQ     0|0:54:.:56,60  0|0:48:4:51,51     0/0:61:2:.,.
 ( . :: 1230237 T -&gt; .;  )  ( T :: 1230237 T -&gt; T;  )
20      1234567 microsat1       G       GA,GAC  50      PASS    AA=G;AC=3,1;AN=6;DP=9;NS=3      GT:GQ:DP  0/1:.:4  0/2:17:2        1/1:40:3
 ( G :: 1234567 G -&gt; G;  )  ( GA :: 1234567 G -&gt; G; 1234568  -&gt; A;  )  ( GAC :: 1234567 G -&gt; G; 1234568  -&gt; AC;  )
20      1235237 .       T       .       0       .       .       GT      0/0     0|0     ./.
 ( . :: 1235237 T -&gt; .;  )  ( T :: 1235237 T -&gt; T;  )
X       10      rsTest  AC      A,ATG   10      PASS    .       GT      0       0/1     0|2
 ( A :: 10 A -&gt; A; 11 C -&gt; ;  )  ( AC :: 10 AC -&gt; AC;  )  ( ATG :: 10 A -&gt; A; 11  -&gt; T; 11 C -&gt; G;  )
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
