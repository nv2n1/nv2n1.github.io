---
title: "hmm-assembler.pl(1)"
name: "hmm-assembler-pl"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmm-assembler-pl/"
description: "hmm-assembler.pl – SNAP module hmm-assembler.pl"
---

<p>hmm-assembler.pl – SNAP module hmm-assembler.pl</p> <h2>SYNOPSIS</h2>
<pre><code>hmm-assembler.pl [-OPTIONS [-MORE_OPTIONS]] [--] [PROGRAM_ARG1 ...]</code></pre><h2>OPTIONS</h2> <h3>The following single-character options are accepted:</h3>
<p>With arguments: <b>-i</b> <b>-e</b> <b>-A</b> <b>-D</b> <b>-M</b> <b>-S</b> <b>-C</b> <b>-I</b> <b>-N</b> <b>-a</b> <b>-3</b> <b>-5</b> <b>-Z</b> <b>-c</b></p>
<p>Boolean (without arguments): <b>-r</b> <b>-o</b> <b>-x</b> <b>-p</b> <b>-t</b> <b>-1</b></p>
<p>Options may be merged together. <b>--</b> stops processing of options. Space is not required between options and their arguments.</p>
<p>Options:</p>
<dl> 
<dt><b>-i</b></dt> 
<dd>&lt;length&gt; [500]</dd> 
<dt><b>-e</b></dt> 
<dd>&lt;length&gt; [1000]</dd> 
<dt><b>-A</b></dt> 
<dd>&lt;order:length&gt; [0:30]</dd> 
<dt><b>-D</b></dt> 
<dd>&lt;order:length&gt; [0:9]</dd> 
<dt><b>-M</b></dt> 
<dd>&lt;order:length&gt; [0:15]</dd> 
<dt><b>-S</b></dt> 
<dd>&lt;order:length&gt; [0:9]</dd> 
<dt><b>-C</b></dt> 
<dd>&lt;order&gt; [4]</dd> 
<dt><b>-I</b></dt> 
<dd>&lt;order&gt; [4]</dd> 
<dt><b>-N</b></dt> 
<dd>&lt;order&gt; [4]</dd> 
<dt><b>-3</b></dt> 
<dd>&lt;order:length&gt; [] include 3'UTR model, requires <b>-a</b></dd> 
<dt><b>-a</b></dt> 
<dd>&lt;order:length&gt; [] include PolyA model, requires <b>-3</b></dd> 
<dt><b>-5</b></dt> 
<dd>&lt;order:length&gt; [] include 5'UTR moel, requires <b>-p</b></dd> 
<dt><b>-p</b></dt> 
<dd>include generic promoter model, requires <b>-5</b></dd> 
<dt><b>-r</b></dt> 
<dd>include generic repeat model</dd> 
<dt><b>-o</b></dt> 
<dd>include reverse ORF model</dd> 
<dt><b>-x</b></dt> 
<dd>use explicit duration intron model</dd> 
<dt><b>-t</b></dt> 
<dd>include C.elegans trans-splicing, requires <b>-p</b>, <b>-5</b></dd> 
<dt><b>-Z</b></dt> 
<dd>&lt;clade&gt; sets clade-specific values (worm, fly, plant)</dd> 
<dt><b>-1</b></dt> 
<dd>single gene model</dd> 
<dt><b>-c</b> &lt;score&gt;</dt> 
<dd>include GC-AG splice donor model</dd>
</dl>
