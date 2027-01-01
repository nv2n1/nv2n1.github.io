---
title: "String::ShellQuote(3)"
name: "string-shellquote"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-shellquote/"
description: "String::ShellQuote – quote strings for passing through the shell"
---

<p>String::ShellQuote – quote strings for passing through the shell</p> <h2>SYNOPSIS</h2>
<pre><code>    $string = shell_quote @list;
    $string = shell_quote_best_effort @list;
    $string = shell_comment_quote $string;</code></pre><h2>DESCRIPTION</h2>
<p>This module contains some functions which are useful for quoting strings which are going to pass through the shell or a shell-like object.</p>
<dl> 
<dt><b>shell_quote</b> [<i>string</i>]...</dt> 
<dd><b>shell_quote</b> quotes strings so they can be passed through the shell. Each <i>string</i> is quoted so that the shell will pass it along as a single argument and without further interpretation. If no <i>string</i>s are given an empty string is returned. <p>If any <i>string</i> can't be safely quoted <b>shell_quote</b> will <b>croak</b>.</p> </dd> 
<dt><b>shell_quote_best_effort</b> [<i>string</i>]...</dt> 
<dd>This is like <b>shell_quote</b>, excpet if the string can't be safely quoted it does the best it can and returns the result, instead of dying.</dd> 
<dt><b>shell_comment_quote</b> [<i>string</i>]</dt> 
<dd><b>shell_comment_quote</b> quotes the <i>string</i> so that it can safely be included in a shell-style comment (the current algorithm is that a sharp character is placed after any newlines in the string). <p>This routine might be changed to accept multiple <i>string</i> arguments in the future. I haven't done this yet because I'm not sure if the <i>string</i>s should be joined with blanks ($&quot;) or nothing ($,). Cast your vote today! Be sure to justify your answer.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<pre>    $cmd = 'fuser 2&gt;/dev/null ' . shell_quote @files;
    @pids = split ' ', `$cmd`;
    print CFG &quot;# Configured by: &quot;,
                shell_comment_quote($ENV{LOGNAME}), &quot;\n&quot;;
</pre> <h2>BUGS</h2>
<p>Only Bourne shell quoting is supported. I'd like to add other shells (particularly cmd.exe), but I'm not familiar with them. It would be a big help if somebody supplied the details.</p> <h2>AUTHOR</h2>
<p>Roderick Schertler &lt;<i>roderick@argon.org</i>&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
