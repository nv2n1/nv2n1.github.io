---
title: "XML::DOM::DocumentType(3)"
name: "xml-dom-documenttype"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dom-documenttype/"
description: "XML::DOM::DocumentType – An XML document type (DTD) in XML::DOM"
---

<p>XML::DOM::DocumentType – An XML document type (DTD) in XML::DOM</p> <h2>DESCRIPTION</h2>
<p>XML::DOM::DocumentType extends XML::DOM::Node.</p>
<p>Each Document has a doctype attribute whose value is either null or a DocumentType object. The DocumentType interface in the DOM Level 1 Core provides an interface to the list of entities that are defined for the document, and little else because the effect of namespaces and the various XML scheme efforts on DTD representation are not clearly understood as of this writing. The DOM Level 1 doesn't support editing DocumentType nodes.</p>
<p><b>Not In DOM Spec</b>: This implementation has added a lot of extra functionality to the DOM Level 1 interface. To allow editing of the DocumentType nodes, see XML::DOM::ignoreReadOnly.</p> <h3>METHODS</h3>
<dl> 
<dt>getName</dt> 
<dd>Returns the name of the DTD, i.e. the name immediately following the DOCTYPE keyword.</dd> 
<dt>getEntities</dt> 
<dd>A NamedNodeMap containing the general entities, both external and internal, declared in the DTD. Duplicates are discarded. For example in:  <pre> &lt;!DOCTYPE ex SYSTEM &quot;ex.dtd&quot; [
  &lt;!ENTITY foo &quot;foo&quot;&gt;
  &lt;!ENTITY bar &quot;bar&quot;&gt;
  &lt;!ENTITY % baz &quot;baz&quot;&gt;
 ]&gt;
 &lt;ex/&gt;
    </pre> <p>the interface provides access to foo and bar but not baz. Every node in this map also implements the Entity interface.</p> <p>The DOM Level 1 does not support editing entities, therefore entities cannot be altered in any way.</p> <p><b>Not In DOM Spec</b>: See XML::DOM::ignoreReadOnly to edit the DocumentType etc.</p> </dd> 
<dt>getNotations</dt> 
<dd>A NamedNodeMap containing the notations declared in the DTD. Duplicates are discarded. Every node in this map also implements the Notation interface. <p>The DOM Level 1 does not support editing notations, therefore notations cannot be altered in any way.</p> <p><b>Not In DOM Spec</b>: See XML::DOM::ignoreReadOnly to edit the DocumentType etc.</p> </dd>
</dl> <h3>Additional methods not in the DOM Spec</h3>
<dl> 
<dt>Creating and setting the DocumentType</dt> 
<dd>A new DocumentType can be created with:  <pre>        $doctype = $doc-&gt;createDocumentType ($name, $sysId, $pubId, $internal);
    </pre> <p>To set (or replace) the DocumentType for a particular document, use:</p>  <pre>        $doc-&gt;setDocType ($doctype);
    </pre> </dd> 
<dt>getSysId and setSysId (sysId)</dt> 
<dd>Returns or sets the system id.</dd> 
<dt>getPubId and setPubId (pudId)</dt> 
<dd>Returns or sets the public id.</dd> 
<dt>setName (name)</dt> 
<dd>Sets the name of the DTD, i.e. the name immediately following the DOCTYPE keyword. Note that this should always be the same as the element tag name of the root element.</dd> 
<dt>getAttlistDecl (elemName)</dt> 
<dd>Returns the AttlistDecl for the Element with the specified name, or undef.</dd> 
<dt>getElementDecl (elemName)</dt> 
<dd>Returns the ElementDecl for the Element with the specified name, or undef.</dd> 
<dt>getEntity (entityName)</dt> 
<dd>Returns the Entity with the specified name, or undef.</dd> 
<dt>addAttlistDecl (elemName)</dt> 
<dd>Adds a new AttDecl node with the specified elemName if one doesn't exist yet. Returns the AttlistDecl (new or existing) node.</dd> 
<dt>addElementDecl (elemName, model)</dt> 
<dd>Adds a new ElementDecl node with the specified elemName and model if one doesn't exist yet. Returns the AttlistDecl (new or existing) node. The model is ignored if one already existed.</dd> 
<dt>addEntity (notationName, value, sysId, pubId, ndata, parameter)</dt> 
<dd>Adds a new Entity node. Don't use createEntity and appendChild, because it should be added to the internal NamedNodeMap containing the entities. <p>Parameters: <br/> <i>notationName</i> the entity name. <br/> <i>value</i> the entity value. <br/> <i>sysId</i> the system id (if any.) <br/> <i>pubId</i> the public id (if any.) <br/> <i>ndata</i> the NDATA declaration (if any, for general unparsed entities.) <br/> <i>parameter</i>	 whether it is a parameter entity (%ent;) or not (&amp;ent;).</p> <p>SysId, pubId and ndata may be undefined.</p> <p>DOMExceptions:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>INVALID_CHARACTER_ERR <p>Raised if the notationName does not conform to the XML spec.</p> </dd>
</dl> 
<dl> 
<dt>addNotation (name, base, sysId, pubId)</dt> 
<dd>Adds a new Notation object. <p>Parameters: <br/> <i>name</i> the notation name. <br/> <i>base</i> the base to be used for resolving a relative URI. <br/> <i>sysId</i> the system id. <br/> <i>pubId</i> the public id.</p> <p>Base, sysId, and pubId may all be undefined. (These parameters are passed by the XML::Parser Notation handler.)</p> <p>DOMExceptions:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>INVALID_CHARACTER_ERR <p>Raised if the notationName does not conform to the XML spec.</p> </dd>
</dl> 
<dl> 
<dt>addAttDef (elemName, attrName, type, default, fixed)</dt> 
<dd>Adds a new attribute definition. It will add the AttDef node to the AttlistDecl if it exists. If an AttDef with the specified attrName already exists for the given elemName, this function only generates a warning. <p>See XML::DOM::AttDef::new for the other parameters.</p> </dd> 
<dt>getDefaultAttrValue (elem, attr)</dt> 
<dd>Returns the default attribute value as a string or undef, if none is available. <p>Parameters: <br/> <i>elem</i> The element tagName. <br/> <i>attr</i> The attribute name.</p> </dd> 
<dt>expandEntity (entity [, parameter])</dt> 
<dd>Expands the specified entity or parameter entity (if parameter=1) and returns its value as a string, or undef if the entity does not exist. (The entity name should not contain the '%', '&amp;' or ';' delimiters.)</dd>
</dl>
