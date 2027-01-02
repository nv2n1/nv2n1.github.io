---
title: "pocketsphinx_lm_convert(1)"
name: "pocketsphinx_lm_convert"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pocketsphinx_lm_convert/"
description: "sphinx_lm_convert – Convert and manipulate language model files"
---

<p>sphinx_lm_convert – Convert and manipulate language model files</p> <h2>SYNOPSIS</h2>
<pre><code>sphinx_lm_convert [ options ]...</code></pre><h2>DESCRIPTION</h2>
<p>This program converts language model files from one format to another. It can also be used to change the character encoding of the text in a language model file and to force word strings to upper or lower case.</p>
<dl> 
<dt><b>-case</b></dt> 
<dd>'lower' or 'upper' - case fold to lower/upper case (NOT UNICODE AWARE)</dd> 
<dt><b>-debug</b></dt> 
<dd>level for debugging messages</dd> 
<dt><b>-help</b></dt> 
<dd>Shows the usage of the tool</dd> 
<dt><b>-i</b></dt> 
<dd>language model file (required)</dd> 
<dt><b>-ifmt</b></dt> 
<dd>language model format (will guess if not specified)</dd> 
<dt><b>-logbase</b></dt> 
<dd>Base in which all log-likelihoods calculated</dd> 
<dt><b>-mmap</b></dt> 
<dd>Use memory-mapped I/O for reading binary LM files</dd> 
<dt><b>-o</b></dt> 
<dd>language model file (required)</dd> 
<dt><b>-ofmt</b></dt> 
<dd>language model file (will guess if not specified)</dd>
</dl> <h2>AUTHOR</h2>
<p>David Huggins-Daines &lt;dhdaines@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010 Carnegie Mellon University. See the file <i>COPYING</i> included with this package for more information.</p>
