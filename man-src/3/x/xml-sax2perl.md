---
title: "XML::SAX2Perl(3)"
name: "xml-sax2perl"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-sax2perl/"
description: "XML::SAX2Perl – translate Java/CORBA style SAX methods to Perl methods"
---

<p>XML::SAX2Perl -- translate Java/CORBA style SAX methods to Perl methods</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::SAX2Perl;
 $sax2perl = XML::SAX2Perl(Handler =&gt; $my_handler);
 $sax-&gt;setDocumentHandler($sax2perl);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;XML::SAX2Perl&quot; is a SAX filter that translates Java/CORBA style SAX methods to Perl style method calls. This man page summarizes the specific options, handlers, and properties supported by &quot;XML::SAX2Perl&quot;; please refer to the Perl SAX standard &quot;XML::SAX&quot; for general usage information.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Creates a new parser object. Default options for parsing, described below, are passed as key-value pairs or as a single hash. Options may be changed directly in the parser object unless stated otherwise. Options passed to `&quot;parse()&quot;' override the default options in the parser object for the duration of the parse.</dd> 
<dt>parse</dt> 
<dd>Parses a document. Options, described below, are passed as key-value pairs or as a single hash. Options passed to `&quot;parse()&quot;' override default options in the parser object.</dd> 
<dt>location</dt> 
<dd>Returns the location as a hash:  <pre>  ColumnNumber    The column number of the parse.
  LineNumber      The line number of the parse.
  PublicId        A string containing the public identifier, or undef
                  if none is available.
  SystemId        A string containing the system identifier, or undef
                  if none is available.
    </pre> </dd> 
<dt>SAX DocumentHandler Methods</dt> 
<dd>The following methods are DocumentHandler methods that the SAX 1.0 parser will call and &quot;XML::SAX2Perl&quot; will translate to Perl SAX methods calls. See SAX 1.0 for details.  <pre> setDocumentLocator(locator)
 startDocument()
 endDocument()
 startElement(name, atts)
 endElement(name)
 characters(ch, start, length)
 ignorableWhitespace(ch, start, length)
 processingInstruction(target, data)
    </pre> </dd>
</dl> <h2>OPTIONS</h2>
<p>The following options are supported by &quot;XML::SAX2Perl&quot;:</p>

<pre> Handler          default handler to receive events
 DocumentHandler  handler to receive document events
 DTDHandler       handler to receive DTD events
 ErrorHandler     handler to receive error events
 EntityResolver   handler to resolve entities
 Locale           locale to provide localisation for errors
 Source           hash containing the input source for parsing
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
<p>The following handlers and properties are supported by &quot;XML::SAX2Perl&quot;:</p> <h3>DocumentHandler methods</h3>
<dl> 
<dt>start_document</dt> 
<dd>Receive notification of the beginning of a document.  <pre> Locator          An object that can return the location of any SAX
                  document event.
    </pre> </dd> 
<dt>end_document</dt> 
<dd>Receive notification of the end of a document. <p>No properties defined.</p> </dd> 
<dt>start_element</dt> 
<dd>Receive notification of the beginning of an element.  <pre> Name             The element type name.
 Attributes       Attributes attached to the element, if any.
    </pre> <p>ALPHA WARNING: The `&quot;Attributes&quot;' value is not translated from the SAX 1.0 value, so it will contain an AttributeList object.</p> </dd> 
<dt>end_element</dt> 
<dd>Receive notification of the end of an element.  <pre> Name             The element type name.
    </pre> </dd> 
<dt>characters</dt> 
<dd>Receive notification of character data.  <pre> Data             The characters from the XML document.
    </pre> </dd> 
<dt>ignorable_whitespace</dt> 
<dd>Receive notification of ignorable whitespace in element content.  <pre> Data             The characters from the XML document.
    </pre> </dd> 
<dt>processing_instruction</dt> 
<dd>Receive notification of a processing instruction.  <pre> Target           The processing instruction target. 
 Data             The processing instruction data, if any.
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Ken MacLeod &lt;ken@bitsko.slc.ut.us&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>XML::Perl2SAX</b>(3).</p>

<pre> Extensible Markup Language (XML) &lt;http://www.w3c.org/XML/&gt;
 Simple API for XML (SAX) &lt;http://www.megginson.com/SAX/&gt;
</pre>
