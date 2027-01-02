---
title: "getGeneExpression(1)"
name: "getgeneexpression"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getgeneexpression/"
description: "getGeneExpression – compute expression of whole genes"
---

<p>getGeneExpression – compute expression of whole genes</p> <h2>SYNOPSIS</h2>
<pre><code>getGeneExpression -o &lt;outFileName&gt; -t &lt;trInfoFileName&gt; [OPTIONS] [samplesFile]</code></pre><h2>DESCRIPTION</h2>
<p>Computes expression of whole genes.</p>
<dl> 
 
<dd>[samplesFile] should contain transposed MCMC samples which will be transformed into gene expression samples.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<dl> 
 
<dd>Show this help information.</dd>
</dl>
<p><b>-a</b> , <b>--adjustByLength</b></p>
<dl> 
 
<dd>Adjust expression by transcripts length. (default: Off)</dd>
</dl>
<p><b>-g</b> &lt;geneInfoFile&gt; , <b>--geneInfoFile=</b>&lt;geneInfoFile&gt;</p>
<dl> 
 
<dd>Name of while to which gene information will be saved.</dd>
</dl>
<p><b>-G</b> &lt;geneListFile&gt; , <b>--geneList=</b>&lt;geneListFile&gt;</p>
<dl> 
 
<dd>Name of the file containing list of gene names (one for each transcript).</dd>
</dl>
<p><b>-l</b> , <b>--log</b></p>
<dl> 
 
<dd>Output logged values. (default: Off)</dd>
</dl>
<p><b>-o</b> &lt;outFileName&gt; , <b>--outFile=</b>&lt;outFileName&gt;</p>
<dl> 
 
<dd>Name of the output file.</dd>
</dl>
<p><b>--theta2rpkm</b></p>
<dl> 
 
<dd>Transform transcript expression in theta to gene expression in RPKM. (default: Off)</dd>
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
