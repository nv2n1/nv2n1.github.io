---

title: "check-regexp(1)"
name: "check-regexp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-check-regexp/"
description: "check-regexp – test regular expressions from the command line"
---

<p>check-regexp – test regular expressions from the command line</p> <h2>SYNOPSIS</h2>
<pre><code>check-regexp 'regular expression' 'string1' 'string2' ...</code></pre><h2>DESCRIPTION</h2>
<p>check-regexp (GNU Source-highlight)</p>
<p>You simply pass as the first command line argument the regular expression and then the strings you want to try to match. <br/> It is crucial, in order to avoid shell substitutions, to enclose both the expression and the strings in single quotes.</p>
<p>The program then prints some information about the possibly successful matching. <br/> In the output the what[0] part represents the whole match, and the what[i] part represents the i-th marked subexpression that matched.</p>
<p>The program also prints possible prefix and suffix.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>check-regexp was written by Lorenzo Bettini &lt;www.lorenzobettini.it&gt;. This man page was written by Cesare Tirabassi &lt;norsetto@ubuntu.com&gt;.</p>
