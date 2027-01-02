---
title: "pbsDecode(1)"
name: "pbsdecode"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pbsdecode/"
description: "pbsDecode – Decode a binary encoding of a probabilistic biological sequence"
---

<p>pbsDecode – Decode a binary encoding of a probabilistic biological sequence</p> <h2>DESCRIPTION</h2>
<p>Decode a binary encoding of a probabilistic biological sequence (PBS). Outputs a table with a row for each position in the sequence and a column for each base, such that the (i,j)th value is the probability of base j at position i. The same codefile that was used to encode the sequence should be given.</p>
<dl> 
 
<dd>This program performs the inverse function of pbsEncode.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Decode an encoded ancestral sequence:</p>
<dl> 
 
<dd>pbsDecode anc.human-mouse.bin mammal.code &gt; anc.human-mouse.probs</dd>
</dl>
<p>where &quot;anc.human-mouse.bin&quot; is a binary encoding of an ancestral sequence produced by pbsEncode or prequel, and &quot;mammal.code&quot; is a codefile produced by pbsTrain.</p> <h2>OPTIONS</h2>
<p><b>--start</b>, <b>-s</b> &lt;sidx&gt;</p>
<dl> 
 
<dd>Decode only the subsequence starting at position &lt;sidx&gt;. Indexing starts with 1.</dd>
</dl>
<p><b>--end</b>, <b>-e</b> &lt;eidx&gt;</p>
<dl> 
 
<dd>Decode only the subsequence ending at position &lt;eidx&gt;. Indexing starts with 1.</dd>
</dl>
<p><b>--discard-gaps</b>, <b>-G</b> Do not report gaps in the PBS.</p>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Produce this help message.</dd>
</dl>
