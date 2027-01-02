---
title: "Tree::XPathEngine::Number(3)"
name: "tree-xpathengine-number"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-xpathengine-number/"
description: "Tree::XPathEngine::Number – Simple numeric values."
---

<p>Tree::XPathEngine::Number – Simple numeric values.</p> <h2>DESCRIPTION</h2>
<p>This class holds simple numeric values. It doesn't support -0, +/- Infinity, or NaN, as the XPath spec says it should, but I'm not hurting anyone I don't think.</p> <h2>API</h2> <h3>new($num)</h3>
<p>Creates a new Tree::XPathEngine::Number object, with the value in $num. Does some rudimentary numeric checking on $num to ensure it actually is a number.</p> <h3><b>value()</b></h3>
<p>Also as overloaded stringification. Returns the numeric value held.</p> <h3>Other Methods</h3>
<p>Those are needed so the objects can be properly processed in various contexts</p>
<dl> 
<dt>as_string</dt> 
 
<dt>as_xml</dt> 
 
<dt>value</dt> 
 
<dt>xpath_cmp</dt> 
 
<dt>evaluate</dt> 
 
<dt>xpath_to_boolean</dt> 
 
<dt>xpath_to_literal</dt> 
 
<dt>xpath_to_number</dt> 
 
<dt>xpath_string_value</dt> 

</dl>
