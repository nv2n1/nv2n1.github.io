---
title: "XML::Doctype(3)"
name: "xml-doctype"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-doctype/"
description: "XML::Doctype – A DTD object class"
---

<p>XML::Doctype – A DTD object class</p> <h2>SYNOPSIS</h2>
<pre><code>   # To parse an external DTD at compile time, useful when
   # using XML::ValidWriter
   use XML::Doctype NAME =&gt; 'FooML', SYSTEM_ID =&gt; 'FooML.dtd' ;
   use XML::Doctype NAME =&gt; 'FooML', DTD_TEXT  =&gt; $dtd ;
   # Parsing at run-time
   $doctype = XML::Doctype-&gt;new( 'FooML', SYSTEM_ID =&gt; 'FooML.dtd' ) ;
   # or
   $doctype = XML::Doctype-&gt;new() ;
   $doctype-&gt;parse( 'FooML', 'FooML.dtd' ) ;
   # Saving the parsed object
   open( PM, "&gt;FooML/DTD/v1_000.pm" ) or die $! ;
   print PM $doctype-&gt;as_pm( 'FooML::DTD::v1_000' ) ;
   # Using a saved parsed DTD
   use FooML::DTD::v1_000 ;
   $doctype = FooML::DTD::v1_000-&gt;new() ;</code></pre><h2>DESCRIPTION</h2>
<p>This module parses DTDs and allows them to be saved as .pm files and reloaded. The ability to save and reload is intended to aid in packaging parsed DTDs with XML tools so that XML::Parser need not be installed.</p> <h2>STATUS</h2>
<p>This module is alpha code. It's developed enough to support XML::ValidWriter, but need a lot of work. Some big things that are lacking are:</p>
<ul> <li>methods or objects to build / traverse the DTD</li> <li>XML::Doctype::ELEMENT</li> <li>XML::Doctype::ATTLIST</li> <li>XML::Doctype::ENITITY</li>
</ul> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>   $doctype = XML::Doctype-&gt;new() ;
   $doctype = XML::Doctype-&gt;new( 'FooML', DTD_TEXT =&gt; $doctype_text ) ;
   $doctype = XML::Doctype-&gt;new( 'FooML', SYSTEM_ID =&gt; 'FooML.dtd' ) ;
    </pre> </dd> 
<dt>name</dt> 
<dd> <pre>   $name = $doctype-&gt;name() ;
   Sets/gets the name.
    </pre> </dd> 
<dt>parse_dtd</dt> 
<dd> <pre>   $doctype-&gt;parse_dtd( $name, $doctype_text ) ;
   $doctype-&gt;parse_dtd( $name, $doctype_text, 'internal' ) ;
    </pre> <p>Parses the text of a DTD from a scalar. $name is used to indicate the name of the DOCTYPE, and thus the root node.</p> <p>The DTD is considered to be external unless the third parameter is TRUE.</p> </dd> 
<dt>parse_dtd_file</dt> 
<dd> <pre>   $doctype-&gt;parse_dtd_file( $name, $system_id [, $public_id] ) ;
   $doctype-&gt;parse_dtd_file( $name, $system_id [, $public_id], 'internal' ) ;
    </pre> <p>Parses a DTD from a file. Eventually will support full URL syntax.</p> <p>$public_id is ignored for now, and $system_id is used to locate the DTD.</p> <p>This routine requires XML::Parser. XML::Parser is not loaded at any other time and is not needed to use the resulting DTD object.</p> <p>The DTD is considered to be external unless the fourth parameter is TRUE.</p>  <pre>   $doctype-&gt;parse_dtd_file( $name, $system_id, $p_id, 'internal' ) ;
   $doctype-&gt;parse_dtd_file( $name, $system_id, undef, 'internal' ) ;
    </pre> </dd> 
<dt>system_id</dt> 
<dd> <pre>   $system_id = $doctype-&gt;system_id() ;
   Sets/gets the system ID.
    </pre> </dd> 
<dt>public_id</dt> 
<dd> <pre>   $public_id = $doctype-&gt;public_id() ;
   Sets/gets the public_id.
    </pre> </dd> 
<dt>element_decl</dt> 
<dd> <pre>   $elt_decl = $doctype-&gt;element_decl( $name ) ;
    </pre> <p>Returns the XML::Doctype:Element object associated with $name. These can be defined by &lt;!ELEMENT&gt; tags or undefined, which can happen if they were just referred-to by &lt;!ELEMENT&gt; or &lt;!ATTLIST&gt; tags.</p> </dd> 
<dt>element_names</dt> 
<dd>Returns an unsorted list of element names. This list includes names that are declared and undeclared (but referred to in element declarations or attribute definitions).</dd> 
<dt>as_pm</dt> 
<dd> <pre>   open( PM, &quot;FooML/DTD/v1_001.pm&quot; )            or die $! ;
   print PM $doctype-&gt;as_pm( 'FooML::DTD::v1_001' ) or die $! ;
   close PM                                     or die $! ;
    </pre> <p>Then, later:</p>  <pre>   use FooML::DTD::v1_001 ;   # Do *not* use () as a parameter list!
    </pre> <p>Returns string containing the DTD as an independent module, allowing the DTD to be parsed in the development environment and shipped as Perl code, so that the target environment need not have XML::Parser installed.</p> <p>This is useful for XML creation-only tools and as an efficiency tuning measure if you will be rereading the same set of DTDs over and over again.</p> </dd> 
<dt>import</dt> 
 
<dt>use</dt> 
<dd> <pre>   use XML::Doctype NAME =&gt; 'FooML', SYSTEM_ID =&gt; 'dtds/FooML.dtd' ;
    </pre> <p><b>import()</b> constructs a default DTD object for the calling package so that XML::ValidWriter's functional interface can use it.</p> <p>If XML::Doctype is subclassed, the subclasses' constructor is called with all parameters.</p> </dd>
</dl> <h2>SUBCLASSING</h2>
<p>This object uses the fields pragma, so you should use base and fields for any subclasses.</p> <h2>AUTHOR</h2>
<p>Barrie Slaymaker &lt;barries@slaysys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>This module is Copyright 2000, 2005 Barrie Slaymaker. All rights reserved.</p>
<p>This module is licensed under your choice of the Artistic, BSD or General Public License.</p>
