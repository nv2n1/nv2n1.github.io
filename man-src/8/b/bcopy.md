---
title: "bcopy(8)"
name: "bcopy"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bcopy/"
description: "bcopy – Bacula's 'Copy from tape'"
---

<p> bcopy – Bacula's 'Copy from tape'</p> <h2>SYNOPSIS</h2>
<pre><code>bcopy [options] input-archive output-archive</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>bcopy</b> command.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-?</b></dt> 
<dd>Show version and usage of program.</dd> 
<dt><b>-b </b><i>bootstrap</i></dt> 
<dd>Specify a bootstrap file.</dd> 
<dt><b>-c </b><i>config</i></dt> 
<dd>Specify configuration file.</dd> 
<dt><b>-d </b><i>nn</i></dt> 
<dd>Set debug level to <i>nn</i>.</dd> 
<dt><b>-dt</b></dt> 
<dd>Print timestamp in debug output.</dd> 
<dt><b>-i </b><i>input</i></dt> 
<dd>Specify input Volume names (separated by '|')</dd> 
<dt><b>-o </b><i>output</i></dt> 
<dd>Specify output Volume names (separated by '|')</dd> 
<dt><b>-p</b></dt> 
<dd>Proceed in spite of I/O errors.</dd> 
<dt><b>-w </b><i>directory</i></dt> 
<dd>Specify working directory (default <i>/tmp</i>).</dd> 
<dt><b>-v</b></dt> 
<dd>Set verbose mode.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>bls</b>(1), <b>bextract</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Jose Luis Tallon &lt;jltallon@adv-solutions.net&gt;.</p> <h2>COPYRIGHT</h2>
<p>This man page document is released under the BSD 2-Clause license.</p>
