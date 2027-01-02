---
title: "XML::DOM-ecmascript(3)"
name: "xml-dom-ecmascript"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dom-ecmascript/"
description: "DOM-ecmascript – XML::Grove and ECMA Script Language Binding"
---

<p>DOM-ecmascript – XML::Grove and ECMA Script Language Binding</p> <h2>XML::Grove and DOM Level One</h2>
<p>XML::Grove is similar in concept to the ECMA Script Language Binding to DOM Level 1 Core (Appendix E of the DOM Recommendation).</p>
<p>http://www.w3.org/TR/REC-DOM-Level-1/ ecma-script-language-binding.html &lt;http://www.w3.org/TR/REC-DOM-Level-1/ecma-script-language-binding.html&gt;</p>
<p>The ECMA Script Language Binding presents DOM properties as ECMA Script object properties. The same is true for XML::Grove, XML::Grove presents DOM properties as Perl blessed hashes.</p>
<p>The biggest difference between the ECMA Script Language Binding and XML::Grove is that XML::Grove uses a Perl hash for nodes, Perl arrays for NodeLists, Perl hashes for NamedNodeLists so those object classes don't exist in XML::Grove. Because those classes don't exist, you use ordinary Perl syntax for manipulating the DOM properties (lists and named node lists) instead of methods like `&quot;nextSibling()&quot;' or `&quot;replaceChild()&quot;'. Element attributes in XML::Grove are stored in Perl hashes; attribute types are available through the document object.</p>
<p>Another difference is that XML::Grove attempts to marry the PerlSAX and DOM naming so that less (no?) name-changing occurs between using PerlSAX interfaces and filters and DOM modules. Where conflicts occur, the PerlSAX naming is used.</p>
<p>XML::Grove uses a blessed hash for nodes, so the node type is available using Perl's `&quot;ref()&quot;' instead of using a `&quot;nodeType()&quot;' method and all class names are prefixed with `&quot;XML::Grove::&quot;'.</p>
<p>The following object descriptions are the most basic and common provided by many PerlSAX parsers. PerlSAX parsers often provide additional properties or objects, refer to your PerlSAX parser documentation for details.</p> <h2>Document Object Model Level 1 Core</h2> <h3>Object XML::Grove::Document</h3>
<dl> 
<dt>Contents</dt> 
<dd>The children of this object. This property is an array.</dd> 
<dt>Entities</dt> 
<dd>The entities declared in this document. This property is a hash of XML::Grove::Entity objects keyed by entity name.</dd> 
<dt>Notations</dt> 
<dd>The notations declared in this document. This property is a hash of XML::Grove::Notation objects keyed by notation name.</dd>
</dl> <h3>Object XML::Grove::Element</h3>
<dl> 
<dt>Name</dt> 
<dd>The tag type name for this element. This property is a string.</dd> 
<dt>Attributes</dt> 
<dd>The attributes for this element. This property is a hash and it's hash values are strings (or arrays with some grove builders).</dd> 
<dt>Contents</dt> 
<dd>The children of this object. This property is an array of XML::Grove objects.</dd>
</dl> <h3>Object XML::Grove::Characters</h3>
<dl> 
<dt>Data</dt> 
<dd>The text of the character data. This property is a string.</dd>
</dl> <h3>Object XML::Grove::Comment</h3>
<dl> 
<dt>Data</dt> 
<dd>The text of the character data. This property is a string.</dd>
</dl> <h3>Object XML::Grove::CData</h3>
<p>The &quot;CData&quot; object is called a &quot;CDATASection&quot; in DOM.</p>
<dl> 
<dt>Data</dt> 
<dd>The text of the character data. This property is a string.</dd>
</dl> <h3>Object XML::Grove::Notation</h3>
<dl> 
<dt>Name</dt> 
<dd>The name of this notation. This property is a string.</dd> 
<dt>SystemId</dt> 
<dd>The system identifier of this notation. This property is a string.</dd> 
<dt>PublicId</dt> 
<dd>The public identifier of this notation. This property is a string.</dd>
</dl> <h3>Object XML::Grove::Entity</h3>
<dl> 
<dt>Name</dt> 
<dd>The name of this entity. This property is a string.</dd> 
<dt>SystemId</dt> 
<dd>The system identifier of this notation. This property is a string.</dd> 
<dt>PublicId</dt> 
<dd>The public identifier of this notation. This property is a string.</dd> 
<dt>Notation</dt> 
<dd>The notation declared for this entity. This property is either the name of the notation as a string or an &quot;XML::Grove::Notation&quot; object.</dd>
</dl> <h3>Object XML::Grove::PI</h3>
<p>The &quot;PI&quot; object is called a &quot;ProcessingInstruction&quot; in DOM.</p>
<dl> 
<dt>Target</dt> 
<dd>The target of the processing instruction. This property is a string.</dd> 
<dt>Data</dt> 
<dd>The text of the processing instruction. This property is a string.</dd>
</dl>
