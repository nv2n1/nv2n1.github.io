---
title: "XML::Compile::Util(3)"
name: "xml-compile-util"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-util/"
description: "XML::Compile::Util – Utility routines for XML::Compile components"
---

<p>XML::Compile::Util – Utility routines for XML::Compile components</p> <h2>INHERITANCE</h2>
<pre> XML::Compile::Util
   is an Exporter
</pre> <h2>SYNOPSIS</h2>
<pre><code> use XML::Compile::Util;
 my $node_type = pack_type $ns, $localname;
 my ($ns, $localname) = unpack_type $node_type;</code></pre><h2>DESCRIPTION</h2>
<p>The functions provided by this package are used by various XML::Compile components, which on their own may be unrelated.</p> <h2>FUNCTIONS</h2> <h3>Constants</h3>
<p>The following URIs are exported as constants, to avoid typing in the same long URIs each time again: XMLNS, SCHEMA1999, SCHEMA2000, SCHEMA2001, and SCHEMA2001i.</p> <h3>Packing</h3>
<dl> 
<dt><b>pack_id</b>($ns, $id)</dt> 
<dd>Translates the two arguments into one compact string representation of the node id. <p>example:</p>  <pre> print pack_id 'http://my-ns', 'my-id';
 # shows:  http://my-ns#my-id
    </pre> </dd> 
<dt><b>pack_type</b>( [$ns], $localname )</dt> 
<dd>Translates the arguments into one compact string representation of the node type. When the $ns is not present, &quot;undef&quot;, or an empty string, then no namespace is presumed, and no curly braces part made. <p>example:</p>  <pre> print pack_type 'http://my-ns', 'my-type';
 # shows:  {http://my-ns}my-type 
 print pack_type 'my-type';
 print pack_type undef, 'my-type';
 print pack_type '', 'my-type';
 # all three show:   my-type
    </pre> </dd> 
<dt><b>unpack_id</b>($string)</dt> 
<dd>Returns a LIST of two elements: the name-space and the id, as included in the $string. That $string must be compatible with the result of <b>pack_id()</b>.</dd> 
<dt><b>unpack_type</b>($string)</dt> 
<dd>Returns a LIST of two elements: the name-space and the localname, as included in the $string. That $string must be compatible with the result of <b>pack_type()</b>. When no name-space is present, an empty string is used.</dd>
</dl> <h3>Other</h3>
<dl> 
<dt><b>add_duration</b>( $duration, [$time] )</dt> 
<dd>[1.44] Add the $duration to the $time (defaults to 'now') This is an expensive operation: in many cases the <b>duration2secs()</b> produces useful results as well. <p>example:</p>  <pre>   my $now      = time;
   my $deadline = add_duration 'P1M', $now;  # deadline in 1 month
    </pre> </dd> 
<dt><b>duration2secs</b>($duration)</dt> 
<dd>[1.44] Translate any format into seconds. This is an example of a valid duration: &quot;-PT1M30.5S&quot; Average month and year lengths are used. If you need more precise calculations, then use <b>add_duration()</b>.</dd> 
<dt><b>even_elements</b>(LIST)</dt> 
<dd>Returns the even-numbered elements from the LIST.</dd> 
<dt><b>odd_elements</b>(LIST)</dt> 
<dd>Returns the odd-numbered elements from the LIST.</dd> 
<dt><b>type_of_node</b>($node)</dt> 
<dd>Translate an XML::LibXML::Node into a packed type.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile distribution version 1.64, built on October 21, 2024. Website: <i>http://perl.overmeer.net/xml-compile/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2006-2024 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
