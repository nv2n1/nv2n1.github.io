---
title: "pesubst(1)"
name: "pesubst"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pesubst/"
description: "pesubst – perl-regexp stream substitution"
---

<p>pesubst – perl-regexp stream substitution</p> <h2>Syntax</h2>
<p><b>pesubst</b> [<b>-f</b>] [<b>-s</b> <i>pattern</i>] [<b>-d</b> <i>pattern</i>] [<b>-m</b> <i>modifiers</i>] <i>file</i>...</p> <h2>Description</h2>
<p>pesubst can substitute strings in streams and files, and does so by using the Perl engine. It obsoletes <a href="/docs/linux/man/1-sed/">sed</a>(1) for simple substitution tasks.</p> <h2>Options</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>Fill the replacement string with NULs to bring it up to the size of the original string.</dd> 
<dt><b>-s</b> <i>pattern</i></dt> 
<dd>Source pattern to search for in files. This can be any valid Perl regular expression. Files are slurped in as a whole, so matching across newlines should be no problem (with the -ms flag).</dd> 
<dt><b>-d</b> <i>pattern</i></dt> 
<dd>Destination (replacement) string. This can be any valid string Perl accepts. For details see the <b><a href="/docs/linux/man/1-perlre/">perlre</a></b>(1) manpage.</dd> 
<dt><b>-m</b> <i>modifiers</i></dt> 
<dd>A string of modifiers to apply to the regex. See below.</dd>
</dl> <h2>Modifiers</h2>
<dl> 
<dt><b>e</b></dt> 
<dd>Evaluate the right side as an expression.</dd> 
<dt><b>g</b></dt> 
<dd>Replace globally, i.e., all occurrences. <b>This is always enabled in</b> <b>pesubst.</b></dd> 
<dt><b>i</b></dt> 
<dd>Do case-insensitive pattern matching.</dd> 
<dt><b>m</b></dt> 
<dd>Treat string as multiple lines. That is, change &quot;^&quot; and &quot;$&quot; from matching the start or end of the string to matching the start or end of any line anywhere within the string.</dd> 
<dt><b>o</b></dt> 
<dd>Compile pattern only once.</dd> 
<dt><b>s</b></dt> 
<dd>Treat string as single line. That is, change &quot;.&quot; to match any character whatsoever, even a newline, which normally it would not match.</dd> 
<dt><b>x</b></dt> 
<dd>Extend your pattern's legibility by permitting whitespace and comments.</dd>
</dl> <h2>Examples</h2>
<p>Change all occurrences of foo (case-insensitive) to bar:</p>

<pre>	pesubst -s foo -d bar -ms myfile</pre>
<p>Change all Shell-style comments into C++ ones:</p>

<pre>	pesubst -s '^#' -d // -mm myfile</pre>
<p>Using both the &quot;m&quot; and &quot;i&quot; flags:</p>

<pre>	pesubst -s '^#INCLUDE\s+' -d '#include ' -mmi myfile.c</pre> <h2>See also</h2>
<p><b>hxtools</b>(7), <b>pegrep</b>(1)</p>
