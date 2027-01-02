---
title: "wml::fmt::verbatim(3)"
name: "wml-fmt-verbatim"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-fmt-verbatim/"
description: "wml::fmt::verbatim – Really Preformatted Verbatim Text"
---

<p>wml::fmt::verbatim – Really Preformatted Verbatim Text</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::fmt::verbatim
 &lt;verbatim&gt;
 Text with &lt;,&gt; and &amp; characters,
     leading whitespaces and
 pre  formatted   blocks
 &lt;/verbatim&gt;
 #     To include the file ``bar'' verbatim
 &lt;verbatim-file src="bar"&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This is an enhanced &quot;&lt;pre&gt;&quot; tag which really formats as plain text, i.e. escapes the characters `&quot;&lt;&quot;', `&quot;&gt;&quot;' and `&quot;&amp;&quot;'.</p>
<p>The usage is simple: Just surround the text with the &quot;&lt;verbatim&gt;&quot; container tag and then all text inside it will be threated as really verbatim text, i.e. a <i>pre</i>formatted area with all problematic characters sequences escaped.</p> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P6
 External: --
</pre> <h2>SEE ALSO</h2>
<p>HTML &quot;&lt;pre&gt;&quot; tag</p>
