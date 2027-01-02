---
title: "hxaddid(1)"
name: "hxaddid"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxaddid/"
description: "hxaddid – add IDs to selected elements"
---

<p>hxaddid – add IDs to selected elements</p> <h2>SYNOPSIS</h2>
<pre><code>hxaddid [ -x ] [--] elem|.class|elem.class [ file-or-URL ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>hxaddid</b> command copies an HTML or XML file to standard output, while adding element IDs to the specified elements or classes.</p>
<p>For example, given the input</p>

<pre>&lt;p&gt;A paragraph without an ID&lt;/p&gt;
</pre>
<p>the command</p>

<pre>hxaddid p
</pre>
<p>will output</p>

<pre>&lt;p id=&quot;a-paragraph&quot;&gt;A paragraph without an ID&lt;/p&gt;
</pre>

<p>If you specify a class using <b>.class</b> then IDs will only be added to elements that contain that class. And if you specify an element and a class using <b>elem.class</b> then IDs will only be added to the specified elements that contain the specified class.</p>
<p>If two elements would naturally generate the same ID, a number is added to the ID name (starting with 0) to make sure the IDs are unique. IDs are not added to matching elements that already contain an ID.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-x</b></dt> 
<dd>Use XML conventions: empty elements are written with a slash at the end: &lt;IMG /&gt;. Also causes the element to be matched case-sensitively.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operands are supported:</p>
<dl> 
<dt><i>elem</i></dt> 
<dd>The name of element to select.</dd> 
<dt><i>.class</i></dt> 
<dd>The name of class to select.</dd> 
<dt><i>elem.class</i></dt> 
<dd>The name of element that contains class to select.</dd> 
<dt><i>file-or-URL</i></dt> 
<dd>The name or URL of an HTML or XHTML file.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful completion.</dd> 
<dt><b>&gt; 0</b></dt> 
<dd>An error occurred in the parsing of one of the HTML or XML files.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>To use a proxy to retrieve remote files, set the environment variables <b>http_proxy</b> or <b>ftp_proxy</b>. E.g., <b>http_proxy=&quot;http://localhost:8080/&quot;</b></p> <h2>BUGS</h2>
<p>Assumes UTF-8 as input. Doesn't expand character entities. Instead pipe the input through <b>hxunent</b>(1) and <b>asc2xml</b>(1) to convert it to UTF-8.</p>
<p><b>hxaddid</b> tries first to generate &quot;readable&quot; IDs, by forming the ID out of the letters and digits found in the content of the element and falls back to generating arbitrary IDs if it doesn't find enough. However, the algorithm in this version is primitive and only gives reasonable results for ASCII letters and digits.</p>
<p>Remote files (specified with a URL) are currently only supported for HTTP. Password-protected files or files that depend on HTTP &quot;cookies&quot; are not handled. (You can use tools such as <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) or <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1) to retrieve such files.)</p> <h2>SEE ALSO</h2>
<p><b>asc2xml</b>(1), <b>hxprune</b>(1), <b>hxnormalize</b>(1), <b>hxnum</b>(1), <b>hxtoc</b>(1), <b>hxunent</b>(1), <b>xml2asc</b>(1), <b>UTF-8</b> (RFC 2279)</p>
