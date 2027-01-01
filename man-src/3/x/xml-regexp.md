---
title: "XML::RegExp(3)"
name: "xml-regexp"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-regexp/"
description: "XML::RegExp – Regular expressions for XML tokens"
---

<p>XML::RegExp – Regular expressions for XML tokens</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::RegExp;
 if ($my_name =~ /^$XML::RegExp::Name$/)
 {
   # $my_name is a valid XML 'Name'
 }</code></pre><h2>DESCRIPTION</h2>
<p>This package contains regular expressions for the following XML tokens: BaseChar, Ideographic, Letter, Digit, Extender, CombiningChar, NameChar, EntityRef, CharRef, Reference, Name, NmToken, and AttValue.</p>
<p>The definitions of these tokens were taken from the XML spec (Extensible Markup Language 1.0) at &lt;http://www.w3.org/TR/REC-xml&gt;.</p>
<p>Also contains the regular expressions for the following tokens from the XML Namespaces spec at &lt;http://www.w3.org/TR/REC-xml-names&gt;: NCNameChar, NCName, QName, Prefix and LocalPart.</p> <h2>AUTHOR</h2>
<p>Original Author is Enno Derksen &lt;<i>enno@att.com</i>&gt;</p>
<p>Please send bugs, comments and suggestions to T.J. Mather &lt;<i>tjmather@tjmather.com</i>&gt;</p>
