---
title: "extractSamples(1)"
name: "extractsamples"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extractsamples/"
description: "extractSamples – extract MCMC samples of selected transcripts"
---

<p>extractSamples – extract MCMC samples of selected transcripts</p> <h2>SYNOPSIS</h2>
<pre><code>extractSamples -o &lt;outFileName&gt; [OPTIONS] [sampleFiles]</code></pre><h2>DESCRIPTION</h2>
<p>Extracts MCMC samples of selected transcripts.</p>
<dl> 
 
<dd>[sampleFiles] should contain transposed MCMC samples.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<dl> 
 
<dd>Show this help information.</dd>
</dl>
<p><b>-L</b> &lt;list&gt; , <b>--list=</b>&lt;list&gt;</p>
<dl> 
 
<dd>Comma delimited list of ZERO-BASED transcript ids (i.e. lines) which should be extracted: 0,17,47,1024,4777</dd>
</dl>
<p><b>-o</b> &lt;outFileName&gt; , <b>--outFile=</b>&lt;outFileName&gt;</p>
<dl> 
 
<dd>Name of the output file.</dd>
</dl>
<p><b>-r</b> &lt;randomN&gt; , <b>--random=</b>&lt;randomN&gt;</p>
<dl> 
 
<dd>Choose random [randomN] transcripts.</dd>
</dl>
<p><b>-v</b> , <b>--verbose</b></p>
<dl> 
 
<dd>Verbose output. (default: Off)</dd>
</dl>
