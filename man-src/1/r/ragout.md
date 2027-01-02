---
title: "ragout(1)"
name: "ragout"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ragout/"
description: "ragout – Chromosome assembly with multiple references"
---

<p>ragout – Chromosome assembly with multiple references</p> <h2>SYNOPSIS</h2>
<pre><code>ragout [-h] [-o output_dir] [-s {sibelia,maf,hal}] [--refine] [--solid-scaffolds] [--overwrite] [--repeats] [--debug] [-t THREADS] [--version] recipe_file</code></pre><h2>OPTIONS</h2> <h3>positional arguments:</h3>
<dl> 
<dt>recipe_file</dt> 
<dd>path to recipe file</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-o</b> output_dir, <b>--outdir</b> output_dir</dt> 
<dd>output directory (default: ragout-out)</dd> 
<dt><b>-s</b> {sibelia,maf,hal}, <b>--synteny</b> {sibelia,maf,hal}</dt> 
<dd>backend for synteny block decomposition (default: sibelia)</dd> 
<dt><b>--refine</b></dt> 
<dd>enable refinement with assembly graph (default: False)</dd> 
<dt><b>--solid-scaffolds</b></dt> 
<dd>do not break input sequences - disables chimera detection module (default: False)</dd> 
<dt><b>--overwrite</b></dt> 
<dd>overwrite results from the previous run (default: False)</dd> 
<dt><b>--repeats</b></dt> 
<dd>enable repeat resolution algorithm (default: False)</dd> 
<dt><b>--debug</b></dt> 
<dd>enable debug output (default: False)</dd> 
<dt><b>-t</b> THREADS, <b>--threads</b> THREADS</dt> 
<dd>number of threads for synteny backend (default: 1)</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
