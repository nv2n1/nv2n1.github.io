---
title: "hxcount(1)"
name: "hxcount"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxcount/"
description: "hxcount – count elements and attributes in HTML or XML files"
---

<p>hxcount – count elements and attributes in HTML or XML files</p> <h2>SYNOPSIS</h2>
<pre><code>hxcount [ file-or-URL ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>hxcount</b> command counts the number of elements and attributes of each type that appears in the input and prints a report on stdout.</p> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>file-or-URL</i></dt> 
<dd>The name or URL of an HTML or XML file. If absent, standard input is read instead.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful completion.</dd> 
<dt><b>&gt; 0</b></dt> 
<dd>An error occurred in the parsing of the HTML or XML file. <b>hxcount</b> will try to recover from the error and produce output anyway.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>To use a proxy to retrieve remote files, set the environment variables <b>http_proxy</b> and <b>ftp_proxy</b>. E.g., <b>http_proxy=&quot;http://localhost:8080/&quot;</b></p> <h2>BUGS</h2>
<p>Don't trust the output if there were errors in the input.</p>
<p>Remote files (specified with a URL) are currently only supported for HTTP. Password-protected files or files that depend on HTTP &quot;cookies&quot; are not handled. (You can use tools such as <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) or <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1) to retrieve such files.)</p> <h2>SEE ALSO</h2>
<p><b>asc2xml</b>(1), <b>hxprune</b>(1), <b>hxnormalize</b>(1), <b>hxnum</b>(1), <b>hxtoc</b>(1), <b>hxunent</b>(1), <b>xml2asc</b>(1), <b>UTF-8</b> (RFC 2279)</p>
