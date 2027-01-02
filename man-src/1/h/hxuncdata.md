---
title: "hxuncdata(1)"
name: "hxuncdata"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxuncdata/"
description: "hxuncdata – replace CDATA sections by character entities"
---

<p>hxuncdata – replace CDATA sections by character entities</p> <h2>SYNOPSIS</h2>
<pre><code>hxuncdata [ xml-file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>hxuncdata</b> replaces CDATA sections by character entities. The input is scanned for occurrences of &quot;&lt;![CDATA[&quot; and corresponding &quot;]]&gt;&quot;. Those strings are removed and all occurrences of &quot;&amp;&quot;, &quot;&lt;&quot; and &quot;&gt;&quot; in between them will be replaced by &quot;&amp;amp;&quot;, &quot;&amp;lt;&quot; and &quot;&amp;gt;&quot; respectively.</p>
<p>The input must be 1 byte per character. If it is not, convert it to UTF-8 first.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Show command usage.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>xml-file</i></dt> 
<dd>The file to work on.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>UTF-8</b> (RFC 2279)</p>
