---
title: "hxextract(1)"
name: "hxextract"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxextract/"
description: "hxextract – extract selected elements from a HTML or XML file"
---

<p>hxextract – extract selected elements from a HTML or XML file</p> <h2>SYNOPSIS</h2>
<pre><code>hxextract [ -h | -? ] [ -x ] [ -s text ] [ -e text ] [ -b base ] element-or-class [ -c configfile | file-or-URL ]</code></pre><h2>DESCRIPTION</h2>
<p><b>hxextract</b> outputs all elements with a certain name and/or class.</p>
<p>Input must be well-formed, since no HTML heuristics are applied.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-x</b></dt> 
<dd>Use XML format conventions.</dd> 
<dt><b>-s</b><i> text</i></dt> 
<dd>Insert <i>text</i> at the start of the output.</dd> 
<dt><b>-e</b><i> text</i></dt> 
<dd>Insert <i>text</i> at the end of the output.</dd> 
<dt><b>-b</b><i> base</i></dt> 
<dd>URL base</dd> 
<dt><b>-c</b><i> configfile</i></dt> 
<dd>Read @chapter lines from <i>configfile</i> (lines must be of the form &quot;@chapter filename&quot;) and extract elements from each of those files.</dd> 
<dt><b>-h</b>, <b>-?</b></dt> 
<dd>Print command usage.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operands are supported:</p>
<dl> 
<dt><i>element-or-class</i></dt> 
<dd>The name of an element to extract (e.g., &quot;H2&quot;), or the name of a class preceded by &quot;.&quot; (e.g., &quot;.example&quot;) or a combination of both (e.g., &quot;H2.example&quot;).</dd> 
<dt><i>file-or-URL</i></dt> 
<dd>A file name or a URL. To read from standard input, use &quot;-&quot;.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>To use a proxy to retrieve remote files, set the environment variables <b>http_proxy</b> and <b>ftp_proxy</b>. E.g., <b>http_proxy=&quot;http://localhost:8080/&quot;</b></p> <h2>BUGS</h2>
<p>Remote files (specified with a URL) are currently only supported for HTTP. Password-protected files or files that depend on HTTP &quot;cookies&quot; are not handled. (You can use tools such as <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) or <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1) to retrieve such files.)</p> <h2>SEE ALSO</h2>
<p><b>hxselect</b>(1)</p>
