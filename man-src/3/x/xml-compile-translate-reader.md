---
title: "XML::Compile::Translate::Reader(3)"
name: "xml-compile-translate-reader"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-translate-reader/"
description: "XML::Compile::Translate::Reader – translate XML to HASH"
---

<p>XML::Compile::Translate::Reader – translate XML to HASH</p> <h2>INHERITANCE</h2>
<pre> XML::Compile::Translate::Reader
   is a XML::Compile::Translate
</pre> <h2>SYNOPSIS</h2>
<pre><code> my $schema = XML::Compile::Schema-&gt;new(...);
 my $code   = $schema-&gt;compile(READER =&gt; ...);</code></pre><h2>DESCRIPTION</h2>
<p>The translator understands schemas, but does not encode that into actions. This module implements those actions to translate from XML into a (nested) Perl HASH structure.</p>
<p>Extends &quot;DESCRIPTION&quot; in XML::Compile::Translate.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in XML::Compile::Translate.</p> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in XML::Compile::Translate.</p> <h3>Translator options</h3>
<p>Extends &quot;Translator options&quot; in XML::Compile::Translate.</p> <h3>Processing Wildcards</h3>
<p>If you want to collect information from the XML structure, which is permitted by &quot;any&quot; and &quot;anyAttribute&quot; specifications in the schema, you have to implement that yourself. The problem is &quot;XML::Compile&quot; has less knowledge than you about the possible data.</p>
<p><i>option any_attribute</i></p>
<p>By default, the &quot;anyAttribute&quot; specification is ignored. When &quot;TAKE_ALL&quot; is given, all attributes which are fulfilling the name-space requirement added to the returned data-structure. As key, the absolute element name will be used, with as value the related unparsed XML element.</p>
<p>In the current implementation, if an explicit attribute is also covered by the name-spaces permitted by the anyAttribute definition, then it will also appear in that list (and hence the handler will be called as well).</p>
<p>Use XML::Compile::Schema::compile(any_attribute) to write your own handler, to influence the behavior. The handler will be called for each attribute, and you must return list of pairs of derived information. When the returned is empty, the attribute data is lost. The value may be a complex structure.</p>
<p><b>. Example: anyAttribute in a READER</b></p>
<p>Say your schema looks like this:</p>

<pre> &lt;schema targetNamespace=&quot;http://mine&quot;
    xmlns:me=&quot;http://mine&quot; ...&gt;
   &lt;element name=&quot;el&quot;&gt;
     &lt;complexType&gt;
       &lt;attribute name=&quot;a&quot; type=&quot;xs:int&quot; /&gt;
       &lt;anyAttribute namespace=&quot;##targetNamespace&quot;
          processContents=&quot;lax&quot;&gt;
     &lt;/complexType&gt;
   &lt;/element&gt;
   &lt;simpleType name=&quot;non-empty&quot;&gt;
     &lt;restriction base=&quot;NCName&quot; /&gt;
   &lt;/simpleType&gt;
 &lt;/schema&gt;
</pre>
<p>Then, in an application, you write:</p>

<pre> my $r = $schema-&gt;compile
  ( READER =&gt; pack_type('http://mine', 'el')
  , anyAttribute =&gt; 'ALL'
  );
 # or lazy: READER =&gt; '{http://mine}el'
 my $h = $r-&gt;( &lt;&lt;'__XML' );
   &lt;el xmlns:me=&quot;http://mine&quot;&gt;
     &lt;a&gt;42&lt;/a&gt;
     &lt;b type=&quot;me:non-empty&quot;&gt;
        everything
     &lt;/b&gt;
   &lt;/el&gt;
 __XML
 use Data::Dumper 'Dumper';
 print Dumper $h;
 __XML__
</pre>
<p>The output is something like</p>

<pre> $VAR1 =
  { a =&gt; 42
  , '{http://mine}a' =&gt; ... # XML::LibXML::Node with &lt;a&gt;42&lt;/a&gt;
  , '{http://mine}b' =&gt; ... # XML::LibXML::Node with &lt;b&gt;everything&lt;/b&gt;
  };
</pre>
<p>You can improve the reader with a callback. When you know that the extra attribute is always of type &quot;non-empty&quot;, then you can do</p>

<pre> my $read = $schema-&gt;compile
  ( READER =&gt; '{http://mine}el'
  , anyAttribute =&gt; \&amp;filter
  );
 my $anyAttRead = $schema-&gt;compile
  ( READER =&gt; '{http://mine}non-empty'
  );
 sub filter($$$$)
 {   my ($fqn, $xml, $path, $translator) = @_;
     return () if $fqn ne '{http://mine}b';
     (b =&gt; $anyAttRead-&gt;($xml));
 }
 my $h = $r-&gt;( see above );
 print Dumper $h;
</pre>
<p>Which will result in</p>

<pre> $VAR1 =
  { a =&gt; 42
  , b =&gt; 'everything'
  };
