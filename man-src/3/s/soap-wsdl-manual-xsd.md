---
title: "SOAP::WSDL::Manual::XSD(3)"
name: "soap-wsdl-manual-xsd"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-manual-xsd/"
description: "SOAP::WSDL::Manual::XSD – SOAP::WSDL's XML Schema implementation"
---

<p>SOAP::WSDL::Manual::XSD – SOAP::WSDL's XML Schema implementation</p> <h2>DESCRIPTION</h2>
<p>SOAP::WSDL's XML Schema implementation translates XML Schema definitions into perl classes.</p>
<p>Every top-level type or element in a XML schema is translated into a perl class (usually in it's own file).</p>
<p>Atomic types are either directly included in the class of their parent's node, or as sub-package in their parent class' file.</p>
<p>While the implementation is still incomplete, it covers the XML schema definitions used by most object mappers.</p> <h2>USAGE</h2>
<p>You can use SOAP::WSDL::XSD based classes just like any perl class - you may instantiate it, inherit from it etc.</p>
<p>You should be aware, that SOAP::WSDL::XSD based classes are inside-out classes using Class::Std::Fast, though - things you would expect from hash-based classes like using the blessed hash ref as data storage won't work.</p>
<p>Moreover, most all SOAP::WSDL::XSD::Typelib based classes override Class::Std::Fast's default constructor for speed - you should not expect BUILD or START methods to work, unless you call them yourself (or define a new constructor).</p>
<p>All SOAP::WSDL::XSD based complexType classes allow a hash ref matching their data structure as only parameter to <b>new()</b>. You may mix hash and list refs and objects in the structure passed to new - as long as the structure matches, it will work fine.</p>
<p>All SOAP::WSDL::XSD based simpleType (and builtin) classes accept a single hash ref with the only key &quot;value&quot; and the value to be set as value.</p> <h3>Conversions</h3>
<p><i>Array dereference</i></p>
<p>All SOAP::WSDL::XSD based classes overload arrayification - that is being accessed as a list ref - with a method returning [ $self ].</p>
<p>This means that you can safely use the results of get_ELEMENT calls on complexTypes as list refs (you'll have to check for definedness, though - see SOAP::WSDL::XSD::Typelib::Builtin for details.</p>
<p>To iterate over a (potential) list of child elements just do the following:</p>

<pre> if (defined $obj-&gt;get_ELEMENT()) {
     for (@{ $obj-&gt;get_ELEMENT() }) {
        ...
     }
 }
</pre>
<p>This is especially useful in mini-languages like HTML::Template::Compiled, where you could say</p>

<pre> &lt;%IF_DEFINED obj.get_ELEMENT %&gt;
    &lt;%LOOP obj.get_ELEMENT %&gt;
       ...
    &lt;%/LOOP&gt;
 &lt;%IF%&gt;
</pre>
<p>Note that this does not work in HTML::Template::Compiled yet - the code generated for the template checks UNIVERSAL::isa instead of dereferencing. There's a ticket open in HTC to solve the issue.</p>
<p><i>as_hash_ref</i></p>
<p>SOAP::WSDL::XSD::Typelib::ComplexType based objects have a method as_hash_ref, which returns the object's content as a hash reference.</p>
<p>This can be convenient for cloning:</p>

<pre> my $class = ref $old;
 my $clone = $class-&gt;new( $old-&gt;as_hash_ref() );
</pre>
<p>To convert from one type to another, you can just say</p>

<pre> my $new = MyTypes::NewType-&gt;new( $old-&gt;as_hash_ref() );
</pre>
<p>Of course this will only work if MyTypes::NewType has a superset of the old object class' elements.</p>
<p>Note that XML attribute data is not included in the hash ref output yet.</p> <h2>HOW IT WORKS</h2> <h3>Base classes</h3>
<p>SOAP::WSDL::XSD provides a set of base classes for the construction of XML schema defined type classes.</p>
<p><i>Builtin types</i></p>
<p>SOAP::WSDL::XSD provides classes for all builtin XML Schema datatypes.</p>
<p>For a list and reference on these classes, see SOAP::WSDL::XSD::Typelib::Builtin.</p>
<p><i>Derivation classes</i></p>
<p>For derivation by list, the list derivation class SOAP::WSDL::XSD::Typelib::Builtin::list exists.</p>
<p>Derivation by restriction is handled without the help of additional classes.</p>
<p><i>Element construction class</i></p>
<p>For the construction of element classes, the element superclass SOAP::WSDL::XSD::Typelib::Element exists. All elements are ultimately derived from this class. Elements may inherit from type classes, too - see &quot;TRANSLATION RULES&quot; for details.</p>
<p><i>complexType construction class</i></p>
<p>For the construction of complexType classes, the construction class SOAP::WSDL::XSD::Typelib::ComplexType is provided. It provides a __factory method for placing attributes in generated classes, and generating appropriate setter/getter accessors.</p>
<p>The setters are special: They handle complex data structures of any type (meaning hash refs, list refs and objects, and any combination of them), as long as their structure matches the expected structure.</p> <h2>TRANSLATION RULES</h2> <h3>element</h3>
<p>TODO add more elaborate description</p>
<p><i>element with type attribute</i></p>
<p>Elements defined by referencing a builtin or user defined type inherit from SOAP::WSDL::XSD::Typelib::Element and from the corresponding type class.</p>

<pre>  Element       Type
  base class    class
     ^            ^
     |            |
      ------------
          |
 Element type=&quot;&quot; class
</pre>
<p><i>element with ref attribute</i></p>
<p>Elements defined by referencing another element inherit from the corresponding element class.</p>

<pre> referenced Element class
          ^
          |
 Element ref=&quot;&quot; class
</pre>
<p><i>element with atomic simpleType</i></p>
<p>Elements defined by a atomic simpleType from SOAP::WSDL::XSD::Typelib::Element and from the base type of the atomic type.</p>

<pre>   Element     atomic Type
  base class   base class
     ^              ^
     |              |
      --------------
            |
 element simpleType class
</pre>
<p><i>element with atomic complexType</i></p>
<p>Elements defined with a atomic complexType inherit from SOAP::WSDL::XSD::Typelib::Element and from SOAP::WSDL::XSD::Typelib::ComplexType.</p>

<pre>   Element     complexType
  base class   base class
     ^              ^
     |              |
      --------------
            |
 element complexType class
</pre> <h3>complexType</h3>
<p>TODO add more elaborate description</p>
<p>Some content models are not implemented yet. The content models implemented are described below.</p>
<p><i>complexType with &quot;all&quot; variety</i></p>
<p>Complex types with &quot;all&quot; variety inherit from SOAP::WSDL::XSD::Typelib::ComplexType, and call it's factory method for creating fields and accessors/mutators for the complexType's elements.</p>
<p>All element's type classes are loaded. Complex type classes have a &quot;has a&quot; relationship to their element fields.</p>
<p>Element fields may either be element classes (for element ref=&quot;&quot;) or type classes (for element type=&quot;&quot;). No extra element classes are created for a complexType's elements.</p>

<pre>  complexType
  base class
       ^
       |
 complexType all
 ----------------     has a
 element name=&quot;a&quot; ------------&gt; Element or type class object
 element name=&quot;b&quot; ------------&gt; Element or type class object
</pre>
<p>The implementation for all does enforce the order of elements as described in the WSDL, even though this is not required by the XML Schema specification.</p>
<p><i>complexType with &quot;sequence&quot; variety</i></p>
<p>The implementation of the &quot;sequence&quot; variety is the same as for all.</p>
<p><i>complexType with &quot;choice&quot; variety</i></p>
<p>The implementation for choice currently is the same as for all - which means, no check for occurrence are made.</p>
<p><i>complexType with complexContent content model</i></p>
<p>Note that complexType classes with complexContent content model don't exhibit their type via the xsi:type attribute yet, so they currently cannot be used as a replacement for their base type.</p>
<p>SOAP::WSDL's XSD deserializer backend does not recognize the xsi:type=&quot;&quot; attribute either yet.</p>
<ul> <li>restriction variety <p>ComplexType classes with restriction variety inherit from their base type. No additional processing or content checking is performed yet.</p>  <pre>    complexType
  base type class
        ^
        |
   complexType
   restriction
    </pre> </li> <li>extension variety <p>ComplexType classes with extension variety inherit from the XSD base complexType class and from their base type.</p> <p>Extension classes are checked for (re-)defining all elements of their parent class.</p> <p>Note that a derived type's elements (=properties) overrides the getter / setter methods for all inherited elements. All object data is stored in the derived type's class, not in the defining class (See Class::Std for a discussion on inside out object data storage).</p> <p>No additional processing or content checking is performed yet.</p>  <pre>  complexType        complexType
  base class       base type class
       ^                 ^
       |                 |
        -----------------
       |
   complexType
    extension
    </pre> </li>
</ul> <h3>SimpleType</h3>
<p>TODO add more elaborate description</p>
<p>Some derivation methods are not implemented yet. The derivation methods implemented are described below.</p>
<p><i>Derivation by list</i></p>
<p>Derivation by list is implemented by inheriting from both the base type and SOAP::WSDL::XSD::Typelib::XSD::list.</p>
<p><i>Derivation by restriction</i></p>
<p>Derivation by restriction is implemented by inheriting from a base type and applying the required restrictions.</p> <h2>FACETS</h2>
<p>XML Schema facets are not implemented yet.</p>
<p>They will probably implemented some day by putting constant methods into the correspondent classes.</p> <h3>Attributes</h3>
<p>The attribute set for a XML element (derived from anySimpleType or complexType) is implemented as a sub-package of the element derived from SOAP::WSDL::XSD::Typelib::AttributeSet.</p>
<p>The sub-package is named as the corresponding type or element package, suffixed with &quot;XmlAttr&quot;. The suffix &quot;XmlAttr&quot; has carefully been chosen to avoid potential naming clashes: The name XmlAttr cannot be included as element or type name in XML schemas - the XML standard bans the use of names starting with &quot;xml&quot; (case-insensitive).</p>
<p>All XML attributes for a XML element are set- and retrievable via the method &quot;attr&quot;. The name is chosen to allow mimicking SOAP::Lite's behaviour, which allows setting a SOAP::Data object's attributes via &quot;attr&quot;.</p>

<pre> my $attrSet = $obj-&gt;attr();
 $obj-&gt;attr({
     whitespace =&gt; 'preserve',
     nillable =&gt; 1,
 });
</pre>
<p>SOAP::WSDL::XSD::Typelib::AttributeSet is derived from SOAP::WSDL::XSD::Typelib::ComplexType with content model &quot;all&quot;. The individual attributes can be set and retrieved via the respective set_FOO / get_FOO methods.</p>
<p>The &quot;attr&quot; method provides auto-vivification: An xml object's attribute set is instantiated when accessed.</p>
<p>Auto-vivification is only triggered if there actually <b>is</b> a set of attributes for the class/object in question, so you may want to test whether the result of -&gt;attr is defined:</p>

<pre> my $attr = $unknownObject-&gt;attr();
 if (defined($attr)) {
     $unknownObject-&gt;attr({
         some =&gt; 'value',
     });
 }
</pre> <h3>group</h3>
<p>CAVEAT: Group resolution is not implemented yet.</p>
<p>XML Schema Group definitions are just treated as aliases that can be inserted in complexType definitions by referencing them. That is, there's no difference between a complexType with simpleContent and a sequence of three elements, and a complexType with simpleContent referencing a group containing the same sequence of elements.</p> <h2>CAVEATS</h2>
<dl> 
<dt>•</dt> 
<dd>START and BUILD are not being called <p>In contrast to &quot;normal&quot; Class::Std::Fast based objects, the classes of the SOAP::WSDL::XSD::Typelib:: hierarchy (and all type and element classes generated by SOAP::WSDL) override Class::Std's constructor for performance reasons.</p> <p>If you inherit from such a class and place a START or BUILD method in it, it will not get called - at least not unless you place something like this at the top of you code:</p>  <pre> use Class::Std::Fast::Storable;
    </pre> <p>In this case, Class::Std::Fast::Storable will export a <b>new()</b> method into your class, which in turn calls START and BUILD.</p> <p>The constructors of all SOAP::WSDL::XSD::Typelib:: classes don't !</p> </dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>The following XML Schema declaration elements are not supported yet:</p> <h3>XML Schema elements partially supported</h3>
<p><i>Type definition elements</i></p>
<dl> 
<dt>•</dt> 
<dd>simpleContent <p>simpleContent is only supported with a restriction or extension with a &quot;base&quot; attribute. simpleContent declarations deriving from a atomic type are not supported (yet).</p> </dd>
</dl>
<p><i>Inclusion elements</i></p>
<dl> 
<dt>•</dt> 
<dd>import <p>The import inclusion element requires the schemaLocation attribute for resolving the XML schema to import. Support for the import element is implemented in SOAP::WSDL::Expat::WSDLParser, so alternative parsers may or may not support the import element.</p> <p>SOAP::WSDL::Expat::WSDLParser keeps track of included schemas and prevents import loops.</p> </dd>
</dl>
<p><i>Facets</i></p>
<p>The following XML Schema declaration elements are supported, but have no effect yet.</p>
<ul> <li>enumeration</li> <li>fractionDigits</li> <li>length</li> <li>maxExclusive</li> <li>maxInclusiove</li> <li>maxLength</li> <li>minExclusive</li> <li>minInclusive</li> <li>minLength</li> <li>pattern</li> <li>totalDigits</li> <li>whitespace</li>
</ul> <h3>XML Schema elements not implemented</h3>
<p><i>Declaration elements</i></p>
<dl> 
<dt>•</dt> 
<dd>notation</dd>
</dl>
<p><i>Content model definition elements</i></p>
<ul> <li>any <p>The horror of each XML schema implementation: Just anything...</p> <p>&quot;any&quot; declarations are not supported yet.</p> </li> <li>anyAttribute</li> <li>attributeGroup <p>&quot;attributeGroup&quot; declarations actually just are macros for XML Schema writers: Including an attributeGroup in a declaration has the same effect as including all attributes in the group.</p> <p>Just not implemented yet.</p> </li> <li>group <p>The group definition element is not supported yet.</p> </li>
</ul>
<p><i>Identity definition elements</i></p>
<p>These declaration elements don't declare XML elements, but apply identity constraints. They have no effect yet.</p>
<ul> <li>field</li> <li>key</li> <li>keyref</li> <li>selector</li> <li>unique</li>
</ul>
<p><i>Inclusion elements</i></p>
<ul> <li>include <p>Use of the include inclusion element is forbidden by the WS-I basic profile. It is not supported (yet).</p> </li> <li>redefine <p>Not supported (yet).</p> </li>
</ul>
<p><i>* Documentation elements</i></p>
<dl> 
<dt>•</dt> 
<dd>appinfo <p>The appinfo documentation element is ignored.</p> </dd>
</dl> <h2>LICENSE</h2>
<p>Copyright 2007,2008 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 390 $
 $LastChangedBy: kutterma $
 $Id: Client.pm 390 2007-11-16 22:18:32Z kutterma $
 $HeadURL: http://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Client.pm $
</pre>
