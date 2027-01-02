---
title: "XML::Compile::Translate::Writer(3)"
name: "xml-compile-translate-writer"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-translate-writer/"
description: "XML::Compile::Translate::Writer – translate HASH to XML"
---

<p>XML::Compile::Translate::Writer – translate HASH to XML</p> <h2>INHERITANCE</h2>
<pre> XML::Compile::Translate::Writer
   is a XML::Compile::Translate
</pre> <h2>SYNOPSIS</h2>
<pre><code> my $schema = XML::Compile::Schema-&gt;new(...);
 my $code   = $schema-&gt;compile(WRITER =&gt; ...);</code></pre><h2>DESCRIPTION</h2>
<p>The translator understands schemas, but does not encode that into actions. This module implements those actions to translate from a (nested) Perl HASH structure onto XML.</p>
<p>Extends &quot;DESCRIPTION&quot; in XML::Compile::Translate.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in XML::Compile::Translate.</p> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in XML::Compile::Translate.</p> <h3>Translator options</h3>
<p>Extends &quot;Translator options&quot; in XML::Compile::Translate.</p> <h3>Processing Wildcards</h3>
<p>Complex elements can define &quot;any&quot; (element) and &quot;anyAttribute&quot; components, with unpredictable content. In this case, you are quite on your own in processing those constructs. The use of both schema components should be avoided: please specify your data-structures explicit by clean type extensions.</p>
<p>The procedure for the WRITER is simple: add key-value pairs to your hash, in which the value is a fully prepared XML::LibXML::Attr or XML::LibXML::Element. The keys have the form &quot;{namespace}type&quot;. The <i>namespace</i> component is important, because only spec conformant namespaces will be used. The elements and attributes are added in random order.</p>
<p><b>. Example: specify anyAttribute</b></p>

<pre> use XML::Compile::Util qw/pack_type/;
 my $attr = $doc-&gt;createAttributeNS($somens, $sometype, 42);
 my $h = { a =&gt; 12     # normal element or attribute
         , &quot;{$somens}$sometype&quot;        =&gt; $attr # anyAttribute
         , pack_type($somens, $mytype) =&gt; $attr # nicer
         , &quot;$prefix:$sometype&quot;         =&gt; $attr # [1.28]
         };
</pre> <h3>Mixed elements</h3>
<p>[0.79] ComplexType and ComplexContent components can be declared with the &quot;&lt;mixed=&quot;true&quot;&quot;&gt; attribute.</p>
<p>XML::Compile does not have a way to express these mixtures of information and text as Perl data-structures; the only way you can use those to the full extend, is by juggling with XML::LibXML nodes yourself.</p>
<p>You may provide a XML::LibXML::Element, which is complete, or a HASH which contains attributes values and an XML node with key '_'. When '_' contains a string, it will be translated into an XML text node.</p>
<p>XML::Compile::Schema::compile(mixed_elements) can be set to</p>
<dl> 
<dt>ATTRIBUTES (default)</dt> 
<dd>Add attributes to the provided node. When you provide a HASH, it is taken as node content with attributes. The content has to be stored with key '_'. When it is not a HASH, the data is node content. <p>There are various ways you can specify content. Up to [1.51], you could only pass a matching XML::LibXML::Element. Release [1.51] added strings to the spectrum. If the string does not contain encoded entities or &lt; and &gt;, then it is assumed to be a real perl string. When the string contains an XML fragment which has the same localname as to be created, that will be used. When the XML fragment is not wrapped in the expected node, this is created for you.</p> <p>In any case, attributes provided with the content will get added to the content data.</p> </dd> 
<dt>STRUCTURAL</dt> 
<dd>[0.89] behaves as if the attribute is not there: a data-structure can be used or an XML node.</dd>
</dl> <h3>Schema hooks</h3>
<p>All writer hooks behave differently. Be warned that the user values can be a SCALAR or a HASH, dependent on the type. You can intervene on higher data-structure levels, to repair lower levels, if you want to.</p>
<p>[1.48] The hooks get a long list of parameters. The $fulltype indicates the type of object which is being processed, which is especially useful with the 'extends' selector.</p>
<p><i>hooks executed before normal processing</i></p>
<p>The &quot;before&quot; hook gives you the opportunity to fix the user supplied data structure. The XML generator will complain about missing, superfluous, and erroneous values which you probably want to avoid.</p>
<p>The &quot;before&quot; hook returns new values. Just must not interfere with the user provided data. When &quot;undef&quot; is returned, the whole node will be cancelled.</p>
<p>On the moment, the only predefined &quot;before&quot; hook is &quot;PRINT_PATH&quot;.</p>
<p><b>. Example: before hook on user-provided HASH.</b></p>

<pre> sub beforeOnComplex($$$$)
 {   my ($doc, $values, $path, $fulltype) = @_;
     my %copy = %$values;
     $copy{extra} = 42;
     delete $copy{superfluous};
     $copy{count} =~ s/\D//g;    # only digits
     \%copy;
 }
</pre>
<p><b>. Example: before hook on simpleType data</b></p>

<pre> sub beforeOnSimple($$$$)
 {   my ($doc, $value, $path, $fulltype) = @_;
     $value * 100;    # convert euro to euro-cents
 }
</pre>
<p><b>. Example: before hook with object for complexType</b></p>

