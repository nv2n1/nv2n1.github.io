---
title: "picopore(1)"
name: "picopore"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picopore/"
description: "picopore – reducing the size of an Oxford Nanopore Technologies dataset without losing any data"
---

<p>picopore – reducing the size of an Oxford Nanopore Technologies dataset without losing any data</p> <h2>SYNOPSIS</h2>
<pre><code>picopore [-h] --mode {lossless,deep-lossless,raw} [--revert] [--fastq] [--summary] [--manual STR] [-v] [-y] [-t INT] [--prefix STR] [--skip-root] [--print-every INT] [input [input ...]]</code></pre><h2>DESCRIPTION</h2>
<p>A tool for reducing the size of an Oxford Nanopore Technologies dataset without losing any data</p> <h2>OPTIONS</h2> <h3>See also:</h3>
<dl> 
<dt>picopore-realtime</dt> 
<dd>monitors a directory for new reads and compresses them in real time</dd> 
<dt>picopore-test</dt> 
<dd>compresses to temporary files and checks that all datasets and attributes are equal (lossless modes only)</dd> 
<dt>picopore-rename</dt> 
<dd>renames groups and datasets within FAST5 files</dd>
</dl> <h3>positional arguments:</h3>
<dl> 
<dt>input</dt> 
<dd>list of directories or fast5 files to shrink</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--mode</b> {lossless,deep-lossless,raw}</dt> 
<dd>choose compression mode</dd> 
<dt><b>--revert</b></dt> 
<dd>reverts files to original size (lossless modes only)</dd> 
<dt><b>--fastq</b>, <b>--no-fastq</b></dt> 
<dd>retain FASTQ data (raw mode only) (Default: <b>--fastq</b>)</dd> 
<dt><b>--summary</b>, <b>--no-summary</b></dt> 
<dd>retain summary data (raw mode only) (Default: <b>--nosummary</b>)</dd> 
<dt><b>--manual</b> STR</dt> 
<dd>manually remove only groups whose paths contain STR (raw mode only, regular expressions permitted, overrides defaults)</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show version number and exit</dd> 
<dt><b>-y</b></dt> 
<dd>skip confirm step</dd> 
<dt><b>-t</b> INT, <b>--threads</b> INT</dt> 
<dd>number of threads (Default: 1)</dd> 
<dt><b>--prefix</b> STR</dt> 
<dd>add prefix to output files to prevent overwrite</dd> 
<dt><b>--skip-root</b>, <b>--no-skip-root</b></dt> 
<dd>ignore files in root input directories for albacore realtime compression (Default: <b>--no-skip-root</b>)</dd> 
<dt><b>--print-every</b> INT</dt> 
<dd>print a dot every approximately INT files, or <b>-1</b> to silence (Default: 100)</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
