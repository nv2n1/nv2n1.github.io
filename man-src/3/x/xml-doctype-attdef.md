---
title: "XML::Doctype::AttDef(3)"
name: "xml-doctype-attdef"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-doctype-attdef/"
description: "XML::Doctype::AttDef – A class representing a definition in an <!ATTLIST> tag"
---

<p>XML::Doctype::AttDef – A class representing a definition in an &lt;!ATTLIST&gt; tag</p> <h2>SYNOPSIS</h2>
<pre><code>   $attr = $elt-&gt;attribute( $name ) ;
   $attr-&gt;name ;</code></pre><h2>DESCRIPTION</h2>
<p>This module is used to represent &lt;!ELEMENT&gt; tags in an XML::Doctype object. It contains &lt;!ATTLIST&gt; tags as well.</p> <h2>STATUS</h2>
<p>This module is alpha code. It's developed enough to support XML::ValidWriter, but need a lot of work. Some big things that are lacking are:</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>   $dtd = XML::Doctype::AttDef-&gt;new( $name, $type, $default ) ;
    </pre> </dd> 
<dt>default</dt> 
<dd> <pre>   ( $spec, $value ) = $attr-&gt;default ;
   $attr-&gt;default( '#REQUIRED' ) ;
   $attr-&gt;default( '#IMPLIED' ) ;
   $attr-&gt;default( '', 'foo' ) ;
   $attr-&gt;default( '#FIXED', 'foo' ) ;
    </pre> <p>Sets/gets the default value. This is a</p> </dd> 
<dt>quant</dt> 
<dd> <pre>   $attdef-&gt;quant( $q ) ;
   $q = $attdef-&gt;quant ;
    </pre> <p>Sets/gets the attribute quantifier: '#REQUIRED', '#FIXED', '#IMPLIED', or ''.</p> </dd> 
<dt>name</dt> 
<dd> <pre>   $attdef-&gt;name( $name ) ;
   $name = $attdef-&gt;name ;
    </pre> <p>Sets/gets this attribute name. Don't change the name while an attribute is in an element's attlist, since it will then be filed under the wrong name.</p> </dd> 
<dt>default_on_write</dt> 
<dd> <pre>   $attdef-&gt;default_on_write( $value ) ;
   $value = $attdef-&gt;default_on_write ;
   $attdef-&gt;default_on_write( $attdef-&gt;default ) ;
    </pre> <p>Sets/gets the value which is automatically output for this attribute if none is supplied to $writer-&gt;startTag. This is typically used to set a document-wide default for #REQUIRED attributes (and perhaps plain attributes) so that the attribute is treated like a #FIXED tag and emitted with a fixed value.</p> <p>The default_on_write does not need to be the same as the default unless the quantifier is #FIXED.</p> </dd>
</dl> <h2>SUBCLASSING</h2>
<p>This object uses the fields pragma, so you should use base and fields for any subclasses.</p> <h2>AUTHOR</h2>
<p>Barrie Slaymaker &lt;barries@slaysys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>This module is Copyright 2000, 2005 Barrie Slaymaker. All rights reserved.</p>
<p>This module is licensed under your choice of the Artistic, BSD or General Public License.</p>
