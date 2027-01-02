---
title: "XML::Grove(3)"
name: "xml-grove"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-grove/"
description: "XML::Grove – Perl-style XML objects"
---

<p>XML::Grove – Perl-style XML objects</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::Grove;
 # Basic parsing and grove building
 use XML::Grove::Builder;
 use XML::Parser::PerlSAX;
 $grove_builder = XML::Grove::Builder-&gt;new;
 $parser = XML::Parser::PerlSAX-&gt;new ( Handler =&gt; $grove_builder );
 $document = $parser-&gt;parse ( Source =&gt; { SystemId =&gt; 'filename' } );
 # Creating new objects
 $document = XML::Grove::Document-&gt;new ( Contents =&gt; [ ] );
 $element = XML::Grove::Element-&gt;new ( Name =&gt; 'tag',
                                       Attributes =&gt; { },
                                       Contents =&gt; [ ] );
 # Accessing XML objects
 $tag_name = $element-&gt;{Name};
 $contents = $element-&gt;{Contents};
 $parent = $element-&gt;{Parent};
 $characters-&gt;{Data} = 'XML is fun!';</code></pre><h2>DESCRIPTION</h2>
<p>XML::Grove is a tree-based object model for accessing the information set of parsed or stored XML, HTML, or SGML instances. XML::Grove objects are Perl hashes and arrays where you access the properties of the objects using normal Perl syntax:</p>

<pre>  $text = $characters-&gt;{Data};
</pre> <h3>How To Create a Grove</h3>
<p>There are several ways for groves to come into being, they can be read from a file or string using a parser and a grove builder, they can be created by your Perl code using the `&quot;new()&quot;' methods of XML::Grove::Objects, or databases or other sources can act as groves.</p>
<p>The most common way to build groves is using a parser and a grove builder. The parser is the package that reads the characters of an XML file, recognizes the XML syntax, and produces ``events'' reporting when elements (tags), text (characters), processing instructions, and other sequences occur. A grove builder receives (``consumes'' or ``handles'') these events and builds XML::Grove objects. The last thing the parser does is return the XML::Grove::Document object that the grove builder created, with all of it's elements and character data.</p>
<p>The most common parser and grove builder are XML::Parser::PerlSAX (in libxml-perl) and XML::Grove::Builder. To build a grove, create the grove builder first:</p>

<pre>  $grove_builder = XML::Grove::Builder-&gt;new;
</pre>
<p>Then create the parser, passing it the grove builder as it's handler:</p>

<pre>  $parser = XML::Parser::PerlSAX-&gt;new ( Handler =&gt; $grove_builder );
</pre>
<p>This associates the grove builder with the parser so that every time you parse a document with this parser it will return an XML::Grove::Document object. To parse a file, use the `&quot;Source&quot;' parameter to the `&quot;parse()&quot;' method containing a `&quot;SystemId&quot;' parameter (URL or path) of the file you want to parse:</p>

<pre>  $document = $parser-&gt;parse ( Source =&gt; { SystemId =&gt; 'kjv.xml' } );
</pre>
<p>To parse a string held in a Perl variable, use the `&quot;Source&quot;' parameter containing a `&quot;String&quot;' parameter:</p>

<pre>  $document = $parser-&gt;parse ( Source =&gt; { String =&gt; $xml_text } );
</pre>
<p>The following are all parsers that work with XML::Grove::Builder:</p>

<pre>  XML::Parser::PerlSAX (in libxml-perl, uses XML::Parser)
  XML::ESISParser      (in libxml-perl, uses James Clark's `nsgmls')
  XML::SAX2Perl        (in libxml-perl, translates SAX 1.0 to PerlSAX)
</pre>
<p>Most parsers supply more properties than the standard information set below and XML::Grove will make available all the properties given by the parser, refer to the parser documentation to find out what additional properties it may provide.</p>
<p>Although there are not any available yet (August 1999), PerlSAX filters can be used to process the output of a parser before it is passed to XML::Grove::Builder. XML::Grove::PerlSAX can be used to provide input to PerlSAX filters or other PerlSAX handlers.</p> <h3>Using Groves</h3>
<p>The properties provided by parsers are available directly using Perl's normal syntax for accessing hashes and arrays. For example, to get the name of an element:</p>

