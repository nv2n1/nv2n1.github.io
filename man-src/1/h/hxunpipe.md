---
title: "hxunpipe(1)"
name: "hxunpipe"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxunpipe/"
description: "hxunpipe – convert output of hxpipe back to XML format"
---

<p>hxunpipe – convert output of hxpipe back to XML format</p> <h2>SYNOPSIS</h2>
<pre><code>hxunpipe [ -b ] [ file-or-URL ]</code></pre><h2>DESCRIPTION</h2>
<p><b>hxunpipe</b> takes the output of <b>hxpipe</b>(1) (or of <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a></b>(1)) and turns it back into XML/SGML mark-up.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Normally, <b>hxunpipe</b> assumes the input was made by hxpipe, i.e., the input may contain character entities but will never contain SGML/XML delimiters (&lt;&gt;&amp;&quot;') that need to be escaped. When the input was made by (o)nsgmls, however, the entities will have been expanded and the input may contain SGML/XML delimiters. The option <b>-b</b> causes <b>hxunpipe</b> to look for those delimiters and escape them: &quot;&lt;&quot; as &quot;&amp;lt;&quot;, &quot;&gt;&quot; as &quot;&amp;gt;&quot;, &quot;&amp;&quot; as &quot;&amp;amp;&quot;, &quot;&quot;&quot; as &quot;&amp;quot;&quot; and &quot;'&quot; as &quot;&amp;apos;&quot;.</dd>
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
<dd>An error occurred in the input.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>To use a proxy to retrieve remote files, set the environment variables <b>http_proxy</b> and <b>ftp_proxy</b>. E.g., <b>http_proxy=&quot;http://localhost:8080/&quot;</b></p> <h2>BUGS</h2>
<p>Not all syntax errors in the input are recognized.</p>
<p><b>hxunpipe</b> can currently only retrieve remote files over HTTP. It doesn't handle password-protected files, nor files whose content depends on HTTP &quot;cookies.&quot;</p> <h2>SEE ALSO</h2>
<p><b>hxpipe</b>(1), <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a></b>(1).</p>
