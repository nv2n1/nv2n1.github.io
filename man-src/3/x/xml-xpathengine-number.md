---
title: "XML::XPathEngine::Number(3)"
name: "xml-xpathengine-number"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-xpathengine-number/"
description: "XML::XPathEngine::Number – Simple numeric values."
---

<p>XML::XPathEngine::Number – Simple numeric values.</p> <h2>DESCRIPTION</h2>
<p>This class holds simple numeric values. It doesn't support -0, +/- Infinity, or NaN, as the XPath spec says it should, but I'm not hurting anyone I don't think.</p> <h2>API</h2> <h3>new($num)</h3>
<p>Creates a new XML::XPathEngine::Number object, with the value in $num. Does some rudimentary numeric checking on $num to ensure it actually is a number.</p> <h3><b>value()</b></h3>
<p>Also as overloaded stringification. Returns the numeric value held.</p>