<pre> sub beforeOnObject($$$$)
 {   my ($doc, $obj, $path, $fulltype) = @_;
     +{ name     =&gt; $obj-&gt;name
      , price    =&gt; $obj-&gt;euro
      , currency =&gt; 'EUR'
      };
 }
</pre>
<p><i>hooks replacing the usual XML node generation</i></p>
<p>Only one &quot;replace&quot; hook can be defined. It must return a XML::LibXML::Node or &quot;undef&quot;. The hook must use the &quot;XML::LibXML::Document&quot; node (which is provided as first argument) to create a node.</p>
<p>As parameters, the called replace function will receive the document, user-provided values, location in the data tree (for error messages), the tag of the node with prefix attached, and a reference to the code which would be executed if the replace hook had not been active.</p>
<p>On the moment, the only predefined &quot;replace&quot; hook is &quot;SKIP&quot;.</p>
<p><b>. Example: replace hook</b></p>

<pre> sub replace($$$$$)
 {  my ($doc, $values, $path, $tag, $r, $fulltype) = @_
    my $node = $doc-&gt;createElement($tag);
    $node-&gt;appendText($values-&gt;{text});
    $node;
 }
</pre>
<p><i>hooks executed after the node was created</i></p>
<p>The &quot;after&quot; hooks, will each get a chance to modify the produced XML node, for instance to encapsulate it. Each time, the new XML node has to be returned.</p>
<p>On the moment, the only predefined &quot;after&quot; hook is &quot;PRINT_PATH&quot;.</p>
<p><b>. Example: add an extra sibbling after the usual process</b></p>

<pre> sub after($$$$)
 {   my ($doc, $node, $path, $values, $fulltype) = @_;
     my $child = $doc-&gt;createAttributeNS($myns, earth =&gt; 42);
     $node-&gt;addChild($child);
     $node;
 }
</pre>
<p><i>fixing bad schemas</i></p>
<p>When a schema makes a mess out of things, we can fix that with hooks. Also, when you need things that XML::Compile does not support (yet).</p>
<p><b>. Example: creating nodes with text</b></p>

<pre> {  my $text;
    sub before($$$)
    {   my ($doc, $values, $path) = @_;
        my %copy = %$values;
        $text = delete $copy{text};
        \%copy;
    }
    sub after($$$)
    {   my ($doc, $node, $path) = @_;
        $node-&gt;addChild($doc-&gt;createTextNode($text));
        $node;
    }
    $schema-&gt;addHook
     ( action =&gt; 'WRITER'
     , type   =&gt; 'mixed'
     , before =&gt; \&amp;before
     , after  =&gt; \&amp;after
     );
 }
</pre> <h3>Typemaps</h3>
<p>In a typemap, a relation between an XML element type and a Perl class (or object) is made. Each translator back-end will implement this a little differently. This section is about how the writer handles typemaps.</p>
<p><i>Typemap to Class</i></p>
<p>Usually, an XML type will be mapped on a Perl class. The Perl class implements the &quot;toXML&quot; method as serializer. That method should either return a data structure which fits that of the specific type, or an XML::LibXML::Element.</p>
<p>When translating the data-structure to XML, the process may encounter objects. Only if these objects appear at locations where a typemap is defined, they are treated smartly. When some other data than an objects is found on a location which has a typemap definition, it will be used as such; objects are optional.</p>
<p>The object (if present) will be checked to be of the expected class. It will be a compile-time error when the class does not implement the &quot;toXML&quot; method.</p>

<pre> $schema-&gt;typemap($sometype =&gt; 'My::Perl::Class');
 package My::Perl::Class;
 ...
 sub toXML
 {   my ($self, $xmltype, $doc) = @_;
     ...
     { a =&gt; { b =&gt; 42 }, c =&gt; 'aaa' };
 }
</pre>
<p>The $self is the object found in the data-structure provided by the user. $doc can be used to create your own XML::LibXML::Element. It is possible to use the same object on locations for different types: in this case, the toXML method can distiguisk what kind of data to return based on the $xmltype.</p>
<p><i>Typemap to Object</i></p>
<p>In this case, some helper object arranges the serialization of the provided object. This is especially useful when the provided object does not have the toXML implemented, for instance because it is an implementation not under your control. The helper object works like an interface.</p>

<pre> my $object = My::Perl::Class-&gt;new(...);
 $schema-&gt;typemap($sometype =&gt; $object);
 package My::Perl::Class;
 sub toXML
 {   my ($self, $object, $xmltype, $doc) = @_;
     ...
 }
</pre>
<p>The toXML will only be called then $object is blessed. If you wish to have access to some data-type in any case, then use a simple &quot;before&quot; hook.</p>
<p><i>Typemap to CODE</i></p>
<p>The light version of an interface object uses CODE references. The CODE reference is only called if a blessed value is found in the user provided data. It cannot be checked automatically whether it is blessed according to the expectation.</p>

<pre> $schema-&gt;typemap($t1 =&gt; \&amp;myhandler);
 sub myhandler
 {   my ($backend, $object, $xmltype, $doc) = @_;
     ...
 }
</pre>
<p><i>Typemap implementation</i></p>
<p>The typemap for the writer is implemented as a 'before' hook: just before the writer wants to start.</p>
<p>Of course, it could have been implemented by accepting an object anywhere in the input data. However, this would mean that all the (many) internal parser constructs would need to be extended. That would slow-down the writer considerably.</p> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile distribution version 1.64, built on October 21, 2024. Website: <i>http://perl.overmeer.net/xml-compile/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2006-2024 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
