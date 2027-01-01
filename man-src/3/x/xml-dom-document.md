---
title: "XML::DOM::Document(3)"
name: "xml-dom-document"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dom-document/"
description: "XML::DOM::Document – An XML document node in XML::DOM"
---

<p>XML::DOM::Document – An XML document node in XML::DOM</p> <h2>DESCRIPTION</h2>
<p>XML::DOM::Document extends XML::DOM::Node.</p>
<p>It is the main root of the XML document structure as returned by XML::DOM::Parser::parse and XML::DOM::Parser::parsefile.</p>
<p>Since elements, text nodes, comments, processing instructions, etc. cannot exist outside the context of a Document, the Document interface also contains the factory methods needed to create these objects. The Node objects created have a getOwnerDocument method which associates them with the Document within whose context they were created.</p> <h3>METHODS</h3>
<dl> 
<dt>getDocumentElement</dt> 
<dd>This is a convenience method that allows direct access to the child node that is the root Element of the document.</dd> 
<dt>getDoctype</dt> 
<dd>The Document Type Declaration (see DocumentType) associated with this document. For HTML documents as well as XML documents without a document type declaration this returns undef. The DOM Level 1 does not support editing the Document Type Declaration. <p><b>Not In DOM Spec</b>: This implementation allows editing the doctype. See <i>XML::DOM::ignoreReadOnly</i> for details.</p> </dd> 
<dt>getImplementation</dt> 
<dd>The DOMImplementation object that handles this document. A DOM application may use objects from multiple implementations.</dd> 
<dt>createElement (tagName)</dt> 
<dd>Creates an element of the type specified. Note that the instance returned implements the Element interface, so attributes can be specified directly on the returned object. <p>DOMExceptions:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>INVALID_CHARACTER_ERR <p>Raised if the tagName does not conform to the XML spec.</p> </dd>
</dl> 
<dl> 
<dt>createTextNode (data)</dt> 
<dd>Creates a Text node given the specified string.</dd> 
<dt>createComment (data)</dt> 
<dd>Creates a Comment node given the specified string.</dd> 
<dt>createCDATASection (data)</dt> 
<dd>Creates a CDATASection node given the specified string.</dd> 
<dt>createAttribute (name [, value [, specified ]])</dt> 
<dd>Creates an Attr of the given name. Note that the Attr instance can then be set on an Element using the setAttribute method. <p><b>Not In DOM Spec</b>: The DOM Spec does not allow passing the value or the specified property in this method. In this implementation they are optional.</p> <p>Parameters: <br/> <i>value</i> The attribute's value. See Attr::setValue for details. <br/> If the value is not supplied, the specified property is set to 0. <br/> <i>specified</i> Whether the attribute value was specified or whether the default <br/> value was used. If not supplied, it's assumed to be 1.</p> <p>DOMExceptions:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>INVALID_CHARACTER_ERR <p>Raised if the name does not conform to the XML spec.</p> </dd>
</dl> 
<dl> 
<dt>createProcessingInstruction (target, data)</dt> 
<dd>Creates a ProcessingInstruction node given the specified name and data strings. <p>Parameters: <br/> <i>target</i> The target part of the processing instruction. <br/> <i>data</i> The data for the node.</p> <p>DOMExceptions:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>INVALID_CHARACTER_ERR <p>Raised if the target does not conform to the XML spec.</p> </dd>
</dl> 
<dl> 
<dt>createDocumentFragment</dt> 
<dd>Creates an empty DocumentFragment object.</dd> 
<dt>createEntityReference (name)</dt> 
<dd>Creates an EntityReference object.</dd>
</dl> <h3>Additional methods not in the DOM Spec</h3>
<dl> 
<dt>getXMLDecl and setXMLDecl (xmlDecl)</dt> 
<dd>Returns the XMLDecl for this Document or undef if none was specified. Note that XMLDecl is not part of the list of child nodes.</dd> 
<dt>setDoctype (doctype)</dt> 
<dd>Sets or replaces the DocumentType. <b>NOTE</b>: Don't use appendChild or insertBefore to set the DocumentType. Even though doctype will be part of the list of child nodes, it is handled specially.</dd> 
<dt>getDefaultAttrValue (elem, attr)</dt> 
<dd>Returns the default attribute value as a string or undef, if none is available. <p>Parameters: <br/> <i>elem</i> The element tagName. <br/> <i>attr</i> The attribute name.</p> </dd> 
<dt>getEntity (name)</dt> 
<dd>Returns the Entity with the specified name.</dd> 
<dt>createXMLDecl (version, encoding, standalone)</dt> 
<dd>Creates an XMLDecl object. All parameters may be undefined.</dd> 
<dt>createDocumentType (name, sysId, pubId)</dt> 
<dd>Creates a DocumentType object. SysId and pubId may be undefined.</dd> 
<dt>createNotation (name, base, sysId, pubId)</dt> 
<dd>Creates a new Notation object. Consider using XML::DOM::DocumentType::addNotation!</dd> 
<dt>createEntity (parameter, notationName, value, sysId, pubId, ndata)</dt> 
<dd>Creates an Entity object. Consider using XML::DOM::DocumentType::addEntity!</dd> 
<dt>createElementDecl (name, model)</dt> 
<dd>Creates an ElementDecl object. <p>DOMExceptions:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>INVALID_CHARACTER_ERR <p>Raised if the element name (tagName) does not conform to the XML spec.</p> </dd>
</dl> 
<dl> 
<dt>createAttlistDecl (name)</dt> 
<dd>Creates an AttlistDecl object. <p>DOMExceptions:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>INVALID_CHARACTER_ERR <p>Raised if the element name (tagName) does not conform to the XML spec.</p> </dd>
</dl> 
<dl> 
<dt>expandEntity (entity [, parameter])</dt> 
<dd>Expands the specified entity or parameter entity (if parameter=1) and returns its value as a string, or undef if the entity does not exist. (The entity name should not contain the '%', '&amp;' or ';' delimiters.)</dd> 
<dt>check ( [$checker] )</dt> 
<dd>Uses the specified XML::Checker to validate the document. If no XML::Checker is supplied, a new XML::Checker is created. See XML::Checker for details.</dd> 
<dt>check_sax ( [$checker] )</dt> 
<dd>Similar to <b>check()</b> except it uses the SAX interface to XML::Checker instead of the expat interface. This method may disappear or replace <b>check()</b> at some time.</dd> 
<dt>createChecker ()</dt> 
<dd>Creates an XML::Checker based on the document's DTD. The $checker can be reused to check any elements within the document. Create a new XML::Checker whenever the DOCTYPE section of the document is altered!</dd>
</dl>
