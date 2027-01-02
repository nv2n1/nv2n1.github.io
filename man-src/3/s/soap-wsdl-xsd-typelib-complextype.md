---
title: "SOAP::WSDL::XSD::Typelib::ComplexType(3)"
name: "soap-wsdl-xsd-typelib-complextype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-xsd-typelib-complextype/"
description: "SOAP::WSDL::XSD::Typelib::ComplexType – Base class for complexType node classes"
---

<p>SOAP::WSDL::XSD::Typelib::ComplexType – Base class for complexType node classes</p> <h2>Subclassing</h2>
<p>To subclass, write a package like this:</p>

<pre> package MyComplexType;
 use Class::Std::Fast::Storable constructor =&gt; 'none';
 use base qw(SOAP::WSDL::XSD::Typelib::ComplexType);
 # we only need the :get attribute qualifier.
 # set and init_arg are automatically created by
 # SOAP::WSDL::XSD::Typelib::ComplexType
 my %first_attr_of   :ATTR(:get&lt;first_attr&gt;  :default&lt;()&gt;);
 my %second_attr_of  :ATTR(:get&lt;second_attr&gt; :default&lt;()&gt;);
 my %third_attr_of   :ATTR(:get&lt;third_attr&gt;  :default&lt;()&gt;);
 # the order of elements in a complexType
 my @elements_from = qw(first_attr second_attr third_attr);
 # references to the private hashes
 my %attribute_of = (
    first_attr  =&gt; \%first_attr_of,
    second_attr =&gt; \%second_attr_of,
    third_attr  =&gt; \%third_attr_of,
 );
 # classes_of: Classes the child elements should be of
 my %classes_of = (
    first_attr  =&gt; 'My::FirstElement',
    second_attr =&gt; 'My::SecondElement',
    third_attr  =&gt; 'My::ThirdElement',
 );
 # call _factory
 __PACKAGE__-&gt;_factory(
    \@elements_from,
    \%attributes_of,
    \%classes_of,
 );
 1;
</pre>
<p>When subclassing, the following methods are created in the subclass:</p> <h3>new</h3>
<p>Constructor. For your convenience, new will accept data for the object's properties in the following forms:</p>

<pre> hash refs
 1) of scalars
 2) of list refs
 3) of hash refs
 4) of objects
 5) mixed stuff of all of the above
</pre>
<p><b>new()</b> will set the data via the set_FOO methods to the object's element properties.</p>
<p>Data passed to new must comply to the object's structure or <b>new()</b> will complain. Objects passed must be of the expected type, or <b>new()</b> will complain, too.</p>
<p>The special key <b>xmlattr</b> may be used to pass XML attributes. This key is chosen, because &quot;xmlattr&quot; cannot legally be used as XML name (it starts with &quot;xml&quot;). Passing a hash ref structure as value to &quot;xmlattr&quot; has the same effect as passing the same structure to a call to &quot;$obj-&quot;<b>attr()</b>&gt;</p>
<p>Examples:</p>

<pre> my $obj = MyClass-&gt;new({ MyName =&gt; $value });
 my $obj = MyClass-&gt;new({
     MyName =&gt; {
         DeepName =&gt; $value,
     },
     MySecondName =&gt; $value,
 });
 my $obj = MyClass-&gt;new({
     MyName =&gt; [
        { DeepName =&gt; $value },
        { DeepName =&gt; $other_value },
     ],
     MySecondName =&gt; $object,
     MyThirdName =&gt; [ $object1, $object2 ],
 });
</pre>
<p>my $obj = MyClass-&gt;new({ <br/> xmlattr =&gt; { name =&gt; 'foo' }, <br/> MyName =&gt; { <br/> DeepName =&gt; $value, <br/> }, <br/> MySecondName =&gt; $value, <br/> });</p>
<p>In case your building on Class::Std, please note the following limitations:</p>
<p>The <b>new()</b> method from Class::Std will be overridden, so you should not rely on it's behaviour.</p>
<p>Your START and BUILD methods are called, but the class' inheritance tree is not traversed.</p> <h3>set_FOO</h3>
<p>A mutator method for every element property.</p>
<p>For your convenience, the set_FOO methods will accept all kind of data you can think of (and all combinations of them) as input - with the exception of GLOBS and filehandles.</p>
<p>This means you may set element properties by passing</p>

<pre> a) objects
 b) scalars
 c) list refs
 d) hash refs
 e) mixed stuff of all of the above
</pre>
<p>Examples are similar to the examples provided for <b>new()</b> above.</p>
<p>Note that you cannot delete a property by setting it to undef - this sets the property to an empty property object (with value undef).</p>
<p>To delete a property, say:</p>

<pre> $obj-&gt;set_FOO();
</pre> <h3>attr</h3>
<p>Returns / sets the attribute object associated with the object. XML Attributes are modeled as attribute objects - their classes are usually private (i.e. part of the associated class' file, not in a separate file named after the attribute class).</p>
<p>Note that attribute support is still experimental.</p> <h3>as_bool</h3>
<p>Returns the boolean value of the complexType (always true).</p> <h3>as_hash_ref</h3>
<p>Returns a hash ref representation of the complexType object</p>
<p>Attributes are included under the special key &quot;xmlattr&quot; (if any).</p>
<p>The inclusion of attributes can be suppressed by calling</p>

<pre> $obj-&gt;as_has_ref(1);
</pre>
<p>or even globally by setting</p>

<pre> $SOAP::WSDL::XSD::Typelib::ComplexType::AS_HASH_REF_WITHOUT_ATTRIBUTES = 1;
</pre>
<p>Note that using the $AS_HASH_REF_WITHOUT_ATTRIBUTES global variable is strongly discouraged. Use of this variable is deprecated and will be removed as of version 2.1</p>
<p>as_hash_ref can be used for deep cloning. The following statement creates a deep clone of a SOAP::WSDL::ComplexType-based object</p>

<pre> my $clone = ref($obj)-&gt;new($obj-&gt;as_hash_ref());
</pre> <h3>serialize_attr</h3>
<p>Serialize a complexType's attributes</p> <h3>serialize</h3>
<p>Serialize a ComplexType object to XML. Exported via symbol table into derived classes.</p> <h2>Bugs and limitations</h2>
<ul> <li>Incomplete API <p>Not all variants of XML Schema ComplexType definitions are supported yet.</p> <p>Variants known to work are:</p>  <pre> sequence
 all
 complexContent containing sequence/all definitions
    </pre> </li> <li>Thread safety <p>SOAP::WSDL::XSD::Typelib::Builtin::ComplexType uses Class::Std::Fast::Storable which uses Class::Std. Class::Std is not thread safe, so SOAP::WSDL::XSD::Typelib::Builtin::ComplexType is neither.</p> </li> <li>XML Schema facets <p>No facets are implemented yet.</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2007 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 851 $
 $LastChangedBy: kutterma $
 $Id: ComplexType.pm 851 2009-05-15 22:45:18Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/XSD/Typelib/ComplexType.pm $
</pre>
