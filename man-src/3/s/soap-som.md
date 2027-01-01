---
title: "SOAP::SOM(3)"
name: "soap-som"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-som/"
description: "SOAP::SOM – provides access to the values contained in SOAP Response"
---

<p>SOAP::SOM – provides access to the values contained in SOAP Response</p> <h2>DESCRIPTION</h2>
<p>Objects from the SOAP::SOM class aren't generally instantiated directly by an application. Rather, they are handed back by the deserialization of a message. In other words, developers will almost never do this:</p>

<pre>    $som = SOAP::SOM-&gt;new;
</pre>
<p>SOAP::SOM objects are returned by a SOAP::Lite call in a client context. For example:</p>

<pre>    my $client = SOAP::Lite
        -&gt;readable(1)
        -&gt;uri($NS)
        -&gt;proxy($HOST)
    $som = $client-&gt;someMethod();
</pre> <h2>METHODS</h2>
<dl> 
<dt>new(message)</dt> 
<dd> <pre>    $som = SOAP::SOM-&gt;new($message_as_xml);
    </pre> <p>As said, the need to actually create an object of this class should be very rare. However, if the need arises, the syntax must be followed. The single argument to new must be a valid XML document the parser will understand as a SOAP response.</p> </dd>
</dl>
<p>The following group of methods provide general data retrieval from the SOAP::SOM object. The model for this is an abbreviated form of XPath. Following this group are methods that are geared towards specific retrieval of commonly requested elements.</p>
<dl> 
<dt>match(path)</dt> 
<dd> <pre>    $som-&gt;match('/Envelope/Body/[1]');
    </pre> <p>This method sets the internal pointers within the data structure so that the retrieval methods that follow will have access to the desired data. In the example path, the match is being made against the method entity, which is the first child tag of the body in a SOAP response. The enumeration of container children starts at 1 in this syntax, not 0. The returned value is dependent on the context of the call. If the call is made in a boolean context (such as &quot;if ($som-&gt;match($path))&quot;), the return value is a boolean indicating whether the requested path matched at all. Otherwise, an object reference is returned. The returned object is also a SOAP::SOM instance but is smaller, containing the subset of the document tree matched by the expression.</p> </dd> 
<dt>valueof(node)</dt> 
<dd> <pre>    $res = $som-&gt;valueof('[1]');
    </pre> <p>When the SOAP::SOM object has matched a path internally with the match method, this method allows retrieval of the data within any of the matched nodes. The data comes back as native Perl data, not a class instance (see dataof). In a scalar context, this method returns just the first element from a matched node set. In an array context, all elements are returned. Assuming that the earlier call happens after the earlier call to match, it retrieves the result entity from the method response that is contained in $som, as this is the first child element in a method-response tag.</p> </dd> 
<dt>dataof(node)</dt> 
<dd> <pre>    $resobj = $som-&gt;dataof('[1]');
    </pre> <p>Performs the same operation as the earlier valueof method, except that the data is left in its SOAP::Data form, rather than being deserialized. This allows full access to all the attributes that were serialized along with the data, such as namespace and encoding.</p> </dd> 
<dt>headerof(node)</dt> 
<dd> <pre>    $resobj = $som-&gt;headerof('[1]');
    </pre> <p>Acts much like dataof, except that it returns an object of the SOAP::Header class (covered later in this chapter), rather than SOAP::Data. This is the preferred interface for manipulating the header entities in a message.</p> </dd> 
<dt>namespaceuriof(node)</dt> 
<dd> <pre>    $ns = $som-&gt;namespaceof('[1]');
    </pre> <p>Retrieves the namespace URI that governs the requested node. Note that namespaces are inherited, so this method will return the relevant value, even if it derives from a parent or other ancestor node.</p> </dd>
</dl>
<p>The following methods provide more direct access to the message envelope. All these methods return some form of a Perl value, most often a hash reference, when called. Context is also relevant: in a scalar context only the first matching node is returned, while in an array context, all matching nodes are. When called as a static method or as a regular function (such as &quot;SOAP::SOM::envelope&quot;), any of the following methods returns the XPath string that is used with the match method to retrieve the data.</p>
<dl> 
<dt>root</dt> 
<dd> <pre>    $root = $som-&gt;root;
    </pre> <p>Returns the value of the root element as a hash reference. It behaves exactly as &quot;$som-&quot;valueof('/')&gt; does.</p> </dd> 
<dt>envelope</dt> 
<dd> <pre>    $envelope = $som-&gt;envelope;
    </pre> <p>Retrieves the &quot;Envelope&quot; element of the message, returning it and its data as a hash reference. Keys in the hash will be Header and Body (plus any optional elements that may be present in a SOAP 1.1 envelope), whose values will be the serialized header and body, respectively.</p> </dd> 
