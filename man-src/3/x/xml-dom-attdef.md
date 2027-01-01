---
title: "XML::DOM::AttDef(3)"
name: "xml-dom-attdef"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dom-attdef/"
description: "XML::DOM::AttDef – A single XML attribute definition in an ATTLIST in XML::DOM"
---

<p>XML::DOM::AttDef – A single XML attribute definition in an ATTLIST in XML::DOM</p> <h2>DESCRIPTION</h2>
<p>XML::DOM::AttDef extends XML::DOM::Node, but is not part of the DOM Level 1 specification.</p>
<p>Each object of this class represents one attribute definition in an AttlistDecl.</p> <h3>METHODS</h3>
<dl> 
<dt>getName</dt> 
<dd>Returns the attribute name.</dd> 
<dt>getDefault</dt> 
<dd>Returns the default value, or undef.</dd> 
<dt>isFixed</dt> 
<dd>Whether the attribute value is fixed (see #FIXED keyword.)</dd> 
<dt>isRequired</dt> 
<dd>Whether the attribute value is required (see #REQUIRED keyword.)</dd> 
<dt>isImplied</dt> 
<dd>Whether the attribute value is implied (see #IMPLIED keyword.)</dd>
</dl>
