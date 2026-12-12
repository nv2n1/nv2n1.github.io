---
title: "stdisxdigitstdlocale(3)"
name: "stdisxdigitstdlocale"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdisxdigitstdlocale/"
description: "std::isxdigit(std::locale) - std::isxdigit(std::locale)"
---

std::isxdigit(std::locale) - std::isxdigit(std::locale)

<h2>Synopsis</h2>

<pre><code>Defined in header&lt;locale&gt;
    template &lt;class charT&gt;
    bool isxdigit(charT ch, const locale &amp;loc);</code></pre> 
Checks if the given character is classified as a hexadecimal digit by the given locale's std::ctype facet. 

<h2>Parameters</h2>

ch - character 
loc - locale

<h2>Return value</h2>

Returns true if the character is classified as a hexadecimal digit, false otherwise. 

<h2>Possible implementation</h2>

&nbsp;&nbsp;template&lt; class charT &gt; 
&nbsp;&nbsp;bool isxdigit( charT ch, const std::locale&amp; loc ) { 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return std::use_facet&lt;std::ctype&lt;charT&gt;&gt;(loc).is(std::ctype_base::xdigit, ch); 
&nbsp;&nbsp;}

<h2>Example</h2>

&nbsp;This section is incomplete 
&nbsp;Reason: no example 

<h2>See also</h2>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;checks if a character is a hexadecimal character 
isxdigit <i>(function)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;checks if a character is a hexadecimal character 
iswxdigit <i>(function)</i> 
