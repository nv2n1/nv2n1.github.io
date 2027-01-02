---
title: "hxunxmlns(1)"
name: "hxunxmlns"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxunxmlns/"
description: "hxunxmlns – replace XML \"global names\" by Namespace prefixes"
---

<p>hxunxmlns – replace XML &quot;global names&quot; by Namespace prefixes</p> <h2>SYNOPSIS</h2>
<pre><code>hxunxmlns [ -- ] [ file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>hxunxmlns</b> is the reverse of <b>hxxmlns</b>(1). It converts element and attribute names of the form</p>

<pre>&lt;{URL1}foo {URL2}bar=&quot;...&quot;&gt;
</pre>
<p>to</p>

<pre>&lt;foo xmlns=&quot;URL1&quot; xmlns:x=&quot;URL2&quot; x:bar=&quot;...&quot;&gt;
</pre>

<p>The predefined XML Namespace is recognized and replaced by the prefix &quot;xml:&quot;.</p> <h2>DIAGNOSTICS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful completion.</dd> 
<dt><b>&gt; 0</b></dt> 
<dd>One or more errors occurred in the parsing of the file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>hxxmlns</b>(1)</p> <h2>BUGS</h2>
<p>The error recovery for incorrect XML is primitive.</p>
