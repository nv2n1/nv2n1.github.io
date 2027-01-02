---
title: "SOAP::WSDL::XSD::Typelib::Builtin(3)"
name: "soap-wsdl-xsd-typelib-builtin"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-xsd-typelib-builtin/"
description: "SOAP::WSDL::XSD::Typelib::Builtin – Built-in XML Schema datatypes"
---

<p>SOAP::WSDL::XSD::Typelib::Builtin – Built-in XML Schema datatypes</p> <h2>DESCRIPTION</h2>
<p>The SOAP::WSDL::XSD::Typelib::Builtin hierarchy implements all builtin types from the XML schema specification.</p>
<p>All XML schema derived types inherit from SOAP::WSDL::XSD::Typelib::Builtin::anyType.</p>
<p>These basic type classes are most useful when used as element or simpleType base classes.</p>
<p>Using SOAP::WSDL::XSD::Typelib::Builtin uses all of the builtin datatype classes.</p>
<p>All builtin types feature common behaviour described below in &quot;OVERLOADED OPERATORS&quot;</p> <h2>EXAMPLES</h2>
<pre> my $bool = SOAP::WSDL::XSD::Typelib::Builtin::bool-&gt;new({ value =&gt; 0} );
 print $bool;    # prints &quot;true&quot;
 # implements &lt;simpleType name=&quot;MySimpleType&quot;&gt;
 #               &lt;list itemType=&quot;xsd:string&quot; /&gt;
 #            &lt;/simpleType&gt;
 package MySimpleType;
 use SOAP::WSDL::XSD::Typelib::Builtin;
 use SOAP::WSDL::XSD::Typelib::SimpleType;
 use base qw(SOAP::WSDL::XSD::Typelib::SimpleType
    SOAP::WSDL::XSD::Typelib::Builtin::list
    SOAP::WSDL::XSD::Typelib::Builtin::string
 );
 1;
 # somewhere else
 my $list = MySimpleType-&gt;new({ value =&gt; [ 'You', 'shall', 'overcome' ] });
 print $list;   # prints &quot;You shall overcome&quot;
</pre> <h2>CLASS HIERARCHY</h2>
<p>This is the inheritance graph for builtin types.</p>
<p>Types with [] marker describe types derived via the item in [] in the XML Schema specs.</p>
<p>Derivation is implemented via multiple inheritance with the derivation method as first item in the base class list.</p>

<pre> anyType
 - anySimpleType
     - duration
     - dateTime
     - date
     - time
     - gYearMonth
     - gYear
     - gMonthDay
     - gDay
     - gMonth
     - boolean
     - base64Binary
     - hexBinary
     - float
     - decimal
         - integer
         - nonPositiveInteger
             - negativeInteger
         - nonNegativeInteger
             - positiveInteger
             - unsignedLong
             - unsignedInt
             - unsignedShort
             - unsignedByte
         - long
             - int
                 - short
                     - byte
     - double
     - anyURI
     - NOTATION
     - string
          - normalizedString
              - language
              - Name
                  - NCName
                      - ID
                      - IDREF
                          - IDREFS [list]
                      - ENTITY
              - token
                  - NMTOKEN
                      - NMTOKENS [list]
</pre> <h2>OVERLOADED OPERATORS</h2>
<p>Overloading is implemented via Class::Std's trait mechanism.</p>
<p>The following behaviours apply:</p>
<ul> <li>string context <p>All classes use the &quot;serialize&quot; method for stringification.</p> </li> <li>bool context <p>All classes derived from anySimpleType return their value in bool context</p> </li> <li>numeric context <p>The boolean class returns 0 or 1 in numeric context.</p> <p>decimal, float and double (and derived classes) return their value in numeric context.</p> </li> <li>arrayification (@{}) <p>When accessed as a list ref, objects of all classes return a list ref with the object itself as single element.</p> <p>This is most useful for writing loops without additional conversions, especially in mini-languages found in templating systems or the like, which may not natively support converting to list refs.</p> <p>Instead of writing something like</p>  <pre> my $value = $complexType-&gt;get_ELEMENT;
 $value = ref $value eq 'ARRAY' ? $value : [ $value ];
 for (@{ $value }) { ... }
    </pre> <p>you can just write</p>  <pre> for (@{ $complexType-&gt;get_ELEMENT }) {...}
    </pre> <p>Note that complexTypes with undef elements still return undef when accessing an undefined element, so when an element may be empty you still have to write something like:</p>  <pre> my $value = $complexType-&gt;get_ELEMENT();
 if (defined $value) {
     for (@{ $value }) {
         ...
     }
 }
    </pre> </li>
