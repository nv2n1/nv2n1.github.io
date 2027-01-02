---
title: "picopore-rename(1)"
name: "picopore-rename"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picopore-rename/"
description: "picopore-rename – renaming groups and datasets within Oxford Nanopore Technologies FAST5 files"
---

<p>picopore-rename – renaming groups and datasets within Oxford Nanopore Technologies FAST5 files</p> <h2>SYNOPSIS</h2>
<pre><code>[-h] -p PATTERN -r REPLACEMENT [-v] [-y] [-t INT] [--prefix STR] [--skip-root] [--print-every INT] [input [input ...]]</code></pre><h2>DESCRIPTION</h2>
<p>A tool for renaming groups and datasets within Oxford Nanopore Technologies FAST5 files</p> <h2>OPTIONS</h2> <h3>positional arguments:</h3>
<dl> 
<dt>input</dt> 
<dd>list of directories or fast5 files to shrink</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-p</b> PATTERN, <b>--pattern</b> PATTERN</dt> 
<dd>String or regex to replace</dd> 
<dt><b>-r</b> REPLACEMENT, <b>--replacement</b> REPLACEMENT</dt> 
<dd>String or regex replacement for PATTERN</dd> 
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