</pre>
<p>The filter will be called twice, but return nothing in the first case. You can implement any kind of complex processing in the filter.</p>
<p><i>option any_element</i></p>
<p>By default, the &quot;any&quot; definition in a schema will ignore all elements from the container which are not used. Also in this case &quot;TAKE_ALL&quot; is required to produce &quot;any&quot; results. &quot;SKIP_ALL&quot; will ignore all results, although this are being processed for validation needs.</p>
<p><i>option any_type CODE</i></p>
<p>By default, the elements which have type &quot;xsd:anyType&quot; will return an XML::LibXML::Element when there are sub-elements. Otherwise, it will return the textual content.</p>
<p>If you pass your own CODE reference, you can change this behavior. It will get called with the path, the node, and the default handler. Be awayre the $node may actually be a string already.</p>

<pre>   $schema-&gt;compile(READER =&gt; ..., any_type =&gt; \&amp;handle_any_type);
   sub handle_any_type($$$)
   { my ($path, $node, $handler) = @_;
     ref $node or return $node;
     $node;
   }
</pre> <h3>Mixed elements</h3>
<p>[available since 0.86] ComplexType and ComplexContent components can be declared with the &quot;&lt;mixed=&quot;true&quot;&quot;&gt; attribute. This implies that text is not limited to the content of containers, but may also be used inbetween elements. Usually, you will only find ignorable white-space between elements.</p>
<p>In this example, the &quot;a&quot; container is marked to be mixed: <br/> &lt;a id=&quot;5&quot;&gt; before &lt;b&gt;2&lt;/b&gt; after &lt;/a&gt;</p>
<p>Often the &quot;mixed&quot; option is bending one of both ways: either the element is needed as text, or the element should be parsed and the text ignored. The reader has various options to avoid the need of processing raw XML::LibXML nodes.</p>
<p>[1.00] When the return is a HASH, that HASH will also contain the &quot;_MIXED_ELEMENT_MODE&quot; key, to help people understand what happens. This is not possible for all modes, only for some.</p>
<p>With XML::Compile::Schema::compile(mixed_elements) set to</p>
<dl> 
<dt>ATTRIBUTES (the default)</dt> 
<dd>a HASH is returned, the attributes are processed. The node is found as XML::LibXML::Element with the key '_'. Above example will produce <br/> $r = { id =&gt; 5, _ =&gt; $xmlnode };</dd> 
<dt>TEXTUAL</dt> 
<dd>Like the previous, but now the textual representation of the content is returned with key '_'. Above example will produce <br/> $r = { id =&gt; 5, _ =&gt; ' before 2 after '};</dd> 
<dt>STRUCTURAL</dt> 
<dd>will remove all mixed-in text, and treat the element as normal element. The example will be transformed into <br/> $r = { id =&gt; 5, b =&gt; 2 };</dd> 
<dt>XML_NODE</dt> 
<dd>return the XML::LibXML::Node itself. The example: <br/> $r = $xmlnode;</dd> 
<dt>XML_STRING</dt> 
<dd>return the mixed node as XML string, just as in the source. Be warned that it is rather expensive: the string was parsed and then stringified again, which is costly for large nodes. Result: <br/> $r = '&lt;a id=&quot;5&quot;&gt; before &lt;b&gt;2&lt;/b&gt; after &lt;/a&gt;';</dd> 
<dt>CODE reference</dt> 
<dd>the reference is called with the XML::LibXML::Node as first argument. When a value is returned (even undef), then the right tag with the value will be included in the translators result. When an empty list is returned by the code reference, then nothing is returned (which may result in an error if the element is required according to the schema)</dd>
</dl>
<p>When some of your mixed elements need different behavior from other elements, then you have to go play with the normal hooks in specific cases.</p> <h3>Schema hooks</h3>
<p><i>hooks executed before the XML is being processed</i></p>
<p>The &quot;before&quot; hooks receives an XML::LibXML::Node object and the path string. It must return a new (or same) XML node which will be used from then on. You probably can best modify a node clone, not the original as provided by the user. When &quot;undef&quot; is returned, the whole node will disappear.</p>
<p>This hook offers a predefined &quot;PRINT_PATH&quot;.</p>
<p><b>. Example: to trace the paths</b></p>

<pre> $schema-&gt;addHook
   ( action =&gt; 'READER'
   , path   =&gt; qr/./
   , before =&gt; 'PRINT_PATH'
   );
</pre>
<p><i>hooks executed as replacement</i></p>
<p>Your &quot;replace&quot; hook should return a list of key-value pairs. To produce it, it will get the XML::LibXML::Element, the translator settings as HASH, the path, and the localname.</p>
<p>This hook has a predefined &quot;SKIP&quot;, which will not process the found element, but simply return the string &quot;SKIPPED&quot; as value. This way, a whole tree of unneeded translations can be avoided.</p>
<p>[1.51] The predefined hook &quot;XML_NODE&quot; will not attempt to parse the selected element, but returns the XML::LibXML::Element node instead. This may break on some schema-contained validations.</p>
<p>Sometimes, the Schema spec is such a mess, that XML::Compile cannot automatically translate it. I have seen cases where confusion over name-spaces is created: a choice between three elements with the same name but different types. Well, in such case you may use XML::LibXML::Simple to translate a part of your tree. Simply</p>

