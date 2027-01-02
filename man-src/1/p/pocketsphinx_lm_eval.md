---
title: "pocketsphinx_lm_eval(1)"
name: "pocketsphinx_lm_eval"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pocketsphinx_lm_eval/"
description: "pocketsphinx_lm_eval – Evaluate perplexity of a transcription"
---

<p>pocketsphinx_lm_eval – Evaluate perplexity of a transcription</p> <h2>SYNOPSIS</h2>
<pre><code>pocketsphinx_lm_eval [ options ]...</code></pre><h2>DESCRIPTION</h2>
<p>This program evaluates the perplexity of a text file according to a given language model. The text file is assumed to be in transcript format, i.e. one utterance per line, delimited by &lt;s&gt; and &lt;/s&gt;.</p>
<dl> 
<dt><b>-help</b></dt> 
<dd>Shows the usage of the tool</dd> 
<dt><b>-lm</b></dt> 
<dd>model file</dd> 
<dt><b>-lmctlfn</b></dt> 
<dd>file listing a set of language models</dd> 
<dt><b>-lmname</b></dt> 
<dd>of language model in <b>-lmctlfn</b> to use for all utterances</dd> 
<dt><b>-logbase</b></dt> 
<dd>Base in which all log-likelihoods calculated</dd> 
<dt><b>-lsn</b></dt> 
<dd>file to evaluate</dd> 
<dt><b>-lw</b></dt> 
<dd>Language model weight</dd> 
<dt><b>-mmap</b></dt> 
<dd>Use memory-mapped I/O for reading binary LM files</dd> 
<dt><b>-probdef</b></dt> 
<dd>definition file for classes in LM</dd> 
<dt><b>-text</b></dt> 
<dd>string to evaluate</dd> 
<dt><b>-uw</b></dt> 
<dd>Unigram probability weight (interpolated with uniform distribution)</dd> 
<dt><b>-verbose</b></dt> 
<dd>Print details of perplexity calculation</dd> 
<dt><b>-wip</b></dt> 
<dd>Word insertion probability</dd>
</dl> <h2>AUTHOR</h2>
<p>David Huggins-Daines &lt;dhdaines@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2008 Carnegie Mellon University. See the file <i>COPYING</i> included with this package for more information.</p>
