---
title: "wml::std::case(3)"
name: "wml-std-case"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-std-case/"
description: "wml::std::case – Convert Tags to Upper or Lower Case"
---

<p>wml::std::case – Convert Tags to Upper or Lower Case</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::std::case [global={upper,lower}]
 &lt;case:upper&gt;
 ...
 &lt;/case:upper&gt;
 &lt;case:lower&gt;
 ...
 &lt;/case:lower&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;&lt;case:upper&gt;&quot; and &quot;&lt;case:lower&gt;&quot; container tags convert all HTML tags in their body either to upper or lower case. Alternatively there is a useful variant: Adding the &quot;global&quot; attribute while loading this include file leads to a global case conversion, i.e. &quot;#use wml::std::case global=upper&quot; just converts all HTML tags of the finally generated page to upper case.</p>
<p>Internally this include file uses the &quot;&lt;tagconv&gt;&quot; container tag provided by HTMLfix (pass 7).</p> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P5, P6
 External: --
</pre> <h2>SEE ALSO</h2>
<p><b>wml_p7_htmlfix</b>(3).</p>
