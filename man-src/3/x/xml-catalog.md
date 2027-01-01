---
title: "XML::Catalog(3)"
name: "xml-catalog"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-catalog/"
description: "XML::Catalog – Resolve public identifiers and remap system identifiers"
---

<p>XML::Catalog – Resolve public identifiers and remap system identifiers</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::Catalog;
  my $catalog=XML::Catalog-&gt;new('/xml/catalog.cat');
  $catalog-&gt;add('http://www.w3.org/xcatalog/mastercat.xml');
  my $sysid=$catalog-&gt;resolve_public('-//John Cowan//LOC Diacritics');
  my $newsysid=$catalog-&gt;remap_system('http://www.w3.org');
  $parser-&gt;setHandlers(ExternEnt=&gt;$catalog-&gt;get_handler($parser));</code></pre><h3>Oasis Example</h3><pre><code>  $ perl -e 'use XML::Catalog; \
  $pubid = q|-//OASIS//DTD DocBook XML V4.5//EN|; \
  my $catalog=XML::Catalog-&gt;new("/etc/xml/catalog"); \
  print $catalog-&gt;resolve_public($pubid), "\n";'
  file:///usr/share/sgml/docbook/xml-dtd-4.5-1.0-51.el6/docbookx.dtd</code></pre><h2>DESCRIPTION</h2>
<p>This module implements draft 0.4 of John Cowan's XML Catalog (formerly known as XCatalog) proposal (&lt;http://www.ccil.org/~cowan/XML/XCatalog.html&gt;). Catalogs may be written in either SOCAT or XML syntax (see the proposal for syntax details); XML::Catalog will assume SOCAT syntax if the catalog is not in well-formed XML syntax.</p>
<p>This module, as of 1.0.0, also supports Oasis XML catalogs.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new(URL [,URL]*)</dt> 
<dd>Read the catalog identified by URL and return a catalog object implementing it. If more than one URL is given, chain the additional catalogs as extensions to the catalog (they will be searched before catalogs specified by EXTEND entries). <p>All URLs must be absolute. A URL with no protocol is treated as a filename.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>add(URL [,URL]*)</dt> 
<dd>Chain the catalogs identified by the URL(s) to the current catalog.</dd> 
<dt>resolve_public(PUBID)</dt> 
<dd>Translate the public identifier PUBID to a system identifier. Returns undef if the identifier could not be translated.</dd> 
<dt>remap_system(SYSID)</dt> 
<dd>Remap the system identifier SYSID as specified by the catalog. Returns SYSID unchanged if no remapping was found.</dd> 
<dt>get_handler(PARSER)</dt> 
<dd>Returns a coderef to a resolver suitable for use as the ExternEnt handler for an XML::Parser object. The resolver will first attempt to resolve a public identifier if supplied, and then attempt to remap the resulting system identifier (or the original system identifier if no public identifier was supplied). It will then call the original ExternEnt handler associated with the parser object. PARSER is the parser object; it is needed as an argument in order to obtain the original handler.</dd> 
<dt>add_delegate($pubid, $href)</dt> 
<dd>TBD</dd> 
<dt>add_extend($href)</dt> 
<dd>TBD</dd> 
<dt>add_extend_object($cat, $group )</dt> 
<dd>TBD</dd> 
<dt>add_map($pubid, $href)</dt> 
<dd>TBD</dd> 
<dt>add_remap($sysid, $href)</dt> 
<dd>TBD</dd> 
<dt>build($url)</dt> 
<dd>create new catalog object</dd> 
<dt>fix_base($url)</dt> 
<dd>TBD</dd> 
<dt>parse</dt> 
<dd>TBD</dd> 
<dt>parse_SOCAT($ct)</dt> 
<dd>TBD</dd> 
<dt>parse_XML($ct)</dt> 
<dd>TBD</dd> 
<dt>set_base($href)</dt> 
<dd>TBD</dd>
</dl> <h2>BUGS / TODO</h2>
<p>Searching of chained catalogs is not purely depth-first (EXTEND items in a chained catalog will be searched before EXTEND items in the original catalog.</p>
<p>Error checking leaves much to be desired.</p> <h2>AUTHOR</h2>
<p>Current Author:</p>

<pre>        Jeff Fearn E&lt;lt&gt;jfearn@cpan.orgE&lt;gt&gt;.
</pre>
<p>Former Authors:</p>

<pre>        Eric Bohlman E&lt;lt&gt;ebohlman@netcom.comE&lt;gt&gt;.
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999-2000 Eric Bohlman. All rights reserved. Copyright (c) 2013 Jeff Fearn. All rights reserved.</p>
<p>This program is free software; you can use/modify/redistribute it under the same terms as Perl itself.</p>
