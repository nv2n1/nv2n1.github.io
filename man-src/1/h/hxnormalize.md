---
title: "hxnormalize(1)"
name: "hxnormalize"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxnormalize/"
description: "hxnormalize – pretty-print an HTML file"
---

<p>hxnormalize – pretty-print an HTML file</p> <h2>SYNOPSIS</h2>
<pre><code>hxnormalize [ -x ] [ -e ] [ -d ] [ -s ] [ -L ] [ -i indent ] [ -l line-length ] [ -c commentmagic ] [ file-or-URL ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>hxnormalize</b> command pretty-prints an HTML file, and also tries to fix small errors. The output is the same HTML, but with a maximum line length and with optional indentation to indicate the nesting level of each line.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-x</b></dt> 
<dd>Use XML conventions: empty elements are written with a slash at the end: &lt;IMG /&gt;. Implies <b>-e</b>.</dd> 
<dt><b>-e</b></dt> 
<dd>Always insert endtags, even if HTML does not require them (for example: &lt;/p&gt; and &lt;/li&gt;).</dd> 
<dt><b>-d</b></dt> 
<dd>Omit the DOCTYPE from the output.</dd> 
<dt><b>-i</b><i> indent</i></dt> 
<dd>Set the number of spaces to indent each nesting level. Default is 2. Not all elements cause an indent. In general, elements that can occur in a block environment are started on a new line and cause an indent, but inline elements, such as EM and SPAN do not cause an indent.</dd> 
<dt><b>-l</b><i> line-length</i></dt> 
<dd>Sets the maximum length of lines. <b>hxnormalize</b> will wrap lines so that all lines are as long as possible, but no longer than this length. Default is 72. Words that are longer than the line length will not be broken, and will extend past this length. A “word” is a sequence of characters delimited by white space.) The content of the STYLE, SCRIPT and PRE elements will not be line-wrapped.</dd> 
<dt><b>-s</b></dt> 
<dd>Omit &lt;span&gt; tags that don't have any attributes.</dd> 
<dt><b>-L</b></dt> 
<dd>Remove redundant &quot;lang&quot; and &quot;xml:lang&quot; attributes. (I.e., those whose value is the same as the language inherited from the parent element.)</dd> 
<dt><b>-c</b><i> commentmagic</i></dt> 
<dd>Comments are normally placed right after the preceding text. That is usually correct for short comments, but some comments are meant to be on a separate line. <i>commentmagic</i> is a string and when that string occurs inside a comment, <b>hxnormalize</b> will output an empty line before that comment. E.g. <b>-c &quot;====&quot;</b> can be used to put all comments that contain &quot;====&quot; on a separate line, preceded by an empty line. By default, no comments are treated that way.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>file-or-URL</i></dt> 
<dd>The name or URL of an HTML file. If absent, standard input is read instead.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful completion.</dd> 
<dt><b>&gt; 0</b></dt> 
<dd>An error occurred in the parsing of the HTML file. <b>hxnormalize</b> will try to correct the error and produce output anyway.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>To use a proxy to retrieve remote files, set the environment variables <b>http_proxy</b> and <b>ftp_proxy</b>. E.g., <b>http_proxy=&quot;http://localhost:8080/&quot;</b></p> <h2>BUGS</h2>
<p>The error recovery for incorrect HTML is primitive.</p>
<p><b>hxnormalize</b> will not omit an endtag if the white space after it could possibly be significant. E.g., it will not remove the first &lt;/p&gt; from &quot;&lt;div&gt;&lt;p&gt;text&lt;/p&gt; &lt;p&gt;text&lt;/p&gt;&lt;/div&gt;&quot;.</p>
<p><b>hxnormalize</b> can currently only retrieve remote files over HTTP. It doesn't handle password-protected files, nor files whose content depends on HTTP &quot;cookies.&quot;</p> <h2>SEE ALSO</h2>
<p><b>asc2xml</b>(1), <b>xml2asc</b>(1), <b>UTF-8</b> (RFC 2279)</p>
