---
title: "XML::DOM::Entity(3)"
name: "xml-dom-entity"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dom-entity/"
description: "XML::DOM::Entity – An XML ENTITY in XML::DOM"
---

<p>XML::DOM::Entity – An XML ENTITY in XML::DOM</p> <h2>DESCRIPTION</h2>
<p>XML::DOM::Entity extends XML::DOM::Node.</p>
<p>This node represents an Entity declaration, e.g.</p>

<pre> &lt;!ENTITY % draft 'INCLUDE'&gt;
 &lt;!ENTITY hatch-pic SYSTEM &quot;../grafix/OpenHatch.gif&quot; NDATA gif&gt;
</pre>
<p>The first one is called a parameter entity and is referenced like this: %draft; The 2nd is a (regular) entity and is referenced like this: &amp;hatch-pic;</p> <h3>METHODS</h3>
<dl> 
<dt>getNotationName</dt> 
<dd>Returns the name of the notation for the entity. <p><i>Not Implemented</i> The DOM Spec says: For unparsed entities, the name of the notation for the entity. For parsed entities, this is null. (This implementation does not support unparsed entities.)</p> </dd> 
<dt>getSysId</dt> 
<dd>Returns the system id, or undef.</dd> 
<dt>getPubId</dt> 
<dd>Returns the public id, or undef.</dd>
</dl> <h3>Additional methods not in the DOM Spec</h3>
<dl> 
<dt>isParameterEntity</dt> 
<dd>Whether it is a parameter entity (%ent;) or not (&amp;ent;)</dd> 
<dt>getValue</dt> 
<dd>Returns the entity value.</dd> 
<dt>getNdata</dt> 
<dd>Returns the NDATA declaration (for general unparsed entities), or undef.</dd>
</dl>
