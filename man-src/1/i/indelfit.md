---
title: "indelFit(1)"
name: "indelfit"
section: "1"
letter: "i"
url: "/docs/linux/man/1-indelfit/"
description: "indelFit – Estimate the parameters of a simple indel model, given an indel history"
---

<p>indelFit – Estimate the parameters of a simple indel model, given an indel history</p> <h2>DESCRIPTION</h2>
<p>Estimate the parameters of a simple indel model, given an indel history and a tree. By default, writes estimates of three parameters to stdout: an insertion rate alpha, a deletion rate beta, and a parameter tau roughly equal to the inverse of the expected indel length (modulo adjustments required to make probabilities sum to one).</p>
<dl> 
 
<dd>An indel history can be obtained with indelHistory and a tree with phyloFit.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--alpha</b>, <b>-a</b> &lt;val&gt;</p>
<dl> 
<dt>Starting value of alpha, the insertion rate.</dt> 
<dd>Default is 0.02.</dd>
</dl>
<p><b>--beta</b>, <b>-b</b> &lt;val&gt; Starting value of beta, the deletion rate. Default is 0.04.</p>
<p><b>--tau</b>, <b>-t</b> &lt;val&gt; Starting value of tau, the length parameter. Default is 0.05.</p>
<p><b>--lnl</b>, <b>-L</b></p>
<dl> 
 
<dd>Compute log likelihood of model only, without optimizing parameters. The options above can be used to set the parameters as desired.</dd>
</dl>
<p><b>--columns</b>, <b>-c</b></p>
<dl> 
 
<dd>Output log likelihood of each column.</dd>
</dl>
<p><b>--features</b>, <b>-f</b> &lt;file.gff&gt;</p>
<dl> 
 
<dd>Estimate separate parameters for each type of feature in the given file, as well as for background sites.</dd>
</dl>
<p><b>--reference</b>, <b>-r</b> &lt;name&gt;</p>
<dl> 
 
<dd>(For use with <b>--features</b>) Name of species (node of tree) defining coordinate frame of features. By default, the coordinate frame of the entire alignment is assumed.</dd>
</dl>
<p><b>--log</b>, <b>-l</b> &lt;file&gt;</p>
<dl> 
 
<dd>Write log of optimization to specified file.</dd>
</dl>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Display this help message and exit.</dd>
</dl>
