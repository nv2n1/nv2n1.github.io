---
title: "grepseq(1)"
name: "grepseq"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grepseq/"
description: "grepseq – <optional description of the program>"
---

<p>grepseq – &lt;optional description of the program&gt;</p> <h2>SYNOPSIS</h2>
<pre><code>grepseq [options] &lt;pattern&gt; &lt;files ...&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-c</b>, <b>--count</b></dt> 
<dd>Suppress normal output; instead print a count of matching lines for each input file. With the <b>-v</b>, <b>--invert-match</b> option (see below), count non-matching lines.</dd> 
<dt><b>-H</b>, <b>--with-filename</b></dt> 
<dd>Print the filename for each match.</dd> 
<dt><b>-i</b>, <b>--ignore-case</b></dt> 
<dd>Ignore case distinctions in both the pattern and input files.</dd> 
<dt><b>-m</b> NUM, <b>--max-count</b>=<i>NUM</i></dt> 
<dd>Stop reading a file after NUM matching lines. When the <b>-c</b> or <b>--count</b> option is also used, grepseq does not output a count greater than NUM. When the <b>-v</b> or <b>--invert-match</b> option is also used, grep stops after outputting NUM non-matching lines.</dd> 
<dt><b>-N</b>, <b>--names-only</b></dt> 
<dd>Search only sequence names. Cannot be used with <b>-S</b>.</dd> 
<dt><b>-S</b>, <b>--sequences-only</b></dt> 
<dd>Search only sequences. Cannot be used with <b>-N</b>.</dd> 
<dt><b>-v</b>, <b>--invert-match</b></dt> 
<dd>Invert the sense of matching, to select non-matching lines.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
