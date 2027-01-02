---
title: "sylseg-sk-training(1)"
name: "sylseg-sk-training"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sylseg-sk-training/"
description: "sylseg-sk-training – train the statistic for the syllabic segmentation"
---

<p>sylseg-sk-training – train the statistic for the syllabic segmentation</p> <h2>SYNOPSIS</h2>
<pre><code>sylseg-sk-training [--color] [--dl debug level] [--help] [&lt;input file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The syllabic segmentation is essential for some linguistic or speech recognition applications. Depending on the language either rule-based or statistical approach is being used. For Slovak, the statistical approach seems to be more suitable.</p>
<p>sylseg-sk-training creates the necessary data for one of the statistical approaches for the syllabic segmentation. The input data are expected to be word segmented into syllables. The syllabic separator should be &quot;-&quot;. If no input file is specified, the standard input is expected. The output is written into the file. The filename is input filename with the extension &quot;.statistics&quot;. If standard input is used, then the output filename is syl_output.statistics.</p>
<p>The design of the sylseg-sk-training is language independent. Theoretically it should work for any language.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--color</dt> 
<dd>Enable color output.</dd> 
<dt>--dl</dt> 
<dd>Set the debug level. Control the amount of displayed information Debug level 0 displays nothing. The maximum level 5 displays a full debugging report. The default debug level is 1.</dd> 
<dt>--help</dt> 
<dd>Display a short help text.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Use file aaa.txt as training input and set up debug level to 3:</dt> 
<dd><b>sylseg-sk-training</b> --dl 3 aaa.txt</dd>
</dl> <h2>EXIT STATUS</h2>
<p>sylseg-sk-training returns zero if the training succeeds.</p> <h2>AUTHOR</h2>
<p>Jozef Ivanecky (dodo (at) kanoistika.sk)</p> <h2>SEE ALSO</h2>
<p>sylseg-sk(1)</p>
