---
title: "XML::Parser::PerlSAX(3)"
name: "xml-parser-perlsax"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-parser-perlsax/"
description: "XML::Parser::PerlSAX – Perl SAX parser using XML::Parser"
---

<p>XML::Parser::PerlSAX – Perl SAX parser using XML::Parser</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::Parser::PerlSAX;
 $parser = XML::Parser::PerlSAX-&gt;new( [OPTIONS] );
 $result = $parser-&gt;parse( [OPTIONS] );
 $result = $parser-&gt;parse($string);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;XML::Parser::PerlSAX&quot; is a PerlSAX parser using the XML::Parser module. This man page summarizes the specific options, handlers, and properties supported by &quot;XML::Parser::PerlSAX&quot;; please refer to the PerlSAX standard in `&quot;PerlSAX.pod&quot;' for general usage information.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Creates a new parser object. Default options for parsing, described below, are passed as key-value pairs or as a single hash. Options may be changed directly in the parser object unless stated otherwise. Options passed to `&quot;parse()&quot;' override the default options in the parser object for the duration of the parse.</dd> 
<dt>parse</dt> 
<dd>Parses a document. Options, described below, are passed as key-value pairs or as a single hash. Options passed to `&quot;parse()&quot;' override default options in the parser object.</dd> 
<dt>location</dt> 
<dd>Returns the location as a hash:  <pre>  ColumnNumber    The column number of the parse.
  LineNumber      The line number of the parse.
  BytePosition    The current byte position of the parse.
  PublicId        A string containing the public identifier, or undef
                  if none is available.
  SystemId        A string containing the system identifier, or undef
                  if none is available.
  Base            The current value of the base for resolving relative
                  URIs.
    </pre> <p>ALPHA WARNING: The `&quot;SystemId&quot;' and `&quot;PublicId&quot;' properties returned are the system and public identifiers of the document passed to `&quot;parse()&quot;', not the identifiers of the currently parsing external entity. The column, line, and byte positions <i>are</i> of the current entity being parsed.</p> </dd>
</dl> <h2>OPTIONS</h2>
<p>The following options are supported by &quot;XML::Parser::PerlSAX&quot;:</p>

<pre> Handler          default handler to receive events
 DocumentHandler  handler to receive document events
 DTDHandler       handler to receive DTD events
 ErrorHandler     handler to receive error events
 EntityResolver   handler to resolve entities
 Locale           locale to provide localisation for errors
 Source           hash containing the input source for parsing
 UseAttributeOrder set to true to provide AttributeOrder and Defaulted
                   properties in `start_element()'
</pre>
<p>If no handlers are provided then all events will be silently ignored, except for `&quot;fatal_error()&quot;' which will cause a `&quot;die()&quot;' to be called after calling `&quot;end_document()&quot;'.</p>
<p>If a single string argument is passed to the `&quot;parse()&quot;' method, it is treated as if a `&quot;Source&quot;' option was given with a `&quot;String&quot;' parameter.</p>
<p>The `&quot;Source&quot;' hash may contain the following parameters:</p>

<pre> ByteStream       The raw byte stream (file handle) containing the
                  document.
 String           A string containing the document.
 SystemId         The system identifier (URI) of the document.
 PublicId         The public identifier.
 Encoding         A string describing the character encoding.
</pre>
<p>If more than one of `&quot;ByteStream&quot;', `&quot;String&quot;', or `&quot;SystemId&quot;', then preference is given first to `&quot;ByteStream&quot;', then `&quot;String&quot;', then `&quot;SystemId&quot;'.</p> <h2>HANDLERS</h2>
<p>The following handlers and properties are supported by &quot;XML::Parser::PerlSAX&quot;:</p> <h3>DocumentHandler methods</h3>
<dl> 
<dt>start_document</dt> 
<dd>Receive notification of the beginning of a document. <p>No properties defined.</p> </dd> 
<dt>end_document</dt> 
<dd>Receive notification of the end of a document. <p>No properties defined.</p> </dd> 
<dt>start_element</dt> 
<dd>Receive notification of the beginning of an element.  <pre> Name             The element type name.
 Attributes       A hash containing the attributes attached to the
                  element, if any.
    </pre> <p>The `&quot;Attributes&quot;' hash contains only string values.</p> <p>If the `&quot;UseAttributeOrder&quot;' parser option is true, the following properties are also passed to `&quot;start_element&quot;':</p>  <pre> AttributeOrder   An array of attribute names in the order they were
                  specified, followed by the defaulted attribute
                  names.
 Defaulted        The index number of the first defaulted attribute in
                  `AttributeOrder.  If this index is equal to the
                  length of `AttributeOrder', there were no defaulted
                  values.
    </pre> <p>Note to &quot;XML::Parser&quot; users: `&quot;Defaulted&quot;' will be half the value of &quot;XML::Parser::Expat&quot;'s `&quot;specified_attr()&quot;' function because only attribute names are provided, not their values.</p> </dd> 
<dt>end_element</dt> 
<dd>Receive notification of the end of an element.  <pre> Name             The element type name.
    </pre> </dd> 
<dt>characters</dt> 
<dd>Receive notification of character data.  <pre> Data             The characters from the XML document.
    </pre> </dd> 
<dt>processing_instruction</dt> 
<dd>Receive notification of a processing instruction.  <pre> Target           The processing instruction target. 
 Data             The processing instruction data, if any.
    </pre> </dd> 
<dt>comment</dt> 
<dd>Receive notification of a comment.  <pre> Data             The comment data, if any.
    </pre> </dd> 
<dt>start_cdata</dt> 
<dd>Receive notification of the start of a CDATA section. <p>No properties defined.</p> </dd> 
<dt>end_cdata</dt> 
<dd>Receive notification of the end of a CDATA section. <p>No properties defined.</p> </dd> 
<dt>entity_reference</dt> 
<dd>Receive notification of an internal entity reference. If this handler is defined, internal entities will not be expanded and not passed to the `&quot;characters()&quot;' handler. If this handler is not defined, internal entities will be expanded if possible and passed to the `&quot;characters()&quot;' handler.  <pre> Name             The entity reference name
 Value            The entity reference value
    </pre> </dd>
