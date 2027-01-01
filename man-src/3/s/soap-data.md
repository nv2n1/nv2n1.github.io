---
title: "SOAP::Data(3)"
name: "soap-data"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-data/"
description: "SOAP::Data – this class provides the means by which to explicitly manipulate and control all aspects of the way in which Perl data gets expressed as SOAP data entities."
---

<p>SOAP::Data – this class provides the means by which to explicitly manipulate and control all aspects of the way in which Perl data gets expressed as SOAP data entities.</p> <h2>DESCRIPTION</h2>
<p>The SOAP::Data class provides the means by which to explicitly manipulate and control all aspects of the way in which Perl data gets expressed as SOAP data entities. Most of the methods are accessors, which like those in SOAP::Lite are designed to return the current value if no new one is passed, while returning the object reference otherwise (allowing for chained method calls). Note that most accessors (except value) accept a new value for the data object as a second argument.</p> <h2>METHODS</h2>
<dl> 
<dt>new(optional key/value pairs)</dt> 
<dd> <pre>    $obj = SOAP::Data-&gt;new(name =&gt; 'idx', value =&gt; 5);
    </pre> <p>This is the class constructor. Almost all of the attributes related to the class may be passed to the constructor as key/value pairs. This method isn't often used directly because SOAP::Data objects are generally created for temporary use. It is available for those situations that require it.</p> </dd> 
<dt>name(new name, optional value)</dt> 
<dd> <pre>    $obj-&gt;name('index');
    </pre> <p>Gets or sets the current value of the name, as the object regards it. The name is what the serializer will use for the tag when generating the XML for this object. It is what will become the accessor for the data element. Optionally, the object's value may be updated if passed as a second argument.</p> </dd> 
<dt>type(new type, optional value)</dt> 
<dd> <pre>    $obj-&gt;type('int');
    </pre> <p>Gets or sets the type associated with the current value in the object. This is useful for those cases where the SOAP::Data object is used to explicitly specify the type of data that would otherwise be interpreted as a different type completely (such as perceiving the string 123 as an integer, instead). Allows the setting of the object's value, if passed as a second argument to the method.</p> </dd> 
<dt>uri(new uri, optional value)</dt> 
<dd> <pre>    $obj-&gt;uri('http://www.perl.com/SOAP');
    </pre> <p>Gets or sets the URI that will be used as the namespace for the resulting XML entity, if one is desired. This doesn't set the label for the namespace. If one isn't provided by means of the prefix method, one is generated automatically when needed. Also allows the setting of the object's value, if passed as a second argument to the method.</p> </dd> 
<dt>prefix(new prefix, optional value)</dt> 
<dd> <pre>    $obj-&gt;prefix('perl');
    </pre> <p>Provides the prefix, or label, for use when associating the data object with a specific namespace. Also allows the setting of the object's value, if passed as a second argument to the method.</p> </dd> 
<dt>attr(hash reference of attributes, optional value)</dt> 
<dd> <pre>    $obj-&gt;attr({ attr1 =&gt; 'value' });
    </pre> <p>Allows for the setting of arbitrary attributes on the data object. Keep in mind the requirement that any attributes not natively known to SOAP must be namespace-qualified. Also allows the setting of the object's value, if passed as a second argument to the method.</p> </dd> 
<dt>value(new value)</dt> 
<dd> <pre>    $obj-&gt;value(10);
    </pre> <p>Fetches the current value encapsulated by the object, or explicitly sets it.</p> </dd>
</dl>
<p>The last four methods are convenience shortcuts for the attributes that SOAP itself supports. Each also permits inclusion of a new value, as an optional second argument.</p>
<dl> 
<dt>actor(new actor, optional value)</dt> 
<dd> <pre>    $obj-&gt;actor($new_actor_name);
    </pre> <p>Gets or sets the value of the actor attribute; useful only when the object generates an entity for the message header.</p> </dd> 
