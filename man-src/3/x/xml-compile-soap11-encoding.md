---
title: "XML::Compile::SOAP11::Encoding(3)"
name: "xml-compile-soap11-encoding"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-soap11-encoding/"
description: "XML::Compile::SOAP11::Encoding – SOAP encoding"
---

<p>XML::Compile::SOAP11::Encoding – SOAP encoding</p> <h2>SYNOPSIS</h2>
<pre><code> ### This module may work for you... but may also
 ### not work.  Progress has been made, but the
 ### implementation is not complete and not well tested.
 # Add this to load the logic
 use XML::Compile::SOAP11::Encoding simplify =&gt; 1;
 # The internals are used by the ::SOAP11 module, and
 # probably should not be called by yourself.</code></pre><h2>DESCRIPTION</h2>
<p>This module loads extra functionality into the XML::Compile::SOAP11 namespace: all kinds of methods which are used to SOAP-encode data.</p> <h2>METHODS</h2> <h3>Transcoding</h3>
<p>SOAP defines encodings, especially for SOAP-RPC.</p>
<p><i>Encoding</i></p>
<dl> 
<dt>$obj-&gt;<b>array</b>( &lt;$name|undef&gt;, $item_type, $elements, %options )</dt> 
<dd>Arrays can be a mess: a mixture of anything and nothing. Therefore, you have to help the generation more than you may wish for. This method produces an one dimensional array, <b>multidim()</b> is used for multi-dimensional arrays. <p>The $name is the packed type of the array itself. When undef, the &quot;{soap-enc-ns}Array&quot; will be used (the action soap encoding namespace will be used).</p> <p>The $item_type specifies the type of each element within the array. This type is used to create the &quot;arrayType&quot; attribute, however doesn't tell enough about the items themselves: they may be extensions to that type.</p> <p>Each of the $elements (passed as ARRAY) must be an XML::LibXML::Node, either self-constructed, or produced by one of the builder methods in this class, like <b>enc()</b> or <b>typed()</b>.</p> <p>Returned is the XML::LibXML::Element which represents the array.</p>  <pre> -Option      --Default
  array_type    &lt;generated&gt;
  id            &lt;undef&gt;
  nested_array  ''
  offset        0
  slice         &lt;all remaining&gt;
    </pre> </dd>
</dl> <dl> 
<dt>array_type =&gt; STRING</dt> 
<dd>The arrayType attribute content. When explicitly set to undef, the attribute is not created.</dd> 
<dt>id =&gt; STRING</dt> 
<dd>Assign an id to the array. If not defined, than no id attribute is added.</dd> 
<dt>nested_array =&gt; STRING</dt> 
<dd>The ARRAY type should reflect nested array structures if they are homogeneous. This is a really silly part of the specs, because there is no need for it on any other comparible place in the specs... but ala. <p>For instance: &quot;nested_array =&gt; '[,]'&quot;, means that this array contains two-dimensional arrays.</p> </dd> 
<dt>offset =&gt; INTEGER</dt> 
<dd>When a partial array is to be transmitted, the number of the base element.</dd> 
<dt>slice =&gt; INTEGER</dt> 
<dd>When a partial array is to be transmitted, this is the length of the slice to be sent (the number of elements starting with the &quot;offset&quot; element)</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>element</b>($type, $name, $value)</dt> 
<dd>Create an element. The $name is for node, where a namespace component is translated into a prefix. When you wish for a &quot;type&quot; attribute, use <b>typed()</b>. <p>When the $type does not contain a namespace indication, it is taken in the selected schema namespace. If the $value already is a XML::LibXML::Element, then that one is used (and the $name ignored).</p> </dd> 
<dt>$obj-&gt;<b>enc</b>( $local, $value, [$id] )</dt> 
<dd>In the SOAP specification, encoding types are defined: elements which do not have a distinguishable name but use the type of the data as name. Yep, ugly! <p>example:</p>  <pre>  my $xml = $soap-&gt;enc('int', 43);
  my $xml = $soap-&gt;enc(int =&gt; 43);
  print $xml-&gt;toString;
    # &lt;SOAP-ENC:int&gt;43&lt;/SOAP-ENC:int&gt;
  my $xml = $soap-&gt;enc('int', 42, id =&gt; 'me');
  my $xml = $soap-&gt;enc(int =&gt; 42, id =&gt; 'me');
  print $xml-&gt;toString;
    # &lt;SOAP-ENC:int id=&quot;me&quot;&gt;42&lt;/SOAP-ENC:int&gt;
    </pre> </dd> 
