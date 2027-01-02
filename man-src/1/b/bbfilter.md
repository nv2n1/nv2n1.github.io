---
title: "bbFilter(1)"
name: "bbfilter"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bbfilter/"
description: "bbFilter – this is a part of mauveAligner package"
---

<p>bbFilter – this is a part of mauveAligner package</p> <h2>DESCRIPTION</h2>
<p><b>bbFilter</b> <i>&lt;backbone file&gt; &lt;independent dist&gt; &lt;output file&gt; &lt;beast|gp&gt; [&lt;seq1&gt; &lt;seq2&gt;...&lt;seqN&gt;]</i> <br/> seq index starts at 0.</p> <h2>EXAMPLES</h2>
<p>Example:</p>
<dl> 
 
<dd><b>bbFilter</b> my_alignment.backbone 50 my_feats.bin gp</dd>
</dl>
<p>the above command extracts binary features from &quot;my_alignment.backbone&quot; which are separated by a minimum of 50nt sequence conserved among all taxa in the alignment. The output is written to my_feats.bin in genoplast format</p>
<p>Example 2:</p>
<dl> 
 
<dd><b>bbFilter</b> aln.backbone 100 feats.xml beast 0 1 2 5 6</dd>
</dl>
<p>the above command extracts binary features from &quot;aln.backbone&quot; which are separated by a minimum of 100nt sequence conserved among genomes 0,1,2,5, and 6 from the alignment. The output is written to feats.xml in beast format</p>