<dt>mustUnderstand(boolean, optional value)</dt> 
<dd> <pre>    $obj-&gt;mustUnderstand(0);
    </pre> <p>Manipulates the mustUnderstand attribute, which tells the SOAP processor whether it is required to understand the entity in question.</p> </dd> 
<dt>encodingStyle(new encoding URN, optional value)</dt> 
<dd> <pre>    $obj-&gt;encodingStyle($soap_11_encoding);
    </pre> <p>This method is most likely to be used in places outside the header creation. Sets encodingStyle, which specifies an encoding that differs from the one that would otherwise be defaulted to.</p> </dd> 
<dt>root(boolean, optional value)</dt> 
<dd> <pre>    $obj-&gt;root(1);
    </pre> <p>When the application must explicitly specify which data element is to be regarded as the root element for the sake of generating the object model, this method provides the access to the root attribute.</p> </dd>
</dl> <h2>TYPE DETECTION</h2>
<p>SOAP::Lite's serializer will detect the type of any scalar passed in as a SOAP::Data object's value. Because Perl is loosely typed, the serializer is only able to detect types based upon a predetermined set of regular expressions. Therefore, type detection is not always 100% accurate. In such a case you may need to explicitly set the type of the element being encoded. For example, by default the following code will be serialized as an integer:</p>

<pre>  $elem = SOAP::Data-&gt;name('idx')-&gt;value(5);
</pre>
<p>If, however, you need to serialize this into a long, then the following code will do so:</p>

<pre>  $elem = SOAP::Data-&gt;name('idx')-&gt;value(5)-&gt;type('long');
</pre> <h2>EXAMPLES</h2> <h3>SIMPLE TYPES</h3>
<p>The following example will all produce the same XML:</p>

<pre>    $elem1 = SOAP::Data-&gt;new(name =&gt; 'idx', value =&gt; 5);
    $elem2 = SOAP::Data-&gt;name('idx' =&gt; 5);
    $elem3 = SOAP::Data-&gt;name('idx')-&gt;value(5);
</pre> <h3>COMPLEX TYPES</h3>
<p>A common question is how to do you created nested XML elements using SOAP::Lite. The following example demonstrates how:</p>

<pre>    SOAP::Data-&gt;name('foo' =&gt; \SOAP::Data-&gt;value(
        SOAP::Data-&gt;name('bar' =&gt; '123')));
</pre>
<p>The above code will produce the following XML:</p>

<pre>    &lt;foo&gt;
      &lt;bar&gt;123&lt;/bar&gt;
    &lt;/foo&gt;
</pre> <h3>ARRAYS</h3>
<p>The following code:</p>

<pre>    $elem1 = SOAP::Data-&gt;name('item' =&gt; 123)-&gt;type('SomeObject');
    $elem2 = SOAP::Data-&gt;name('item' =&gt; 456)-&gt;type('SomeObject');
    push(@array,$elem1);
    push(@array,$elem2);
    my $client = SOAP::Lite
        -&gt;readable(1)
        -&gt;uri($NS)
        -&gt;proxy($HOST);
    $temp_elements = SOAP::Data
        -&gt;name(&quot;CallDetails&quot; =&gt; \SOAP::Data-&gt;value(
              SOAP::Data-&gt;name(&quot;elem1&quot; =&gt; 'foo'),
              SOAP::Data-&gt;name(&quot;elem2&quot; =&gt; 'baz'),
              SOAP::Data-&gt;name(&quot;someArray&quot; =&gt; \SOAP::Data-&gt;value(
                  SOAP::Data-&gt;name(&quot;someArrayItem&quot; =&gt; @array)
                            -&gt;type(&quot;SomeObject&quot;))
                       )-&gt;type(&quot;ArrayOf_SomeObject&quot;) ))
    -&gt;type(&quot;SomeObject&quot;);
    $response = $client-&gt;someMethod($temp_elements);
</pre>
<p>Will produce the following XML:</p>