<pre>  $element_name = $element-&gt;{Name};
</pre>
<p>By convention, all properties provided by parsers are in mixed case. `&quot;Parent&quot;' properties are available using the `&quot;Data::Grove::Parent&quot;' module.</p>
<p>The following is the minimal set of objects and their properties that you are likely to get from all parsers:</p> <h3>XML::Grove::Document</h3>
<p>The Document object is parent of the root element of the parsed XML document.</p>
<dl> 
<dt>Contents</dt> 
<dd>An array containing the root element.</dd>
</dl>
<p>A document's `Contents' may also contain processing instructions, comments, and whitespace.</p>
<p>Some parsers provide information about the document type, the XML declaration, or notations and entities. Check the parser documentation for property names.</p> <h3>XML::Grove::Element</h3>
<p>The Element object represents elements from the XML source.</p>
<dl> 
<dt>Parent</dt> 
<dd>The parent object of this element.</dd> 
<dt>Name</dt> 
<dd>A string, the element type name of this element</dd> 
<dt>Attributes</dt> 
<dd>A hash of strings or arrays</dd> 
<dt>Contents</dt> 
<dd>An array of elements, characters, processing instructions, etc.</dd>
</dl>
<p>In a purely minimal grove, the attributes of an element will be plain text (Perl scalars). Some parsers provide access to notations and entities in attributes, in which case the attribute may contain an array.</p> <h3>XML::Grove::Characters</h3>
<p>The Characters object represents text from the XML source.</p>
<dl> 
<dt>Parent</dt> 
<dd>The parent object of this characters object</dd> 
<dt>Data</dt> 
<dd>A string, the characters</dd>
</dl> <h3>XML::Grove::PI</h3>
<p>The PI object represents processing instructions from the XML source.</p>
<dl> 
<dt>Parent</dt> 
<dd>The parent object of this PI object.</dd> 
<dt>Target</dt> 
<dd>A string, the processing instruction target.</dd> 
<dt>Data</dt> 
<dd>A string, the processing instruction data, or undef if none was supplied.</dd>
</dl>
<p>In addition to the minimal set of objects above, XML::Grove knows about and parsers may provide the following objects. Refer to the parser documentation for descriptions of the properties of these objects.</p>

<pre>  XML::Grove::
  ::Entity::External  External entity reference
  ::Entity::SubDoc    External SubDoc reference (SGML)
  ::Entity::SGML      External SGML reference (SGML)
  ::Entity            Entity reference
  ::Notation          Notation declaration
  ::Comment           &lt;!-- A Comment --&gt;
  ::SubDoc            A parsed subdocument (SGML)
  ::CData             A CDATA marked section
  ::ElementDecl       An element declaration from the DTD
  ::AttListDecl       An element's attribute declaration, from the DTD
</pre> <h2>METHODS</h2>
<p>XML::Grove by itself only provides one method, <b>new()</b>, for creating new XML::Grove objects. There are Data::Grove and XML::Grove extension modules that give additional methods for working with XML::Grove objects and new extensions can be created as needed.</p>
<dl> 
<dt>$obj = XML::Grove::OBJECT-&gt;new( [PROPERTIES] )</dt> 
<dd>`&quot;new&quot;' creates a new XML::Grove object with the type <i>OBJECT</i>, and with the initial <i>PROPERTIES</i>. <i>PROPERTIES</i> may be given as either a list of key-value pairs, a hash, or an XML::Grove object to copy. <i>OBJECT</i> may be any of the objects listed above.</dd>
</dl>
<p>This is a list of available extensions and the methods they provide (as of Feb 1999). Refer to their module documentation for more information on how to use them.</p>

<pre>  XML::Grove::AsString
    as_string       return portions of groves as a string
    attr_as_string  return an element's attribute as a string
  XML::Grove::AsCanonXML
    as_canon_xml    return XML text in canonical XML format
  XML::Grove::PerlSAX
    parse           emulate a PerlSAX parser using the grove objects
  Data::Grove::Parent
    root            return the root element of a grove
    rootpath        return an array of all objects between the root
                    element and this object, inclusive
    Data::Grove::Parent also adds `C&lt;Parent&gt;' and `C&lt;Raw&gt;' properties
    to grove objects.
  Data::Grove::Visitor
    accept          call back a subroutine using an object type name
    accept_name     call back using an element or tag name
    children_accept for each child in Contents, call back a sub
    children_accept_name  same, but using tag names
    attr_accept     call back for the objects in attributes
  XML::Grove::IDs
    get_ids         return a list of all ID attributes in grove
  XML::Grove::Path
    at_path         $el-&gt;at_path('/html/body/ul/li[4]')
  XML::Grove::Sub
    filter          run a sub against all the objects in the grove
</pre> <h2>WRITING EXTENSIONS</h2>
<p>The class `&quot;XML::Grove&quot;' is the superclass of all classes in the XML::Grove module. `&quot;XML::Grove&quot;' is a subclass of `&quot;Data::Grove&quot;'.</p>
<p>If you create an extension and you want to add a method to <i>all</i> XML::Grove objects, then create that method in the XML::Grove package. Many extensions only need to add methods to XML::Grove::Document and/or XML::Grove::Element.</p>
<p>When you create an extension you should definitely provide a way to invoke your module using objects from your package too. For example, XML::Grove::AsString's `&quot;as_string()&quot;' method can also be called using an XML::Grove::AsString object:</p>

<pre>  $writer= new XML::Grove::AsString;
  $string = $writer-&gt;as_string ( $xml_object );
</pre> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>XML::Grove</b>(3)</p>
<p>Extensible Markup Language (XML) &lt;http://www.w3c.org/XML&gt;</p>