<dt>header</dt> 
<dd> <pre>    $header = $som-&gt;header;
    </pre> <p>Retrieves the header portion of the envelope as a hash reference. All data within it will have been deserialized. If the attributes of the header are desired, the static form of the method can be combined with match to fetch the header as a SOAP::Data object:</p>  <pre>    $header = $som-&gt;match(SOAP::SOM::header)-&gt;dataof;
    </pre> </dd> 
<dt>headers</dt> 
<dd> <pre>    @hdrs = $som-&gt;headers;
    </pre> <p>Retrieves the node set of values with deserialized headers from within the Header container. This is different from the earlier header method in that it returns the whole header as a single structure, and this returns the child elements as an array. In other words, the following expressions yield the same data structure:</p>  <pre>    $header = ($som-&gt;headers)[0];
    $header = $som-&gt;valueof(SOAP::SOM::header.'/[1]');
    </pre> </dd> 
<dt>body</dt> 
<dd> <pre>    $body = $som-&gt;body;
    </pre> <p>Retrieves the message body as a hash reference. The entity tags act as keys, with their deserialized content providing the values.</p> </dd> 
<dt>fault</dt> 
<dd> <pre>    if ($som-&gt;fault) { die $som-&gt;fault-&gt;faultstring }
    </pre> <p>Acts both as a boolean test whether a fault occurred, and as a way to retrieve the Fault entity itself from the message body as a hash reference. If the message contains a fault, the next four methods (faultcode, faultstring, faultactor, and faultdetail) may be used to retrieve the respective parts of the fault (which are also available on the hash reference as keys). If fault in a boolean context is true, the &quot;result&quot;, &quot;paramsin&quot;, &quot;paramsout&quot;, and &quot;method&quot; methods all return &quot;undef&quot;.</p> </dd> 
<dt>faultcode</dt> 
<dd> <pre>    $code = $som-&gt;faultcode;
    </pre> <p>Returns the faultcode element of the fault if there is a fault; undef otherwise.</p> </dd> 
<dt>faultstring</dt> 
<dd> <pre>    $string = $som-&gt;faultstring;
    </pre> <p>Returns the faultstring element of the fault if there is a fault; undef otherwise.</p> </dd> 
<dt>faultactor</dt> 
<dd> <pre>    $actor = $som-&gt;faultactor;
    </pre> <p>Returns the faultactor element of the fault, if there is a fault and if the actor was specified within it. The faultactor element is optional in the serialization of a fault, so it may not always be present. This element is usually a string.</p> </dd> 
<dt>faultdetail</dt> 
<dd> <pre>    $detail = $som-&gt;faultdetail;
    </pre> <p>Returns the content of the detail element of the fault, if there is a fault and if the detail element was provided. Note that the name of the element isn't the same as the method, due to the possibility for confusion had the method been called simply, detail. As with the faultactor element, this isn't always a required component of a fault, so it isn't guaranteed to be present. The specification for the detail portion of a fault calls for it to contain a series of element tags, so the application may expect a hash reference as a return value when detail information is available (and undef otherwise).</p> </dd> 
<dt>method</dt> 
<dd> <pre>    $method = $som-&gt;method
    </pre> <p>Retrieves the &quot;method&quot; element of the message, as a hash reference. This includes all input parameters when called on a request message or all result/output parameters when called on a response message. If there is a fault present in the message, it returns undef.</p> </dd> 
<dt>result</dt> 
<dd> <pre>    $value = $som-&gt;result;
    </pre> <p>Returns the value that is the result of a SOAP response. The value will be already deserialized into a native Perl datatype.</p> </dd> 
<dt>paramsin</dt> 
<dd> <pre>    @list = $som-&gt;paramsin;
    </pre> <p>Retrieves the parameters being passed in on a SOAP request. If called in a scalar context, the first parameter is returned. When called in a list context, the full list of all parameters is returned. Each parameter is a hash reference, following the established structure for such return values.</p> </dd> 
<dt>paramsout</dt> 
<dd> <pre>    @list = $som-&gt;paramsout;
    </pre> <p>Returns the output parameters from a SOAP response. These are the named parameters that are returned in addition to the explicit response entity itself. It shares the same scalar/list context behavior as the paramsin method.</p> </dd> 
<dt>paramsall</dt> 
<dd> <pre>    @list = $som-&gt;paramsall;
    </pre> <p>Returns all parameters from a SOAP response, including the result entity itself, as one array.</p> </dd> 
<dt><b>parts()</b></dt> 
<dd>Return an array of &quot;MIME::Entity&quot;'s if the current payload contains attachments, or returns undefined if payload is not MIME multipart.</dd> 
<dt><b>is_multipart()</b></dt> 
<dd>Returns true if payload is MIME multipart, false otherwise.</dd>
</dl> <h2>EXAMPLES</h2> <h3>ACCESSING ELEMENT VALUES</h3>
<p>Suppose for the following SOAP Envelope:</p>