<pre>    &lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
    &lt;SOAP-ENV:Envelope
        xmlns:xsi=&quot;http://www.w3.org/2001/XMLSchema-instance&quot;
        xmlns:SOAP-ENC=&quot;http://schemas.xmlsoap.org/soap/encoding/&quot;
        xmlns:SOAP-ENV=&quot;http://schemas.xmlsoap.org/soap/envelope/&quot;
        xmlns:xsd=&quot;http://www.w3.org/2001/XMLSchema&quot;
        xmlns:namesp2=&quot;http://namespaces.soaplite.com/perl&quot;
        SOAP-ENV:encodingStyle=&quot;http://schemas.xmlsoap.org/soap/encoding/&quot;&gt;
      &lt;SOAP-ENV:Body&gt;
        &lt;namesp1:someMethod xmlns:namesp1=&quot;urn:TemperatureService&quot;&gt;
          &lt;CallDetails xsi:type=&quot;namesp2:SomeObject&quot;&gt;
            &lt;elem1 xsi:type=&quot;xsd:string&quot;&gt;foo&lt;/elem1&gt;
            &lt;elem2 xsi:type=&quot;xsd:string&quot;&gt;baz&lt;/elem2&gt;
            &lt;someArray xsi:type=&quot;namesp2:ArrayOf_SomeObject&quot;&gt;
              &lt;item xsi:type=&quot;namesp2:SomeObject&quot;&gt;123&lt;/bar&gt;
              &lt;item xsi:type=&quot;namesp2:SomeObject&quot;&gt;456&lt;/bar&gt;
            &lt;/someArray&gt;
          &lt;/CallDetails&gt;
        &lt;/namesp1:test&gt;
      &lt;/SOAP-ENV:Body&gt;
    &lt;/SOAP-ENV:Envelope&gt;
</pre>
<p>In the code above, the @array variable can be an array of anything. If you pass in an array of numbers, then SOAP::Lite will properly serialize that into such. If however you need to encode an array of complex types, then simply pass in an array of other SOAP::Data objects and you are all set.</p> <h3>COMPOSING MESSAGES USING RAW XML</h3>
<p>In some circumstances you may need to encode a message using raw unserialized XML text. To instantiate a SOAP::Data object using raw XML, do the following:</p>

<pre>    $xml_content = &quot;&lt;foo&gt;&lt;bar&gt;123&lt;/bar&gt;&lt;/foo&gt;&quot;;
    $elem = SOAP::Data-&gt;type('xml' =&gt; $xml_content);
</pre>
<p>SOAP::Lite's serializer simple takes whatever text is passed to it, and inserts into the encoded SOAP::Data element <i>verbatim</i>. The text input is NOT validated to ensure it is valid XML, nor is the resulting SOAP::Data element validated to ensure that it will produce valid XML. Therefore, it is incumbent upon the developer to ensure that any XML data used in this fashion is valid and will result in a valid XML document.</p> <h3>MULTIPLE NAMESPACES</h3>
<p>When working with complex types it may be necessary to declare multiple namespaces. The following code demonstrates how to do so:</p>

<pre>    $elem = SOAP::Data-&gt;name(&quot;myElement&quot; =&gt; &quot;myValue&quot;)
                      -&gt;attr( { 'xmlns:foo2' =&gt; 'urn:Foo2',
                                'xmlns:foo3' =&gt; 'urn:Foo3' } );
</pre>
<p>This will produce the following XML:</p>

<pre>    &lt;myElement xmlns:foo2=&quot;urn:Foo2&quot; xmlns:foo3=&quot;urn:Foo3&quot;&gt;myValue&lt;/myElement&gt;
</pre> <h2>SEE ALSO</h2>
<p>SOAP::Header, SOAP::SOM, SOAP::Serializer</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Special thanks to O'Reilly publishing which has graciously allowed SOAP::Lite to republish and redistribute large excerpts from <i>Programming Web Services with Perl</i>, mainly the SOAP::Lite reference found in Appendix B.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2004 Paul Kulchenko. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<p>Paul Kulchenko (paulclinger@yahoo.com)</p>
<p>Randy J. Ray (rjray@blackperl.com)</p>
<p>Byrne Reese (byrne@majordojo.com)</p>
