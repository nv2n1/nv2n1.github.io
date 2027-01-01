---
title: "XML::XPath::Function(3)"
name: "xml-xpath-function"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-xpath-function/"
description: "XML::XPath::Functions – implementations of XPath functions"
---

<p>XML::XPath::Functions – implementations of XPath functions</p> <h2>DESCRIPTION</h2>
<p>XPath 1.0 and some later functions are supported.</p>
<p>Note that functions that take regular expressions use Perl-syntax REs, not the language described in the XPath spec.</p> <h2>FUNCTIONS</h2> <h3>NODESET FUNCTIONS</h3>
<ul> <li>last()</li> <li>position()</li> <li>count()</li> <li>id()</li> <li>&quot;local-name()&quot;</li> <li>name()</li> <li>&quot;namespace-uri()&quot;</li>
</ul> <h3>STRING FUNCTIONS</h3>
<p><i>Functions On String Values</i></p>
<ul> <li>string()</li> <li>concat()</li> <li>substring()</li> <li>&quot;string-length()&quot;</li> <li>&quot;normalize-space()&quot;</li> <li>translate()</li>
</ul>
<p><i>Functions Based on Substring Matching</i></p>
<ul> <li>contains()</li> <li>&quot;starts-with()&quot;</li> <li>&quot;substring-before()&quot;</li> <li>&quot;substring-after()&quot;</li>
</ul>
<p><i>String Functions that Use Pattern Matching</i></p>
<dl> 
<dt>•</dt> 
<dd>matches()</dd>
</dl> <h3>BOOLEAN FUNCTIONS</h3>
<ul> <li>boolean()</li> <li>not()</li> <li>true()</li> <li>false()</li> <li>lang()</li>
</ul> <h3>NUMBER FUNCTIONS</h3>
<ul> <li>number()</li> <li>sum()</li> <li>floor()</li> <li>ceiling()</li> <li>round()</li>
</ul>
