---
title: "bregex(8)"
name: "bregex"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bregex/"
description: "bregex – Bacula's 'regex' engine"
---

<p> bregex – Bacula's 'regex' engine</p> <h2>SYNOPSIS</h2>
<pre><code>bregex [options] -f &lt;data-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>bregex</b> command. <br/> This program can be useful for testing regex expressions to be applied against a list of filenames.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-?</b></dt> 
<dd>Show version and usage of program.</dd> 
<dt><b>-d </b><i>nn</i></dt> 
<dd>Set debug level to <i>nn</i>.</dd> 
<dt><b>-dt</b></dt> 
<dd>Print timestamp in debug output</dd> 
<dt><b>-f &lt;data-file&gt;</b></dt> 
<dd>The data-file is a filename that contains lines of data to be matched (or not) against one or more patterns. When the program is run, it will prompt you for a regular expression pattern, then apply it one line at a time against the data in the file. Each line that matches will be printed preceded by its line number. You will then be prompted again for another pattern.</dd> 
<dt><b>-n</b></dt> 
<dd>Print lines that do not match</dd> 
<dt><b>-l</b></dt> 
<dd>Suppress lines numbers.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-regex/">regex</a>(7)</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Bruno Friedmann &lt;bruno@ioda-net.ch&gt;. This man page document is released under the BSD 2-Clause license.</p>
