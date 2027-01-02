---
title: "starpu_perfmodel_display(1)"
name: "starpu_perfmodel_display"
section: "1"
letter: "s"
url: "/docs/linux/man/1-starpu_perfmodel_display/"
description: "starpu_perfmodel_display – Display StarPU performance model"
---

<p>starpu_perfmodel_display – Display StarPU performance model</p> <h2>SYNOPSIS</h2>
<pre><code>starpu_perfmodel_display [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>Display a given perfmodel</p>
<p>One must specify either <b>-l</b> or <b>-s</b>. <b>-x</b> can be used with <b>-s</b> Options:</p>
<dl> 
<dt><b>-l</b></dt> 
<dd>display all available models</dd> 
<dt><b>-s</b> &lt;symbol&gt;</dt> 
<dd>specify the symbol</dd> 
<dt><b>-x</b></dt> 
<dd>display output in XML format</dd> 
<dt><b>-p</b> &lt;parameter&gt;</dt> 
<dd>specify the parameter (e.g. a, b, c, mean, stddev)</dd> 
<dt><b>-a</b> &lt;arch&gt;</dt> 
<dd>specify the architecture (e.g. cpu, cpu:k, cuda)</dd> 
<dt><b>-f</b> &lt;footprint&gt;</dt> 
<dd>display the history-based model for the specified footprint</dd> 
<dt><b>-d</b></dt> 
<dd>display the directory storing performance models</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;starpu-devel@inria.fr&gt;.</p>
