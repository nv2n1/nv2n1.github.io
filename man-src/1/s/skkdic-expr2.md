---
title: "skkdic-expr2(1)"
name: "skkdic-expr2"
section: "1"
letter: "s"
url: "/docs/linux/man/1-skkdic-expr2/"
description: "skkdic-expr2 – manipulate skk dictionaries"
---

<p>skkdic-expr2 – manipulate skk dictionaries</p> <h2>SYNOPSIS</h2>
<pre><code>skkdic-expr2 [-d dir] [-o file] [-O] jisho1 {+-} jisho2 ...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>skkdic-expr2</b> is a program that merges/subtracts dictionary files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d dir</b></dt> 
<dd>Use <b>dir</b> as a temporary directory instead of /tmp.</dd> 
<dt><b>-o file</b></dt> 
<dd>Output the result to <b>file</b> instead of standard output.</dd> 
<dt><b>-O</b></dt> 
<dd>Leave &quot;okurigana&quot; entries in the result.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>skkdic-expr2 jisho1 + jisho2 - jisho3</b></dt> 
<dd>Merge entries in jisho1 and in jisho2, remove entries in jisho3, and print the result to standard output.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Takao KAWAMURA &lt;kawamura@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
