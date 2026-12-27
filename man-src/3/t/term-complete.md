---
title: "Term::Complete(3)"
name: "term-complete"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-complete/"
description: "Term::Complete – Perl word completion module"
---

<p>Term::Complete – Perl word completion module</p> <h2>SYNOPSIS</h2>
<pre><code>    $input = Complete('prompt_string', \@completion_list);
    $input = Complete('prompt_string', @completion_list);</code></pre><h2>DESCRIPTION</h2>
<p>This routine provides word completion on the list of words in the array (or array ref).</p>
<p>The tty driver is put into raw mode and restored using an operating system specific command, in UNIX-like environments &quot;stty&quot;.</p>
<p>The following command characters are defined:</p>
<dl> 
<dt>&lt;tab&gt;</dt> 
<dd>Attempts word completion. Cannot be changed.</dd> 
<dt>^D</dt> 
<dd>Prints completion list. Defined by <i>$Term::Complete::complete</i><i></i>.</dd> 
<dt>^U</dt> 
<dd>Erases the current input. Defined by <i>$Term::Complete::kill</i><i></i>.</dd> 
<dt>&lt;del&gt;, &lt;bs&gt;</dt> 
<dd>Erases one character. Defined by <i>$Term::Complete::erase1</i><i></i> and <i></i><i>$Term::Complete::erase2</i><i></i>.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Bell sounds when word completion fails.</p> <h2>BUGS</h2>
<p>The completion character &lt;tab&gt; cannot be changed.</p> <h2>AUTHOR</h2>
<p>Wayne Thompson</p>
