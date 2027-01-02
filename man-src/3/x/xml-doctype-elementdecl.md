---
title: "XML::Doctype::ElementDecl(3)"
name: "xml-doctype-elementdecl"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-doctype-elementdecl/"
description: "XML::Doctype::ElementDecl – A class representing an <!ELEMENT> tag"
---

<p>XML::Doctype::ElementDecl – A class representing an &lt;!ELEMENT&gt; tag</p> <h2>SYNOPSIS</h2>
<pre><code>   $elt = $dtd-&gt;element( 'foo' ) ;
   $elt-&gt;name() ;
   $elt-&gt;attr( 'foo' ) ;</code></pre><h2>DESCRIPTION</h2>
<p>This module is used to represent &lt;!ELEMENT&gt; tags in an XML::Doctype object. It contains &lt;!ATTLIST&gt; tags as well.</p> <h2>STATUS</h2>
<p>This module is alpha code. It's developed enough to support XML::ValidWriter, but need a lot of work. Some big things that are lacking are:</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>   # Undefined element constructors:
   $dtd = XML::Doctype::ElementDecl-&gt;new( $name ) ;
   $dtd = XML::Doctype::ElementDecl-&gt;new( $name, undef, \@attdefs ) ;
   # Defined element constructors
   $dtd = XML::Doctype::ElementDecl-&gt;new( $name, \@kids, \@attdef ) ;
   $dtd = XML::Doctype::ElementDecl-&gt;new( $name, [], \@attdefs ) ;
    </pre> </dd> 
<dt>add_attdef</dt> 
<dd> <pre>   $elt_decl-&gt;add_attdef( $att_def ) ;
    </pre> </dd> 
<dt>attdef</dt> 
<dd> <pre>   $attr = $elt-&gt;attdef( $name ) ;
    </pre> <p>Returns the XML::Doctype::AttDef named by $name or undef if there is no such attribute.</p> </dd> 
<dt>attdefs</dt> 
<dd> <pre>   $attdefs = $elt-&gt;attdefs( $name ) ;
    </pre> <p>Returns the list of XML::Doctype::AttDef instances associated with this element.</p> </dd> 
<dt>attribute_names</dt> 
<dd>Returns a list of the attdefs' names.</dd> 
<dt>child_names</dt> 
<dd> <pre>   @names = $elt-&gt;child_names ;
    </pre> <p>Returns a list of names of elements in this element decl's content model.</p> </dd> 
<dt>is_declared</dt> 
<dd> <pre>   if ( $elt_decl-&gt;is_declared ) ...
   $elt_decl-&gt;is_declared( 1 ) ;
    </pre> <p>Returns TRUE if there is any data defined in the element other than name and attributes or if is_declared has been set by calling is_declared( 1 ) or passing DECLARED =&gt; 1 to <b>new()</b>.</p> </dd> 
<dt>is_empty</dt> 
 
<dt>is_any</dt> 
 
<dt>is_mixed</dt> 
 
<dt>name</dt> 
<dd> <pre>   $n = $elt_decl-&gt;name ;
    </pre> <p>Gets the name of the element.</p> </dd> 
<dt>validate_content</dt> 
<dd> <pre>   $v = $elt_decl-&gt;validate_content( \@seq ) ;
    </pre> <p>Takes an ARRAY ref of tag names (or '#PCDATA') and checks to see if it would be valid content for elements of this type.</p> <p>Right now, this must be called only when an element's end tag is emitted. It can be broadened to be incremental if need be.</p> </dd>
</dl> <h2>SUBCLASSING</h2>
<p>This object uses the fields pragma, so you should use base and fields for any subclasses.</p> <h2>AUTHOR</h2>
<p>Barrie Slaymaker &lt;barries@slaysys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>This module is Copyright 2000, 2005 Barrie Slaymaker. All rights reserved.</p>
<p>This module is licensed under your choice of the Artistic, BSD or General Public License.</p>
