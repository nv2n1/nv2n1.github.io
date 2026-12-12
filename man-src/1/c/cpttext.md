---

title: "cpttext(1)"
name: "cpttext"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpttext/"
description: "cpttext – print text coloured by a GMT colour palette table (cpt) file."
---

<p> cpttext &#8211; print text coloured by a GMT colour palette table (cpt) file. </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>cpttext</code> [-h] [-H] [-t&nbsp;<i>text</i>] [-v] [-V] [<i>file</i>]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>The <code>cpttext</code> program prints text in the colours specified by the <code><a href="/docs/linux/man/1-gmt/">GMT</a></code>(1) colour palette table (cpt) file. Currently only HTML output is supported. </dd>
<p> The program will read the cpt file from stdin if a <i>file</i> is not specified as the final argument, and writes to stdout.</p>
<h2>OPTIONS</h2>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Brief help.</dd></dl>
<p> <code>-H</code>, <code>--html</code></p>
<dl>
<dd> Output in HTML format (the default, so this switch is redundant).</dd></dl>
<p> <code>-t</code>, <code>--text</code> <i>string</i></p>
<dl>
<dd> The text to print, which should be quoted if containing whitespace.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Verbose operation.</dd></dl>
<p> <code>-V</code>, <code>--version</code></p>
<dl>
<dd> Version information.</dd></dl>
<h2>EXAMPLE</h2>
<p> Colour some Lorem ipsum text in HTML: </p>
<dl>
<dd>
<pre>
  cpttext -H -t &quot;Lorem ipsum dolor sit amet&quot; test.cpt
</pre>
</dd></dl>
<h2>AUTHOR</h2>
<p> J.J. Green</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-gmt/">GMT</a></code>(1). </p>
