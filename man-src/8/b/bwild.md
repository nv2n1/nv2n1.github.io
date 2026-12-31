---
title: "bwild(8)"
name: "bwild"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bwild/"
description: "bwild – Bacula's 'wildcard' engine"
---

<p> bwild – Bacula's 'wildcard' engine</p> <h2>SYNOPSIS</h2>
<pre><code>bwild [options] -f &lt;data-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>bwild</b> command. <br/> This is a simple program that will allow you to test wild-card expressions against a file of data.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-?</b></dt> 
<dd>Show version and usage of program.</dd> 
<dt><b>-d </b><i>nn</i></dt> 
<dd>Set debug level to <i>nn</i>.</dd> 
<dt><b>-dt</b></dt> 
<dd>Print timestamp in debug output</dd> 
<dt><b>-f &lt;data-file&gt;</b></dt> 
<dd>The data-file is a filename that contains lines of data to be matched (or not) against one or more patterns. When the program is run, it will prompt you for a wild-card pattern, then apply it one line at a time against the data in the file. Each line that matches will be printed preceded by its line number. You will then be prompted again for another pattern. <br/> Enter an empty line for a pattern to terminate the program. You can print only lines that do not match by using the -n option, and you can suppress printing of line numbers with the -l option.</dd> 
<dt><b>-n</b></dt> 
<dd>Print lines that do not match</dd> 
<dt><b>-l</b></dt> 
<dd>Suppress lines numbers.</dd> 
<dt><b>-i</b></dt> 
<dd>use case insensitive match.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3)</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Bruno Friedmann &lt;bruno@ioda-net.ch&gt;. This man page document is released under the BSD 2-Clause license.</p>
