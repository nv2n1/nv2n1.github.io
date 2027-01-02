---
title: "abyss-fixmate(1)"
name: "abyss-fixmate"
section: "1"
letter: "a"
url: "/docs/linux/man/1-abyss-fixmate/"
description: "abyss-fixmate – Fill the paired-end fields of SAM alignments"
---

<p>abyss-fixmate – Fill the paired-end fields of SAM alignments</p> <h2>SYNOPSIS</h2>
<pre><code>abyss-fixmate [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Write read pairs that map to the same contig to the file SAME. Write read pairs that map to different contigs to stdout. Alignments may be in FILE(s) or standard input.</p>
<dl> 
 
<dd>Options:</dd>
</dl>
<dl> 
<dt><b>--no-qname</b></dt> 
<dd>set the qname to * [default]</dd> 
<dt><b>--qname</b></dt> 
<dd>do not alter the qname</dd> 
<dt><b>--all</b></dt> 
<dd>print all alignments</dd> 
<dt><b>--diff</b></dt> 
<dd>print alignments that align to different contigs [default]</dd> 
<dt><b>-l</b>, <b>--min-align</b>=<i>N</i></dt> 
<dd>the minimal alignment size [1]</dd> 
<dt><b>-s</b>, <b>--same</b>=<i>SAME</i></dt> 
<dd>write properly-paired reads to this file</dd> 
<dt><b>-h</b>, <b>--hist</b>=<i>FILE</i></dt> 
<dd>write the fragment size histogram to FILE</dd> 
<dt><b>-c</b>, <b>--cov</b>=<i>FILE</i></dt> 
<dd>write the physical coverage to FILE</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>display verbose output</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>--db</b>=<i>FILE</i></dt> 
<dd>specify path of database repository in FILE</dd> 
<dt><b>--library</b>=<i>NAME</i></dt> 
<dd>specify library NAME for sqlite</dd> 
<dt><b>--strain</b>=<i>NAME</i></dt> 
<dd>specify strain NAME for sqlite</dd> 
<dt><b>--species</b>=<i>NAME</i></dt> 
<dd>specify species NAME for sqlite</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Shaun Jackman.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;abyss-users@bcgsc.ca&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2014 Canada's Michael Smith Genome Sciences Centre</p>