</ul> <h2>Subclasses</h2> <h3>SOAP::WSDL::XSD::Typelib::Builtin::anyType</h3>
<p>Base class for all types</p> <h3>SOAP::WSDL::XSD::Typelib::Builtin::anySimpleType</h3>
<p>Base class for all simple types</p> <h3>SOAP::WSDL::XSD::Typelib::Builtin::anyURI</h3>
<p>Type representing URIs</p> <h3>SOAP::WSDL::XSD::Typelib::Builtin::boolean</h3>
<p>Represents boolean data.</p>
<p>Serializes to &quot;true&quot; or &quot;false&quot;.</p>
<p>Everything true in perl and not &quot;false&quot; is deserialized as true.</p>
<p>Returns true/false in boolean context.</p>
<p>Returns 1 / 0 in numeric context.</p>
<p>boolean objects have a special method for deleting their value, because calling &quot;setl_value(undef)&quot; results in the value being set to false.</p>

<pre> $obj-&gt;delete_value();
</pre> <h3>SOAP::WSDL::XSD::Typelib::Builtin::byte</h3>
<p>byte integer objects.</p> <h3>SOAP::WSDL::XSD::Typelib::Builtin::date</h3>
<p>date values are automatically converted into XML date strings during setting:</p>

<pre> YYYY-MM-DD+zz:zz
</pre>
<p>The time zone is set to the local time zone if not included.</p>
<p>All input variants supported by Date::Parse are supported. You may even pass in dateTime strings - the time part will be ignored. Note that set_value is around 100 times slower when setting non-XML-time strings</p>
<p>When setting dates before the beginning of the epoch (negative UNIX timestamp), you should use the XML date string format for setting dates. The behaviour of Date::Parse for dates before the epoch is system dependent.</p> <h3>SOAP::WSDL::XSD::Typelib::Builtin::dateTime</h3>
<p>dateTime values are automatically converted into XML dateTime strings during setting:</p>

<pre> YYYY-MM-DDThh:mm:ss.nnnnnnn+zz:zz
</pre>
<p>The fraction of seconds (nnnnnnn) part is optional. Fractions of seconds may be given with arbitrary precision</p>
<p>The fraction of seconds part is excluded in converted values, as it would always be 0.</p>
<p>All input variants supported by Date::Parse are supported. Note that set_value is around 100 times slower when setting non-XML-time strings</p> <h3>SOAP::WSDL::XSD::Typelib::Builtin::decimal</h3>
<p>decimal is the base of all non-float numbers</p> <h3>SOAP::WSDL::XSD::Typelib::Builtin::double</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::duration</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::ENTITY</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::float</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::gDay</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::gMonth</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::gMonthDay</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::gYear</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::gYearMonth</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::hexBinary</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::ID</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::IDREF</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::IDREFS</h3>
<p>List of SOAP::WSDL::XSD::Typelib::Builtin::IDREF objects.</p>
<p>Derived by SOAP::WSDL::XSD::Typelib::Builtin::list.</p> <h3>SOAP::WSDL::XSD::Typelib::Builtin::int</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::integer</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::language</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::list</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::long</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::Name</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::NCName</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::negativeInteger</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::nonNegativeInteger</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::nonPositiveInteger</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::normalizedString</h3>
<p>Tab, newline and carriage return characters are replaced by whitespace in set_value.</p> <h3>SOAP::WSDL::XSD::Typelib::Builtin::NOTATION</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::positiveInteger</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::QName</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::short</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::string</h3>
<p>String values are XML-escaped on serialization.</p>
<p>The following characters are escaped: &lt;, &gt;, &amp;</p> <h3>SOAP::WSDL::XSD::Typelib::Builtin::time</h3>
<p>time values are automatically converted into XML time strings during setting:</p>

<pre> hh:mm:ss.nnnnnnn+zz:zz
 hh:mm:ss+zz:zz
</pre>
<p>The time zone is set to the local time zone if not included. The optional nanoseconds part is not included in converted values, as it would always be 0.</p>
<p>All input variants supported by Date::Parse are supported. You may even pass in dateTime strings - the date part will be ignored. Note that set_value is around 100 times slower when setting non-XML-time strings.</p> <h3>SOAP::WSDL::XSD::Typelib::Builtin::token</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::unsignedByte</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::unsignedInt</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::unsignedLong</h3> <h3>SOAP::WSDL::XSD::Typelib::Builtin::unsignedShort</h3> <h2>CAVEATS</h2>
<dl> 
<dt>•</dt> 
<dd>set_value <p>In contrast to Class::Std-generated mutators (setters), set_value does not return the last value.</p> <p>This is for speed reasons: SOAP::WSDL never needs to know the last value when calling set_calue, but calls it over and over again...</p> </dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<ul> <li>Thread safety <p>SOAP::WSDL::XSD::Typelib::Builtin uses Class::Std::Fast::Storable which uses Class::Std. Class::Std is not thread safe, so SOAP::WSDL::XSD::Typelib::Builtin is neither.</p> </li> <li>XML Schema facets <p>No facets are implemented yet.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Replace whitespace by @ in e-mail address.</p>

<pre> Martin Kutter E&lt;gt&gt;martin.kutter fen-net.deE&lt;lt&gt;
</pre> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2004-2007 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p>