<pre> use XML::LibXML::Simple  qw/XMLin/;
 $schema-&gt;addHook
   ( action  =&gt; 'READER'
   , type    =&gt; 'tns:xyz'     # or pack_type($tns,'xyz')
  #  path    =&gt; qr!/company$! # by element name
   , replace =&gt;
       sub { my ($xml, $args, $path, $type, $r) = @_;
             ($type =&gt; XMLin($xml, ...));
           }
   );
</pre>
<p><i>hooks for post-processing, after the data is collected</i></p>
<p>Your code reference gets called with three parameters: the XML node, the data collected and the path. Be careful that the collected data might be a SCALAR (for simpleType). Return a HASH or a SCALAR. &quot;undef&quot; may work, unless it is the value of a required element you throw awy.</p>
<p>This hook also offers a predefined &quot;PRINT_PATH&quot;. Besides, it has &quot;INCLUDE_PATH&quot;, &quot;XML_NODE&quot;, &quot;NODE_TYPE&quot;, &quot;ELEMENT_ORDER&quot;, and &quot;ATTRIBUTE_ORDER&quot;, which will result in additional fields in the HASH, respectively containing the NODE which was processed (an XML::LibXML::Element), the type_of_node, the element names, and the attribute names. The keys start with an underscore &quot;_&quot;.</p> <h3>Typemaps</h3>
<p>In a typemap, a relation between an XML element type and a Perl class (or object) is made. Each translator back-end will implement this a little differently. This section is about how the reader handles typemaps.</p>
<p><i>Typemap to Class</i></p>
<p>Usually, an XML type will be mapped on a Perl class. The Perl class implements the &quot;fromXML&quot; method as constructor.</p>

<pre> $schema-&gt;addTypemaps($sometype =&gt; 'My::Perl::Class');
 package My::Perl::Class;
 ...
 sub fromXML
 {   my ($class, $data, $xmltype) = @_;
     my $self = $class-&gt;new($data);
     ...
     $self;
 }
</pre>
<p>Your method returns the data which will be included in the result tree of the reader. You may return an object, the unmodified $data, or &quot;undef&quot;. When &quot;undef&quot; is returned, this may fail the schema parser when the data element is required.</p>
<p>In the simpelest implementation, the class stores its data exactly as the XML structure:</p>

<pre> package My::Perl::Class;
 sub fromXML
 {   my ($class, $data, $xmltype) = @_;
     bless $data, $class;
 }
 # The same, even shorter:
 sub fromXML { bless $_[1], $_[0] }
</pre>
<p><i>Typemap to Object</i></p>
<p>Another option is to implement an object factory: one object which creates other objects. In this case, the $xmltype parameter can come of use, to have one object spawning many different other objects.</p>

<pre> my $object = My::Perl::Class-&gt;new(...);
 $schema-&gt;typemap($sometype =&gt; $object);
 package My::Perl::Class;
 sub fromXML
 {   my ($object, $xmltype, $data) = @_;
     return Some::Other::Class-&gt;new($data);
 }
</pre>
<p>This object factory may be a very simple solution when you map XML onto objects which are not under your control; where there is not way to add the &quot;fromXML&quot; method.</p>
<p><i>Typemap to CODE</i></p>
<p>The light version of an object factory works with CODE references.</p>

<pre> $schema-&gt;typemap($t1 =&gt; \&amp;myhandler);
 sub myhandler
 {   my ($backend, $data, $type) = @_;
     return My::Perl::Class-&gt;new($data)
         if $backend eq 'READER';
     $data;
 }
 # shorter
 $schema-&gt;typemap($t1 =&gt; sub {My::Perl::Class-&gt;new($_[1])} );
</pre>
<p><i>Typemap implementation</i></p>
<p>Internally, the typemap is simply translated into an &quot;after&quot; hook for the specific type. After the data was processed via the usual mechanism, the hook will call method &quot;fromXML&quot; on the class or object you specified with the data which was read. You may still use &quot;before&quot; and &quot;replace&quot; hooks, if you need them.</p>
<p>Syntactic sugar:</p>

<pre>  $schema-&gt;typemap($t1 =&gt; 'My::Package');
  $schema-&gt;typemap($t2 =&gt; $object);
</pre>
<p>is comparible to</p>

<pre>  $schema-&gt;typemap($t1 =&gt; sub {My::Package-&gt;fromXML(@_)});
  $schema-&gt;typemap($t2 =&gt; sub {$object-&gt;fromXML(@_)} );
</pre>
<p>with some extra checks.</p> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile distribution version 1.64, built on October 21, 2024. Website: <i>http://perl.overmeer.net/xml-compile/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2006-2024 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
