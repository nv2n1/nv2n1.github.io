---
title: "pbsEncode(1)"
name: "pbsencode"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pbsencode/"
description: "pbsEncode – Produce an approximate binary encoding of a probabilistic"
---

<p>pbsEncode – Produce an approximate binary encoding of a probabilistic</p> <h2>DESCRIPTION</h2>
<p>Produce an approximate binary encoding of a probabilistic biological sequence (PBS), as defined by a text file (&quot;input.probs&quot;) with a row for each position in the sequence and a column for each base. The (i,j)th value in this table should be the probability of base j at position i. Columns should be white-space delimited. The encoding will be as defined by &quot;codefile&quot;, which should be in the format used by pbsTrain.</p>
<p>This program performs the inverse function of pbsDecode.</p> <h2>EXAMPLE</h2>
<p>Encode the probabilities in a file &quot;anc.human-mouse.probs&quot;, produced by prequel, using a code file &quot;mammals.code&quot;, produced by pbsTrain. pbsEncode anc.human-mouse.probs mammals.code &gt; anc.human-mouse.bin</p> <h2>OPTIONS</h2>
<p><b>--discard-gaps</b>, <b>-G</b></p>
<dl> 
<dt>Discard gaps in the PBS.</dt> 
<dd>Gaps in the input data are assumed</dd>
<dd>to be represented by rows consisting of a single &quot;-&quot; character.</dd></dl>
<p><b>--help</b>, <b>-h</b> Produce this help message.</p>
