---
title: "mkd2html(1)"
name: "mkd2html"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkd2html/"
description: "mkd2html – markdown to html converter"
---

<p><code>mkd2html</code> – markdown to html converter</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mkd2html</code></td> <td>[<code>-css</code> file] [<code>-header</code> string] [<code>-footer</code> string] [file]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mkd2html</code> utility parses a <a href="/docs/linux/man/7-markdown/">markdown</a>(7)-formatted textfile (or stdin if not specified,) and generates a web page. It reads <var>file</var> or <var>file.text</var> <br/> and writes the result in <var>file.html</var> (where file is the passed argument.)</p>
<p><code>mkd2html</code> is part of discount.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-css</code> <var>file</var></dt> 
<dd>Specifies a CSS file.</dd> 
<dt><code>-header</code> <var>string</var></dt> 
<dd>Specifies a line to add to the &lt;header&gt; tag.</dd> 
<dt><code>-footer</code> <var>string</var></dt> 
<dd>Specifies a line to add before the &lt;body&gt; tag.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>The <code>mkd2html</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-markdown/">markdown</a>(1), markdown(3), <a href="/docs/linux/man/7-markdown/">markdown</a>(7), <a href="/docs/linux/man/7-mkd-extensions/">mkd-extensions</a>(7).</p> <h2>AUTHOR</h2>
<p>David Parsons (<code>orc@pell.portland.or.us</code>)</p>
