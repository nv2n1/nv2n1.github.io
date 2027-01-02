---
title: "quorum_create_database(1)"
name: "quorum_create_database"
section: "1"
letter: "q"
url: "/docs/linux/man/1-quorum_create_database/"
description: "quorum_create_database – create database of k-mers for quorum error corrector"
---

<p>quorum_create_database – create database of k-mers for quorum error corrector</p> <h2>SYNOPSIS</h2>
<pre><code>create_database_cmdline [options] reads:path+</code></pre><h2>DESCRIPTION</h2>
<p>Create database of k-mers for quorum error corrector</p>
<p>Create k-mer database for quorum_error_correct</p> <h2>OPTIONS</h2>
<p>default value in (), *required:</p>
<dl> 
<dt><b>-s</b>, <b>--size</b>=<i>uint64</i></dt> 
<dd>*Initial hash size</dd> 
<dt><b>-m</b>, <b>--mer</b>=<i>uint32</i></dt> 
<dd>*Mer length</dd> 
<dt><b>-b</b>, <b>--bits</b>=<i>uint32</i></dt> 
<dd>*Bits for value field</dd> 
<dt><b>-q</b>, <b>--min-qual-value</b>=<i>uint32</i></dt> 
<dd>Min quality as an int</dd> 
<dt><b>-Q</b>, <b>--min-qual-char</b>=<i>string</i></dt> 
<dd>Min quality as a ASCII character</dd> 
<dt><b>-t</b>, <b>--threads</b>=<i>uint32</i></dt> 
<dd>Number of threads (1)</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>path</i></dt> 
<dd>Output file (combined_database)</dd> 
<dt><b>-p</b>, <b>--reprobe</b>=<i>int32</i></dt> 
<dd>Maximum number of reprobes (126)</dd> 
<dt><b>-U</b>, <b>--usage</b></dt> 
<dd>Usage</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>This message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Version</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
