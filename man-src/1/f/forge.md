---
title: "forge(1)"
name: "forge"
section: "1"
letter: "f"
url: "/docs/linux/man/1-forge/"
description: "forge – training program for SNAP"
---

<p>forge – training program for SNAP</p> <h2>SYNOPSIS</h2>
<pre><code>forge [options] &lt;ann&gt; &lt;dna&gt; [options]</code></pre><h2>OPTIONS</h2>
<p><b>-help</b></p>
<p><b>-verbose</b></p>
<dl> 
<dt><b>-pseudocount</b> &lt;float&gt;</dt> 
<dd>[1] (absolute number for all models)</dd>
</dl>
<p><b>-pseudoCoding</b> &lt;float&gt; [0.0] (eg. 0.05)</p>
<p><b>-pseudoIntron</b> &lt;float&gt; [0.0]</p>
<dl> 
<dt><b>-pseudoInter</b> &lt;float&gt;</dt> 
<dd>[0.0]</dd> 
<dt><b>-min-counts</b></dt> 
<dd>[0]</dd>
</dl>
<p><b>-lcmask</b> [-fragmentN]</p>
<dl> 
<dt><b>-utr5-length</b> &lt;int&gt;</dt> 
<dd>[50]</dd> 
<dt><b>-utr5-offset</b> &lt;int&gt;</dt> 
<dd>[10]</dd> 
<dt><b>-utr3-length</b> &lt;int&gt;</dt> 
<dd>[50]</dd> 
<dt><b>-utr3-offset</b> &lt;int&gt;</dt> 
<dd>[10]</dd> 
<dt><b>-explicit</b> &lt;int&gt;</dt> 
<dd>[250]</dd> 
<dt><b>-min-intron</b> &lt;int&gt;</dt> 
<dd>[30]</dd> 
<dt><b>-boost</b> &lt;file&gt;</dt> 
<dd>(file of ID &lt;int&gt;)</dd>
</dl>
