---
title: "xml2asc(1)"
name: "xml2asc"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xml2asc/"
description: "xml2asc – convert UTF-8 to &#nnn; entities"
---

<p>xml2asc – convert UTF-8 to &amp;#nnn; entities</p> <h2>SYNOPSIS</h2>
<pre><code>xml2asc</code></pre><h2>DESCRIPTION</h2>
<p>Reads an UTF-8 encoded text from standard input and writes to standard output, converting all non-ASCII characters to &amp;#nnn; entities, so that the result is ASCII-encoded.</p>
<p>One example use is to convert ISO-8859-1 to ASCII with &amp;#nnn; entities, by first running <b>asc2xml</b> to convert ISO-8859-1 to UTF-8 and then pipe the result into <b>xml2asc</b> to convert to ASCII with &amp;#nnn; entities for all accented characters.</p>
<p>To test if a file is correct UTF-8, ignore the output and test the exit code, e.g. in Bash:</p>

<pre>xml2asc &lt;myfile &gt;/dev/null &amp;&amp; echo &quot;OK&quot; || echo &quot;Fail&quot;
</pre>
 <h2>DIAGNOSTICS</h2>
<p><b>xml2asc</b> returns with a non-zero exit code if the input was not UTF-8.</p> <h2>SEE ALSO</h2>
<p><b>asc2xml</b>(1), <b>UTF-8</b> (RFC 2279)</p> <h2>BUGS</h2>
<p>Doesn't distinguish mark-up from content, so if the input uses non-ASCII characters in XML element names, they will be output with numerical entities in them, which is not legal in XML.</p>
