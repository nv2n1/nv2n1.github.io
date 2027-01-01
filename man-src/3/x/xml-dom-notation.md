---
title: "XML::DOM::Notation(3)"
name: "xml-dom-notation"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dom-notation/"
description: "XML::DOM::Notation – An XML NOTATION in XML::DOM"
---

<p>XML::DOM::Notation – An XML NOTATION in XML::DOM</p> <h2>DESCRIPTION</h2>
<p>XML::DOM::Notation extends XML::DOM::Node.</p>
<p>This node represents a Notation, e.g.</p>

<pre> &lt;!NOTATION gs SYSTEM &quot;GhostScript&quot;&gt;
 &lt;!NOTATION name PUBLIC &quot;pubId&quot;&gt;
 &lt;!NOTATION name PUBLIC &quot;pubId&quot; &quot;sysId&quot;&gt;
 &lt;!NOTATION name SYSTEM &quot;sysId&quot;&gt;
</pre> <h3>METHODS</h3>
<dl> 
<dt>getName and setName (name)</dt> 
<dd>Returns (or sets) the Notation name, which is the first token after the NOTATION keyword.</dd> 
<dt>getSysId and setSysId (sysId)</dt> 
<dd>Returns (or sets) the system ID, which is the token after the optional SYSTEM keyword.</dd> 
<dt>getPubId and setPubId (pubId)</dt> 
<dd>Returns (or sets) the public ID, which is the token after the optional PUBLIC keyword.</dd> 
<dt>getBase</dt> 
<dd>This is passed by XML::Parser in the Notation handler. I don't know what it is yet.</dd> 
<dt>getNodeName</dt> 
<dd>Returns the same as getName.</dd>
</dl>
