---
title: "theme(1)"
name: "theme"
section: "1"
letter: "t"
url: "/docs/linux/man/1-theme/"
description: "theme – create a web page from a template file"
---

<p><code>theme</code> – create a web page from a template file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>theme</code></td> <td>[<code>-C</code> option-flags] [<code>-c</code> options] [<code>-d</code> root] [<code>-E</code>] [<code>-f</code>] [<code>-o</code> file] [<code>-p</code> pagename] [<code>-t</code> template] [<code>-V</code>] [textfile]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>theme</code> utility takes a <a href="/docs/linux/man/7-markdown/">markdown</a>(7)-formatted textfile (or stdin if not specified,) compiles it, and combines it with a <i>template</i> (page.theme by default) to produce a web page. If a path to the template is not specified, <code>theme</code> looks for page.theme in the current directory, then each parent directory up to the document root (set with <code>-d</code> or, if unset, the <i>root directory</i> of the system.) If page.theme is found, <code>theme</code> copies it to the output, looking for <i>&lt;?theme action?&gt;</i> html tags and processing the embedded <var>action</var> as appropriate.</p>
<p><code>theme</code> processes the following actions:</p>
<dl> 
<dt><var>author</var></dt> 
<dd>Prints the author name(s) from the mkd_doc_author(3) function.</dd> 
<dt><var>body</var></dt> 
<dd>Prints the formatted <a href="/docs/linux/man/7-markdown/">markdown</a>(7) input file.</dd> 
<dt><var>date</var></dt> 
<dd>Prints the date returned by mkd_doc_date(3) or, if none, the date the input file was last modified.</dd> 
<dt><var>dir</var></dt> 
<dd>Prints the directory part of the pagename</dd> 
<dt><var>include</var>(file)</dt> 
<dd>Prints the contents of file. <a href="/docs/linux/man/7-markdown/">Markdown</a>(7) translation will <i>NOT</i> be done on this file.</dd> 
<dt><var>source</var></dt> 
<dd>The filename part of the pagename.</dd> 
<dt><var>style</var></dt> 
<dd>Print any stylesheets (see <a href="/docs/linux/man/7-mkd-extensions/">mkd-extensions</a>(7)) found in the input file.</dd> 
<dt><var>title</var></dt> 
<dd>Print the title returned by mkd_doc_title(3), or, if that does not exist, the source filename.</dd> 
<dt><var>version</var></dt> 
<dd>Print the version of discount(7) that this copy of theme was compiled with.</dd>
</dl>
<p>If input is coming from a file and the output was not set with the <code>-o</code> option, <code>writes the output to</code> file-sans-text.html (if) <var>file</var> has a .text suffix, that will be stripped off and replaced with .html; otherwise a .html will be appended to the end of the filename.)</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-d</code> root</dt> 
<dd>Set the <i>document root</i> to <var>root</var></dd> 
<dt><code>-E</code></dt> 
<dd>Normally theme will not expand &lt;?theme body?&gt; or &lt;?theme toc?&gt; in the &lt;head&gt; section, or &lt;?theme style?&gt; in the &lt;body&gt; section, but the <code>-E</code> option overrides this and allows expansions everywhere.</dd> 
<dt><code>-f</code></dt> 
<dd>Forcibly overwrite existing html files.</dd> 
<dt><code>-o</code> filename</dt> 
<dd>Write the output to <var>filename</var>.</dd> 
<dt><code>-p</code> <var>path</var></dt> 
<dd>Set the pagename to <var>path</var>.</dd> 
<dt><code>-t</code> <var>filename</var></dt> 
<dd>Use <var>filename</var> as the template file.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>The <code>theme</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-markdown/">markdown</a>(1), markdown(3), <a href="/docs/linux/man/7-markdown/">markdown</a>(7), <a href="/docs/linux/man/7-mkd-extensions/">mkd-extensions</a>(7).</p> <h2>AUTHOR</h2>
<p>David Parsons (<code>orc@pell.portland.or.us</code>)</p>