<dt>$obj-&gt;<b>href</b>( $name, $element, [$id] )</dt> 
<dd>Create a reference element with $name to the existing $element. When the $element does not have an &quot;id&quot; attribute yet, then $id will be used. In case not $id was specified, then one is generated.</dd> 
<dt>$obj-&gt;<b>multidim</b>( &lt;$name|undef&gt;, $item_type, $elements, %options )</dt> 
<dd>A multi-dimensional array, less flexible than a single dimensional array, which can be created with <b>array()</b>. <p>The table of $elements (ARRAY of ARRAYs) must be full: in each of the dimensions, the length of each row must be the same. On the other hand, it may be sparse (contain undefs). The size of each dimension is determined by the length of its first element.</p>  <pre> -Option--Default
  id      undef
    </pre> </dd>
</dl> <dl> 
<dt>id =&gt; STRING</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>nil</b>( [$type], $name )</dt> 
<dd>Create an element with $name which explicitly has the &quot;xsi:nil&quot; attribute. If the $name is full (has a namespace to it), it will be translated into a QNAME, otherwise, it is considered not namespace qualified. <p>If a $type is given, then an explicit type parameter is added.</p> </dd> 
<dt>$obj-&gt;<b>prefixed</b>( $type|&lt;$ns,$local&gt; )</dt> 
<dd>Translate a $ns-$local combination (which may be represented as a packed $type) into a prefixed notation.</dd> 
<dt>$obj-&gt;<b>startEncoding</b>(%options)</dt> 
<dd> <pre> -Option--Default
  doc     &lt;created internally with utf8&gt;
    </pre> </dd>
</dl> <dl> 
<dt>doc =&gt; XML::LibXML::Document node</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>struct</b>($type, $childs)</dt> 
<dd>Create a structure, an element with children. The $childs must be fully prepared XML::LibXML::Element objects.</dd> 
<dt>$obj-&gt;<b>typed</b>($type, $name, $value)</dt> 
<dd>A &quot;typed&quot; element shows its type explicitly, via the &quot;xsi:type&quot; attribute. The $value will get processed via an auto-generated XML::Compile writer, so validated. The processing is cashed. <p>When $value already is an XML::LibXML::Element, then no processing nor value checking will be performed. The $name will be ignored.</p> <p>If the $type is not qualified, then it is interpreted as basic type, as defined by the selected schema. If you explicitly need a non-namespace typed item, then use an empty namespace. In any case, the type must be defined and the value is validated.</p> <p>example:</p>  <pre> my $xml = $soap-&gt;typed(int =&gt; count =&gt; 5);
 my $xml = $soap-&gt;typed(pack_type(SCHEMA1999, 'int'), count =&gt; 5);
 my $xml = $soap-&gt;typed(pack_type('', 'mine'), a =&gt; 1);
 my $xml = $soap-&gt;typed('{}mine'), a =&gt; 1); #same
    </pre> </dd>
</dl>
<p><i>Decoding</i></p>
<dl> 
<dt>$obj-&gt;<b>rpcDecode</b>($xmlnodes)</dt> 
<dd>Decode the elements found in the $xmlnodes (list of XML::LibXML::Node objects). Use Data::Dumper to figure-out what the produced output is: it is a guess, so may not be perfect (do not use RPC but document style soap for good results). <p>The decoded data is returned. When &quot;simplify&quot; is set, then the returned data is compact but may be sloppy. Otherwise, a HASH is returned containing as much info as could be extracted from the tree.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile-SOAP distribution version 3.28, built on August 01, 2022. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2007-2022 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