<pre>    &lt;Envelope&gt;
      &lt;Body&gt;
        &lt;fooResponse&gt;
          &lt;bar&gt;abcd&lt;/bar&gt;
        &lt;/fooResponse&gt;
      &lt;/Body&gt;
    &lt;/Envelope&gt;
</pre>
<p>And suppose you wanted to access the value of the bar element, then use the following code:</p>

<pre>    my $soap = SOAP::Lite
        -&gt;uri($SOME_NS)
        -&gt;proxy($SOME_HOST);
    my $som = $soap-&gt;foo();
    print $som-&gt;valueof('//fooResponse/bar');
</pre> <h3>ACCESSING ATTRIBUTE VALUES</h3>
<p>Suppose the following SOAP Envelope:</p>

<pre>    &lt;Envelope&gt;
      &lt;Body&gt;
        &lt;c2fResponse&gt;
          &lt;convertedTemp test=&quot;foo&quot;&gt;98.6&lt;/convertedTemp&gt;
        &lt;/c2fResponse&gt;
      &lt;/Body&gt;
    &lt;/Envelope&gt;
</pre>
<p>Then to print the attribute 'test' use the following code:</p>

<pre>    print &quot;The attribute is: &quot; .
      $som-&gt;dataof('//c2fResponse/convertedTemp')-&gt;attr-&gt;{'test'};
</pre> <h3>ITERATING OVER AN ARRAY</h3>
<p>Suppose for the following SOAP Envelope:</p>

<pre>    &lt;Envelope&gt;
      &lt;Body&gt;
        &lt;catalog&gt;
          &lt;product&gt;
            &lt;title&gt;Programming Web Service with Perl&lt;/title&gt;
            &lt;price&gt;$29.95&lt;/price&gt;
          &lt;/product&gt;
          &lt;product&gt;
            &lt;title&gt;Perl Cookbook&lt;/title&gt;
            &lt;price&gt;$49.95&lt;/price&gt;
          &lt;/product&gt;
        &lt;/catalog&gt;
      &lt;/Body&gt;
    &lt;/Envelope&gt;
</pre>
<p>If the SOAP Envelope returned contained an array, use the following code to iterate over the array:</p>

<pre>    for my $t ($som-&gt;valueof('//catalog/product')) {
      print $t-&gt;{title} . &quot; - &quot; . $t-&gt;{price} . &quot;\n&quot;;
    }
</pre> <h3>DETECTING A SOAP FAULT</h3>
<p>A SOAP::SOM object is returned by a SOAP::Lite client regardless of whether the call succeeded or not. Therefore, a SOAP Client is responsible for determining if the returned value is a fault or not. To do so, use the <b>fault()</b> method which returns 1 if the SOAP::SOM object is a fault and 0 otherwise.</p>

<pre>    my $som = $client-&gt;someMethod(@parameters);
    if ($som-&gt;fault) {
      print $som-&gt;faultdetail;
    } else {
      # do something
    }
</pre> <h3>PARSING ARRAYS OF ARRAYS</h3>
<p>The most efficient way To parse and to extract data out of an array containing another array encoded in a SOAP::SOM object is the following:</p>

<pre>    $xml = &lt;&lt;END_XML;
    &lt;foo&gt;
      &lt;person&gt;
        &lt;foo&gt;123&lt;/foo&gt;
        &lt;foo&gt;456&lt;/foo&gt;
      &lt;/person&gt;
      &lt;person&gt;
        &lt;foo&gt;789&lt;/foo&gt;
        &lt;foo&gt;012&lt;/foo&gt;
      &lt;/person&gt;
    &lt;/foo&gt;
    END_XML
    my $som = SOAP::Deserializer-&gt;deserialize($xml);
    my $i = 0;
    foreach my $a ($som-&gt;dataof(&quot;//person/*&quot;)) {
        $i++;
        my $j = 0;
        foreach my $b ($som-&gt;dataof(&quot;//person/[$i]/*&quot;)) {
            $j++;
            # do something
        }
    }
</pre> <h2>SEE ALSO</h2>
<p>SOAP::Data, SOAP::Serializer</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Special thanks to O'Reilly publishing which has graciously allowed SOAP::Lite to republish and redistribute large excerpts from <i>Programming Web Services with Perl</i>, mainly the SOAP::Lite reference found in Appendix B.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2004 Paul Kulchenko. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<p>Paul Kulchenko (paulclinger@yahoo.com)</p>
<p>Randy J. Ray (rjray@blackperl.com)</p>
<p>Byrne Reese (byrne@majordojo.com)</p>
