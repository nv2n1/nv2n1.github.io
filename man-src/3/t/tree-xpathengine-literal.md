---
title: "Tree::XPathEngine::Literal(3)"
name: "tree-xpathengine-literal"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-xpathengine-literal/"
description: "Tree::XPathEngine::Literal – Simple string values."
---

<p>Tree::XPathEngine::Literal – Simple string values.</p> <h2>DESCRIPTION</h2>
<p>In XPath terms a Literal is what we know as a string.</p> <h2>API</h2> <h3>new($string)</h3>
<p>Create a new Literal object with the value in $string. Note that &amp;quot; and &amp;apos; will be converted to &quot; and ' respectively. That is not part of the XPath specification, but I consider it useful. Note though that you have to go to extraordinary lengths in an XML template file (be it XSLT or whatever) to make use of this:</p>

<pre>        &lt;xsl:value-of select=&quot;&amp;quot;I'm feeling &amp;amp;quot;sad&amp;amp;quot;&amp;quot;&quot;/&gt;
</pre>
<p>Which produces a Literal of:</p>

<pre>        I'm feeling &quot;sad&quot;
</pre> <h3><b>value()</b></h3>
<p>Also overloaded as stringification, simply returns the literal string value.</p> <h3>xpath_cmp($literal)</h3>
<p>Returns the equivalent of perl's cmp operator against the given $literal.</p> <h3>Other Methods</h3>
<p>Those are needed so the objects can be properly processed in various contexts</p>
<dl> 
<dt>as_string</dt> 
 
<dt>as_xml</dt> 
 
<dt>value</dt> 
 
<dt>evaluate</dt> 
 
<dt>xpath_to_boolean</dt> 
 
<dt>xpath_to_literal</dt> 
 
<dt>xpath_to_number</dt> 
 
<dt>xpath_string_value</dt> 

</dl>