</dl> <h3>DTDHandler methods</h3>
<dl> 
<dt>notation_decl</dt> 
<dd>Receive notification of a notation declaration event.  <pre> Name             The notation name.
 PublicId         The notation's public identifier, if any.
 SystemId         The notation's system identifier, if any.
 Base             The base for resolving a relative URI, if any.
    </pre> </dd> 
<dt>unparsed_entity_decl</dt> 
<dd>Receive notification of an unparsed entity declaration event.  <pre> Name             The unparsed entity's name.
 SystemId         The entity's system identifier.
 PublicId         The entity's public identifier, if any.
 Base             The base for resolving a relative URI, if any.
    </pre> </dd> 
<dt>entity_decl</dt> 
<dd>Receive notification of an entity declaration event.  <pre> Name             The entity name.
 Value            The entity value, if any.
 PublicId         The notation's public identifier, if any.
 SystemId         The notation's system identifier, if any.
 Notation         The notation declared for this entity, if any.
    </pre> <p>For internal entities, the `&quot;Value&quot;' parameter will contain the value and the `&quot;PublicId&quot;', `&quot;SystemId&quot;', and `&quot;Notation&quot;' will be undefined. For external entities, the `&quot;Value&quot;' parameter will be undefined, the `&quot;SystemId&quot;' parameter will have the system id, the `&quot;PublicId&quot;' parameter will have the public id if it was provided (it will be undefined otherwise), the `&quot;Notation&quot;' parameter will contain the notation name for unparsed entities. If this is a parameter entity declaration, then a '%' will be prefixed to the entity name.</p> <p>Note that `&quot;entity_decl()&quot;' and `&quot;unparsed_entity_decl()&quot;' overlap. If both methods are implemented by a handler, then this handler will not be called for unparsed entities.</p> </dd> 
<dt>element_decl</dt> 
<dd>Receive notification of an element declaration event.  <pre> Name             The element type name.
 Model            The content model as a string.
    </pre> </dd> 
<dt>attlist_decl</dt> 
<dd>Receive notification of an attribute list declaration event. <p>This handler is called for each attribute in an ATTLIST declaration found in the internal subset. So an ATTLIST declaration that has multiple attributes will generate multiple calls to this handler.</p>  <pre> ElementName      The element type name.
 AttributeName    The attribute name.
 Type             The attribute type.
 Fixed            True if this is a fixed attribute.
    </pre> <p>The default for `&quot;Type&quot;' is the default value, which will either be &quot;#REQUIRED&quot;, &quot;#IMPLIED&quot; or a quoted string (i.e. the returned string will begin and end with a quote character).</p> </dd> 
<dt>doctype_decl</dt> 
<dd>Receive notification of a DOCTYPE declaration event.  <pre> Name             The document type name.
 SystemId         The document's system identifier.
 PublicId         The document's public identifier, if any.
 Internal         The internal subset as a string, if any.
    </pre> <p>Internal will contain all whitespace, comments, processing instructions, and declarations seen in the internal subset. The declarations will be there whether or not they have been processed by another handler (except for unparsed entities processed by the Unparsed handler). However, comments and processing instructions will not appear if they've been processed by their respective handlers.</p> </dd> 
<dt>xml_decl</dt> 
<dd>Receive notification of an XML declaration event.  <pre> Version          The version.
 Encoding         The encoding string, if any.
 Standalone       True, false, or undefined if not declared.
    </pre> </dd>
</dl> <h3>EntityResolver</h3>
<dl> 
<dt>resolve_entity</dt> 
<dd>Allow the handler to resolve external entities.  <pre> Name             The notation name.
 SystemId         The notation's system identifier.
 PublicId         The notation's public identifier, if any.
 Base             The base for resolving a relative URI, if any.
    </pre> <p>`&quot;resolve_entity()&quot;' should return undef to request that the parser open a regular URI connection to the system identifier or a hash describing the new input source. This hash has the same properties as the `&quot;Source&quot;' parameter to `&quot;parse()&quot;':</p>  <pre>  PublicId    The public identifier of the external entity being
              referenced, or undef if none was supplied. 
  SystemId    The system identifier of the external entity being
              referenced.
  String      String containing XML text
  ByteStream  An open file handle.
  CharacterStream
              An open file handle.
  Encoding    The character encoding, if known.
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>PerlSAX.pod</b>(3)</p>

<pre> Extensible Markup Language (XML) &lt;http://www.w3c.org/XML/&gt;
 SAX 1.0: The Simple API for XML &lt;http://www.megginson.com/SAX/&gt;
</pre>
