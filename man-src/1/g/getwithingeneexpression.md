---
title: "getWithinGeneExpression(1)"
name: "getwithingeneexpression"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getwithingeneexpression/"
description: "getWithinGeneExpression – compute relative expression of transcripts within genes"
---

<p>getWithinGeneExpression – compute relative expression of transcripts within genes</p> <h2>SYNOPSIS</h2>
<pre><code>getWithinGeneExpression -t &lt;trInfoFileName&gt; [OPTIONS] [samplesFile]</code></pre><h2>DESCRIPTION</h2>
<p>Computes relative expression of transcripts within genes.</p>
<dl> 
 
<dd>[samplesFile] should contain transposed MCMC expression samples. program can produce means and variance and write them into [sumFile] or individual MCMC samples which are written into [outFile].</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<dl> 
 
<dd>Show this help information.</dd>
</dl>
<p><b>-a</b> , <b>--adjustByLength</b></p>
<dl> 
 
<dd>Adjust expression by transcripts length. (default: Off)</dd>
</dl>
<p><b>-G</b> &lt;geneListFile&gt; , <b>--geneList=</b>&lt;geneListFile&gt;</p>
<dl> 
 
<dd>Name of the file containing list of gene names (one for each transcript).</dd>
</dl>
<p><b>--groupByGene</b></p>
<dl> 
 
<dd>Group transcripts by genes (this can change the default order of output. (default: Off)</dd>
</dl>
<p><b>-l</b> , <b>--log</b></p>
<dl> 
 
<dd>Use logged values. (default: Off)</dd>
</dl>
<p><b>-o</b> &lt;outFileName&gt; , <b>--outFile=</b>&lt;outFileName&gt;</p>
<dl> 
 
<dd>Name of the output file.</dd>
</dl>
<p><b>-s</b> &lt;sumFileName&gt; , <b>--sumFile=</b>&lt;sumFileName&gt;</p>
<dl> 
 
<dd>Name of summarization file where true mean, true variance and relative mean and relative variance are saved.</dd>
</dl>
<p><b>-t</b> &lt;trInfoFileName&gt; , <b>--trInfoFile=</b>&lt;trInfoFileName&gt;</p>
<dl> 
 
<dd>Name of the transcript file.</dd>
</dl>
<p><b>-T</b> &lt;trMapFile&gt; , <b>--trMap=</b>&lt;trMapFile&gt;</p>
<dl> 
 
<dd>Name of the file containing transcript to gene mapping.</dd>
</dl>
<p><b>--updateTrFile</b></p>
<dl> 
 
<dd>Update trInfoFile if new gene names were provided (with trMapFile or geneListFile). (default: Off)</dd>
</dl>
<p><b>-v</b> , <b>--verbose</b></p>
<dl> 
 
<dd>Verbose output. (default: Off)</dd>
</dl>
