---
title: "fathom(1)"
name: "fathom"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fathom/"
description: "fathom – sequence and annotation tool"
---

<p>fathom – sequence and annotation tool</p> <h2>SYNOPSIS</h2>
<pre><code>fathom &lt;ann&gt; &lt;dna&gt; &lt;commands&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>report useful information</dd>
</dl>
<p><b>-validate</b> [-quiet]</p>
<p><b>-gene-stats</b> [-errors-ok <b>-nucleotide</b> <b>-dinucleotide]</b></p>
<p><b>-categorize</b> &lt;int&gt;</p>
<p><b>-export</b> &lt;int&gt; [-plus <b>-errors-ok]</b></p>
<p><b>-extract</b> &lt;feature&gt; <b>-length</b> &lt;int&gt; <b>-offset</b> &lt;int&gt;</p>
<p><b>-exon-intron</b></p>
<p><b>-split</b> &lt;-number &lt;int&gt; | <b>-training</b> &lt;float&gt; | <b>-GC</b> &lt;float&gt; | <b>-repeat</b> &lt;float&gt;&gt;</p>
<p><b>-ace-format</b> &lt;-gene-method &lt;string&gt; [-dna <b>-extra</b> &lt;string&gt;]&gt;</p>
<p><b>-compare-genes</b> &lt;predictions&gt; [-details]</p>
<p><b>-score-genes</b> &lt;hmm&gt; [-errors-ok]</p>
<p><b>-filter-genes</b> &lt;hmm&gt; <b>-min-score</b> &lt;float&gt; <b>-min-length</b> &lt;int&gt;</p>
