---
title: "XML::ESISParser(3)"
name: "xml-esisparser"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-esisparser/"
description: "XML::ESISParser – Perl SAX parser using nsgmls"
---

<p>XML::ESISParser – Perl SAX parser using nsgmls</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::ESISParser;
 $parser = XML::ESISParser-&gt;new( [OPTIONS] );
 $result = $parser-&gt;parse( [OPTIONS] );
 $result = $parser-&gt;parse($string);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;XML::ESISParser&quot; is a Perl SAX parser using the `nsgmls' command of James Clark's SGML Parser (SP), a validating XML and SGML parser. This man page summarizes the specific options, handlers, and properties supported by &quot;XML::ESISParser&quot;; please refer to the Perl SAX standard in `&quot;SAX.pod&quot;' for general usage information.</p>
<p>&quot;XML::ESISParser&quot; defaults to parsing XML and has an option for parsing SGML.</p>
<p>`&quot;nsgmls&quot;' source, and binaries for some platforms, is available from &lt;http://www.jclark.com/&gt;. `&quot;nsgmls&quot;' is included in both the SP and Jade packages.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Creates a new parser object. Default options for parsing, described below, are passed as key-value pairs or as a single hash. Options may be changed directly in the parser object unless stated otherwise. Options passed to `&quot;parse()&quot;' override the default options in the parser object for the duration of the parse.</dd>
</dl> <h2>OPTIONS</h2>
<p>The following options are supported by &quot;XML::ESISParser&quot;:</p>

<pre> Handler          default handler to receive events
 DocumentHandler  handler to receive document events
 DTDHandler       handler to receive DTD events
 ErrorHandler     handler to receive error events
 Source           hash containing the input source for parsing
 IsSGML           the document to be parsed is in SGML
</pre>
<p>If no handlers are provided then all events will be silently ignored.</p>
<p>If a single string argument is passed to the `&quot;parse()&quot;' method, it is treated as if a `&quot;Source&quot;' option was given with a `&quot;String&quot;' parameter.</p>
<p>The `&quot;Source&quot;' hash may contain the following parameters:</p>

<pre> ByteStream       The raw byte stream (file handle) containing the
                  document.
 String           A string containing the document.
 SystemId         The system identifier (URI) of the document.
</pre>
<p>If more than one of `&quot;ByteStream&quot;', `&quot;String&quot;', or `&quot;SystemId&quot;', then preference is given first to `&quot;ByteStream&quot;', then `&quot;String&quot;', then `&quot;SystemId&quot;'.</p> <h2>HANDLERS</h2>
<p>The following handlers and properties are supported by &quot;XML::ESISParser&quot;:</p> <h3>DocumentHandler methods</h3>
<dl> 
<dt>start_document</dt> 
<dd>Receive notification of the beginning of a document. <p>No properties defined.</p> </dd> 
<dt>end_document</dt> 
<dd>Receive notification of the end of a document. <p>No properties defined.</p> </dd> 
<dt>start_element</dt> 
<dd>Receive notification of the beginning of an element.  <pre> Name             The element type name.
 Attributes       A hash containing the attributes attached to the
                  element, if any.
 IncludedSubelement This element is an included subelement.
 Empty            This element is declared empty.
    </pre> <p>The `&quot;Attributes&quot;' hash contains only string values. The `&quot;Empty&quot;' flag is not set for an element that merely has no content, it is set only if the DTD declares it empty.</p> <p>BETA: Attribute values currently do not expand SData entities into entity objects, they are still in the system data notation used by nsgmls (inside `|'). A future version of XML::ESISParser will also convert other types of attributes into their respective objects, currently just their notation or entity names are given.</p> </dd> 
<dt>end_element</dt> 
<dd>Receive notification of the end of an element.  <pre> Name             The element type name.
    </pre> </dd> 
<dt>characters</dt> 
<dd>Receive notification of character data.  <pre> Data             The characters from the document.
    </pre> </dd> 
<dt>record_end</dt> 
<dd>Receive notification of a record end sequence. XML applications should convert this to a new-line.</dd> 
<dt>processing_instruction</dt> 
<dd>Receive notification of a processing instruction.  <pre> Target           The processing instruction target in XML.
 Data             The processing instruction data, if any.
    </pre> </dd> 
<dt>internal_entity_ref</dt> 
<dd>Receive notification of a system data (SData) internal entity reference.  <pre> Name             The name of the internal entity reference.
    </pre> </dd> 
<dt>external_entity_ref</dt> 
<dd>Receive notification of a external entity reference.  <pre> Name             The name of the external entity reference.
    </pre> </dd> 
<dt>start_subdoc</dt> 
<dd>Receive notification of the start of a sub document.  <pre> Name             The name of the external entity reference.
    </pre> </dd> 
<dt>end_subdoc</dt> 
<dd>Receive notification of the end of a sub document.  <pre> Name             The name of the external entity reference.
    </pre> </dd> 
<dt>conforming</dt> 
<dd>Receive notification that the document just parsed conforms to it's document type declaration (DTD). <p>No properties defined.</p> </dd>
</dl> <h3>DTDHandler methods</h3>
<dl> 
<dt>external_entity_decl</dt> 
<dd>Receive notification of an external entity declaration.  <pre> Name             The entity's entity name.
 Type             The entity's type (CDATA, NDATA, etc.)
 SystemId         The entity's system identifier.
 PublicId         The entity's public identifier, if any.
 GeneratedId      Generated system identifiers, if any.
    </pre> </dd> 
<dt>internal_entity_decl</dt> 
<dd>Receive notification of an internal entity declaration.  <pre> Name             The entity's entity name.
 Type             The entity's type (CDATA, NDATA, etc.)
 Value            The entity's character value.
    </pre> </dd> 
<dt>notation_decl</dt> 
<dd>Receive notification of a notation declaration.  <pre> Name             The notation's name.
 SystemId         The notation's system identifier.
 PublicId         The notation's public identifier, if any.
 GeneratedId      Generated system identifiers, if any.
    </pre> </dd> 
<dt>subdoc_entity_decl</dt> 
<dd>Receive notification of a subdocument entity declaration.  <pre> Name             The entity's entity name.
 SystemId         The entity's system identifier.
 PublicId         The entity's public identifier, if any.
 GeneratedId      Generated system identifiers, if any.
    </pre> </dd> 
<dt>external_sgml_entity_decl</dt> 
<dd>Receive notification of an external SGML-entity declaration.  <pre> Name             The entity's entity name.
 SystemId         The entity's system identifier.
 PublicId         The entity's public identifier, if any.
 GeneratedId      Generated system identifiers, if any.
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>PerlSAX.pod</b>(3)</p>

<pre> Extensible Markup Language (XML) &lt;http://www.w3c.org/XML/&gt;
 SAX 1.0: The Simple API for XML &lt;http://www.megginson.com/SAX/&gt;
 SGML Parser (SP) &lt;http://www.jclark.com/sp/&gt;
</pre>
