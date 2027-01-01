---
title: "SOAP::Lite(3)"
name: "soap-lite"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-lite/"
description: "SOAP::Lite – Perl's Web Services Toolkit"
---

<p>SOAP::Lite – Perl's Web Services Toolkit</p> <h2>DESCRIPTION</h2>
<p>SOAP::Lite is a collection of Perl modules which provides a simple and lightweight interface to the Simple Object Access Protocol (SOAP) both on client and server side.</p> <h2>PERL VERSION WARNING</h2>
<p>As of version SOAP::Lite version 1.05, no perl versions before 5.8 will be supported.</p>
<p>SOAP::Lite 0.71 will be the last version of SOAP::Lite running on perl 5.005</p>
<p>Future versions of SOAP::Lite will require at least perl 5.6.0</p>
<p>If you have not had the time to upgrade your perl, you should consider this now.</p> <h2>OVERVIEW OF CLASSES AND PACKAGES</h2>
<dl> 
<dt><i>lib/SOAP/Lite.pm</i></dt> 
<dd>SOAP::Lite - Main class provides all logic <p>SOAP::Transport - Transport backend</p> <p>SOAP::Data - Data objects</p> <p>SOAP::Header - Header Data Objects</p> <p>SOAP::Serializer - Serializes data structures to SOAP messages</p> <p>SOAP::Deserializer - Deserializes SOAP messages into SOAP::SOM objects</p> <p>SOAP::SOM - SOAP Message objects</p> <p>SOAP::Constants - Provides access to common constants and defaults</p> <p>SOAP::Trace - Tracing facilities</p> <p>SOAP::Schema - Provides access and stub(s) for schema(s)</p> <p>SOAP::Schema::WSDL - WSDL implementation for SOAP::Schema</p> <p>SOAP::Server - Handles requests on server side</p> <p>SOAP::Server::Object - Handles objects-by-reference</p> <p>SOAP::Fault - Provides support for Faults on server side</p> <p>SOAP::Utils - A set of private and public utility subroutines</p> </dd> 
<dt><i>lib/SOAP/Packager.pm</i></dt> 
<dd>SOAP::Packager - Provides an abstract class for implementing custom packagers. <p>SOAP::Packager::MIME - Provides MIME support to SOAP::Lite</p> <p>SOAP::Packager::DIME - Provides DIME support to SOAP::Lite</p> </dd> 
<dt><i>lib/SOAP/Transport/HTTP.pm</i></dt> 
<dd>SOAP::Transport::HTTP::Client - Client interface to HTTP transport <p>SOAP::Transport::HTTP::Server - Server interface to HTTP transport</p> <p>SOAP::Transport::HTTP::CGI - CGI implementation of server interface</p> <p>SOAP::Transport::HTTP::Daemon - Daemon implementation of server interface</p> <p>SOAP::Transport::HTTP::Apache - mod_perl implementation of server interface</p> </dd> 
<dt><i>lib/SOAP/Transport/POP3.pm</i></dt> 
<dd>SOAP::Transport::POP3::Server - Server interface to POP3 protocol</dd> 
<dt><i>lib/SOAP/Transport/MAILTO.pm</i></dt> 
<dd>SOAP::Transport::MAILTO::Client - Client interface to SMTP/sendmail</dd> 
<dt><i>lib/SOAP/Transport/LOCAL.pm</i></dt> 
<dd>SOAP::Transport::LOCAL::Client - Client interface to local transport</dd> 
<dt><i>lib/SOAP/Transport/TCP.pm</i></dt> 
<dd>SOAP::Transport::TCP::Server - Server interface to TCP protocol <p>SOAP::Transport::TCP::Client - Client interface to TCP protocol</p> </dd> 
<dt><i>lib/SOAP/Transport/IO.pm</i></dt> 
<dd>SOAP::Transport::IO::Server - Server interface to IO transport</dd>
</dl> <h2>METHODS</h2>
<p>All accessor methods return the current value when called with no arguments, while returning the object reference itself when called with a new value. This allows the set-attribute calls to be chained together.</p>
<dl> 
<dt>new(optional key/value pairs)</dt> 
<dd> <pre>    $client = SOAP::Lite-&gt;new(proxy =&gt; $endpoint)
    </pre> <p>Constructor. Many of the accessor methods defined here may be initialized at creation by providing their name as a key, followed by the desired value. The example provides the value for the proxy element of the client.</p> </dd> 
<dt>transport(optional transport object)</dt> 
<dd> <pre>    $transp = $client-&gt;transport( );
    </pre> <p>Gets or sets the transport object used for sending/receiving SOAP messages.</p> <p>See SOAP::Transport for details.</p> </dd> 
<dt>serializer(optional serializer object)</dt> 
<dd> <pre>    $serial = $client-&gt;serializer( )
    </pre> <p>Gets or sets the serializer object used for creating XML messages.</p> <p>See SOAP::Serializer for details.</p> </dd> 
<dt>packager(optional packager object)</dt> 
<dd> <pre>    $packager = $client-&gt;packager( )
    </pre> <p>Provides access to the &quot;SOAP::Packager&quot; object that the client uses to manage the use of attachments. The default packager is a MIME packager, but unless you specify parts to send, no MIME formatting will be done.</p> <p>See also: SOAP::Packager.</p> </dd> 
<dt>proxy(endpoint, optional extra arguments)</dt> 
<dd> <pre>    $client-&gt;proxy('http://soap.xml.info/ endPoint');
    </pre> <p>The proxy is the server or endpoint to which the client is going to connect. This method allows the setting of the endpoint, along with any extra information that the transport object may need when communicating the request.</p> <p>This method is actually an alias to the proxy method of SOAP::Transport. It is the same as typing:</p>  <pre>    $client-&gt;transport( )-&gt;proxy(...arguments);
    </pre> <p>Extra parameters can be passed to <b>proxy()</b> - see below.</p> </dd>
</dl> <dl> 
<dt>compress_threshold</dt> 
<dd>See COMPRESSION in HTTP::Transport.</dd> 
<dt>All initialization options from the underlying transport layer</dt> 
<dd>The options for HTTP(S) are the same as for LWP::UserAgent's <b>new()</b> method. <p>A common option is to create a instance of HTTP::Cookies and pass it as cookie_jar option:</p>  <pre> my $cookie_jar = HTTP::Cookies-&gt;new()
 $client-&gt;proxy('http://www.example.org/webservice',
    cookie_jar =&gt; $cookie_jar,
 );
    </pre> </dd>
</dl> <p>For example, if you wish to set the HTTP timeout for a SOAP::Lite client to 5 seconds, use the following code:</p>

<pre>  my $soap = SOAP::Lite
   -&gt;uri($uri)
   -&gt;proxy($proxyUrl, timeout =&gt; 5 );
</pre>
<p>See LWP::UserAgent.</p> <dl> 
<dt>endpoint(optional new endpoint address)</dt> 
<dd> <pre>    $client-&gt;endpoint('http://soap.xml.info/ newPoint')
    </pre> <p>It may be preferable to set a new endpoint without the additional work of examining the new address for protocol information and checking to ensure the support code is loaded and available. This method allows the caller to change the endpoint that the client is currently set to connect to, without reloading the relevant transport code. Note that the proxy method must have been called before this method is used.</p> </dd> 
<dt>service(service URL)</dt> 
<dd> <pre>    $client-&gt;service('http://svc.perl.org/Svc.wsdl');
    </pre> <p>&quot;SOAP::Lite&quot; offers some support for creating method stubs from service descriptions. At present, only WSDL support is in place. This method loads the specified WSDL schema and uses it as the basis for generating stubs.</p> </dd> 
<dt>outputxml(boolean)</dt> 
<dd> <pre>    $client-&gt;outputxml('true');
    </pre> <p>When set to a true value, the raw XML is returned by the call to a remote method.</p> <p>The default is to return a SOAP::SOM object (false).</p> </dd> 
<dt>autotype(boolean)</dt> 
<dd> <pre>    $client-&gt;autotype(0);
    </pre> <p>This method is a shortcut for:</p>  <pre>    $client-&gt;serializer-&gt;autotype(boolean);
    </pre> <p>By default, the serializer tries to automatically deduce types for the data being sent in a message. Setting a false value with this method disables the behavior.</p> </dd> 
<dt>readable(boolean)</dt> 
<dd> <pre>    $client-&gt;readable(1);
    </pre> <p>This method is a shortcut for:</p>  <pre>    $client-&gt;serializer-&gt;readable(boolean);
    </pre> <p>When this is used to set a true value for this property, the generated XML sent to the endpoint has extra characters (spaces and new lines) added in to make the XML itself more readable to human eyes (presumably for debugging). The default is to not send any additional characters.</p> </dd> 
<dt>headerattr(hash reference of attributes)</dt> 
<dd> <pre>    $obj-&gt;headerattr({ attr1 =&gt; 'value' });
    </pre> <p>Allows for the setting of arbitrary attributes on the header object. Keep in mind the requirement that <br/> any attributes not natively known to SOAP must be namespace-qualified. If using $session-&gt;call ($method, $callData, $callHeader), SOAP::Lite serializes information as</p>  <pre>  &lt;soap:Envelope&gt;
    &lt;soap:Header&gt;
      &lt;userId&gt;xxxxx&lt;/userId&gt;
      &lt;password&gt;yyyyy&lt;/password&gt;
    &lt;/soap:Header&gt;
    &lt;soap:Body&gt;
      &lt;myMethod xmlns=&quot;http://www.someuri.com&quot;&gt;
        &lt;foo /&gt;
      &lt;/myMethod&gt;
    &lt;/soap:Body&gt;
  &lt;/soap:Envelope&gt;
    </pre> <p>The attributes, given to headerattr are placed into the Header as</p>  <pre>    &lt;soap:Header attr1=&quot;value&quot;&gt;
    </pre> </dd> 
<dt>bodyattr(hash reference of attributes)</dt> 
<dd> <pre>    $obj-&gt;bodyattr({ attr1 =&gt; 'value' });
    </pre> <p>Allows for the setting of arbitrary attributes on the body object. Keep in mind the requirement that <br/> any attributes not natively known to SOAP must be namespace-qualified. See headerattr</p> </dd> 
<dt>default_ns($uri)</dt> 
<dd>Sets the default namespace for the request to the specified uri. This overrides any previous namespace declaration that may have been set using a previous call to &quot;ns()&quot; or &quot;default_ns()&quot;. Setting the default namespace causes elements to be serialized without a namespace prefix, like this:  <pre>  &lt;soap:Envelope&gt;
    &lt;soap:Body&gt;
      &lt;myMethod xmlns=&quot;http://www.someuri.com&quot;&gt;
        &lt;foo /&gt;
      &lt;/myMethod&gt;
    &lt;/soap:Body&gt;
  &lt;/soap:Envelope&gt;
    </pre> <p>Some .NET web services have been reported to require this XML namespace idiom.</p> </dd> 
<dt>ns($uri,$prefix=undef)</dt> 
<dd>Sets the namespace uri and optionally the namespace prefix for the request to the specified values. This overrides any previous namespace declaration that may have been set using a previous call to &quot;ns()&quot; or &quot;default_ns()&quot;. <p>If a prefix is not specified, one will be generated for you automatically. Setting the namespace causes elements to be serialized with a declared namespace prefix, like this:</p>  <pre>  &lt;soap:Envelope&gt;
    &lt;soap:Body&gt;
      &lt;my:myMethod xmlns:my=&quot;http://www.someuri.com&quot;&gt;
        &lt;my:foo /&gt;
      &lt;/my:myMethod&gt;
    &lt;/soap:Body&gt;
  &lt;/soap:Envelope&gt;
    </pre> </dd> 
<dt>use_prefix(boolean)</dt> 
<dd>Deprecated. Use the &quot;ns()&quot; and &quot;default_ns&quot; methods described above. <p>Shortcut for &quot;serializer-&gt;use_prefix()&quot;. This lets you turn on/off the use of a namespace prefix for the children of the /Envelope/Body element. Default is 'true'.</p> <p>When use_prefix is set to 'true', serialized XML will look like this:</p>  <pre>  &lt;SOAP-ENV:Envelope ...attributes skipped&gt;
    &lt;SOAP-ENV:Body&gt;
      &lt;namesp1:mymethod xmlns:namesp1=&quot;urn:MyURI&quot; /&gt;
    &lt;/SOAP-ENV:Body&gt;
  &lt;/SOAP-ENV:Envelope&gt;
    </pre> <p>When use_prefix is set to 'false', serialized XML will look like this:</p>  <pre>  &lt;SOAP-ENV:Envelope ...attributes skipped&gt;
    &lt;SOAP-ENV:Body&gt;
      &lt;mymethod xmlns=&quot;urn:MyURI&quot; /&gt;
    &lt;/SOAP-ENV:Body&gt;
  &lt;/SOAP-ENV:Envelope&gt;
    </pre> <p>Some .NET web services have been reported to require this XML namespace idiom.</p> </dd> 
<dt>soapversion(optional value)</dt> 
<dd> <pre>    $client-&gt;soapversion('1.2');
    </pre> <p>If no parameter is given, returns the current version of SOAP that is being used by the client object to encode requests. If a parameter is given, the method attempts to set that as the version of SOAP being used.</p> <p>The value should be either 1.1 or 1.2.</p> </dd> 
<dt>envprefix(QName)</dt> 
<dd> <pre>    $client-&gt;envprefix('env');
    </pre> <p>This method is a shortcut for:</p>  <pre>    $client-&gt;serializer-&gt;envprefix(QName);
    </pre> <p>Gets or sets the namespace prefix for the SOAP namespace. The default is SOAP.</p> <p>The prefix itself has no meaning, but applications may wish to chose one explicitly to denote different versions of SOAP or the like.</p> </dd> 
<dt>encprefix(QName)</dt> 
<dd> <pre>    $client-&gt;encprefix('enc');
    </pre> <p>This method is a shortcut for:</p>  <pre>    $client-&gt;serializer-&gt;encprefix(QName);
    </pre> <p>Gets or sets the namespace prefix for the encoding rules namespace. The default value is SOAP-ENC.</p> </dd>
</dl>
<p>While it may seem to be an unnecessary operation to set a value that isn't relevant to the message, such as the namespace labels for the envelope and encoding URNs, the ability to set these labels explicitly can prove to be a great aid in distinguishing and debugging messages on the server side of operations.</p>
<dl> 
<dt>encoding(encoding URN)</dt> 
<dd> <pre>    $client-&gt;encoding($soap_12_encoding_URN);
    </pre> <p>This method is a shortcut for:</p>  <pre>    $client-&gt;serializer-&gt;encoding(args);
    </pre> <p>Where the earlier method dealt with the label used for the attributes related to the SOAP encoding scheme, this method actually sets the URN to be specified as the encoding scheme for the message. The default is to specify the encoding for SOAP 1.1, so this is handy for applications that need to encode according to SOAP 1.2 rules.</p> </dd> 
<dt>typelookup</dt> 
<dd> <pre>    $client-&gt;typelookup;
    </pre> <p>This method is a shortcut for:</p>  <pre>    $client-&gt;serializer-&gt;typelookup;
    </pre> <p>Gives the application access to the type-lookup table from the serializer object. See the section on SOAP::Serializer.</p> </dd> 
<dt>uri(service specifier)</dt> 
<dd>Deprecated - the &quot;uri&quot; subroutine is deprecated in order to provide a more intuitive naming scheme for subroutines that set namespaces. In the future, you will be required to use either the &quot;ns()&quot; or &quot;default_ns()&quot; subroutines instead of &quot;uri()&quot;.  <pre>    $client-&gt;uri($service_uri);
    </pre> <p>This method is a shortcut for:</p>  <pre>    $client-&gt;serializer-&gt;uri(service);
    </pre> <p>The URI associated with this accessor on a client object is the service-specifier for the request, often encoded for HTTP-based requests as the SOAPAction header. While the names may seem confusing, this method doesn't specify the endpoint itself. In most circumstances, the &quot;uri&quot; refers to the namespace used for the request.</p> <p>Often times, the value may look like a valid URL. Despite this, it doesn't have to point to an existing resource (and often doesn't). This method sets and retrieves this value from the object. Note that no transport code is triggered by this because it has no direct effect on the transport of the object.</p> </dd> 
<dt>multirefinplace(boolean)</dt> 
<dd> <pre>    $client-&gt;multirefinplace(1);
    </pre> <p>This method is a shortcut for:</p>  <pre>    $client-&gt;serializer-&gt;multirefinplace(boolean);
    </pre> <p>Controls how the serializer handles values that have multiple references to them. Recall from previous SOAP chapters that a value may be tagged with an identifier, then referred to in several places. When this is the case for a value, the serializer defaults to putting the data element towards the top of the message, right after the opening tag of the method-specification. It is serialized as a standalone entity with an ID that is then referenced at the relevant places later on. If this method is used to set a true value, the behavior is different. When the multirefinplace attribute is true, the data is serialized at the first place that references it, rather than as a separate element higher up in the body. This is more compact but may be harder to read or trace in a debugging environment.</p> </dd> 
<dt>parts( ARRAY )</dt> 
<dd>Used to specify an array of MIME::Entity's to be attached to the transmitted SOAP message. Attachments that are returned in a response can be accessed by &quot;SOAP::SOM::parts()&quot;.</dd> 
<dt>self</dt> 
<dd> <pre>    $ref = SOAP::Lite-&gt;self;
    </pre> <p>Returns an object reference to the default global object the &quot;SOAP::Lite&quot; package maintains. This is the object that processes many of the arguments when provided on the use line.</p> </dd>
</dl>
<p>The following method isn't an accessor style of method but neither does it fit with the group that immediately follows it:</p>
<dl> 
<dt>call(arguments)</dt> 
<dd> <pre>    $client-&gt;call($method =&gt; @arguments);
    </pre> <p>As has been illustrated in previous chapters, the &quot;SOAP::Lite&quot; client objects can manage remote calls with auto-dispatching using some of Perl's more elaborate features. call is used when the application wants a greater degree of control over the details of the call itself. The method may be built up from a SOAP::Data object, so as to allow full control over the namespace associated with the tag, as well as other attributes like encoding. This is also important for calling methods that contain characters not allowable in Perl function names, such as A.B.C.</p> </dd>
</dl>
<p>The next four methods used in the &quot;SOAP::Lite&quot; class are geared towards handling the types of events than can occur during the message lifecycle. Each of these sets up a callback for the event in question:</p>
<dl> 
<dt>on_action(callback)</dt> 
<dd> <pre>    $client-&gt;on_action(sub { qq(&quot;$_[0]&quot;) });
    </pre> <p>Triggered when the transport object sets up the SOAPAction header for an HTTP-based call. The default is to set the header to the string, uri#method, in which URI is the value set by the uri method described earlier, and method is the name of the method being called. When called, the routine referenced (or the closure, if specified as in the example) is given two arguments, uri and method, in that order.</p> <p>.NET web services usually expect &quot;/&quot; as separator for &quot;uri&quot; and &quot;method&quot;. To change SOAP::Lite's behaviour to use uri/method as SOAPAction header, use the following code:</p>  <pre>    $client-&gt;on_action( sub { join '/', @_ } );
    </pre> </dd> 
<dt>on_fault(callback)</dt> 
<dd> <pre>    $client-&gt;on_fault(sub { popup_dialog($_[1]) });
    </pre> <p>Triggered when a method call results in a fault response from the server. When it is called, the argument list is first the client object itself, followed by the object that encapsulates the fault. In the example, the fault object is passed (without the client object) to a hypothetical GUI function that presents an error dialog with the text of fault extracted from the object (which is covered shortly under the SOAP::SOM methods).</p> </dd> 
<dt>on_nonserialized(callback)</dt> 
<dd> <pre>    $client-&gt;on_nonserialized(sub { die &quot;$_[0]?!?&quot; });
    </pre> <p>Occasionally, the serializer may be given data it can't turn into SOAP-savvy XML; for example, if a program bug results in a code reference or something similar being passed in as a parameter to method call. When that happens, this callback is activated, with one argument. That argument is the data item that could not be understood. It will be the only argument. If the routine returns, the return value is pasted into the message as the serialization. Generally, an error is in order, and this callback allows for control over signaling that error.</p> </dd> 
<dt>on_debug(callback)</dt> 
<dd> <pre>    $client-&gt;on_debug(sub { print @_ });
    </pre> <p>Deprecated. Use the global +debug and +trace facilities described in SOAP::Trace</p> <p>Note that this method will not work as expected: Instead of affecting the debugging behaviour of the object called on, it will globally affect the debugging behaviour for all objects of that class.</p> </dd>
</dl> <h2>WRITING A SOAP CLIENT</h2>
<p>This chapter guides you to writing a SOAP client by example.</p>
<p>The SOAP service to be accessed is a simple variation of the well-known hello world program. It accepts two parameters, a name and a given name, and returns &quot;Hello $given_name $name&quot;.</p>
<p>We will use &quot;Martin Kutter&quot; as the name for the call, so all variants will print the following message on success:</p>

<pre> Hello Martin Kutter!
</pre> <h3>SOAP message styles</h3>
<p>There are three common (and one less common) variants of SOAP messages.</p>
<p>These address the message style (positional parameters vs. specified message documents) and encoding (as-is vs. typed).</p>
<p>The different message styles are:</p>
<ul> <li>rpc/encoded <p>Typed, positional parameters. Widely used in scripting languages. The type of the arguments is included in the message. Arrays and the like may be encoded using SOAP encoding rules (or others).</p> </li> <li>rpc/literal <p>As-is, positional parameters. The type of arguments is defined by some pre-exchanged interface definition.</p> </li> <li>document/encoded <p>Specified message with typed elements. Rarely used.</p> </li> <li>document/literal <p>Specified message with as-is elements. The message specification and element types are defined by some pre-exchanged interface definition.</p> </li>
</ul>
<p>As of 2008, document/literal has become the predominant SOAP message variant. rpc/literal and rpc/encoded are still in use, mainly with scripting languages, while document/encoded is hardly used at all.</p>
<p>You will see clients for the rpc/encoded and document/literal SOAP variants in this section.</p> <h3>Example implementations</h3>
<p><i>RPC/ENCODED</i></p>
<p>Rpc/encoded is most popular with scripting languages like perl, php and python without the use of a WSDL. Usual method descriptions look like this:</p>

<pre> Method: sayHello(string, string)
 Parameters:
    name: string
    givenName: string
</pre>
<p>Such a description usually means that you can call a method named &quot;sayHello&quot; with two positional parameters, &quot;name&quot; and &quot;givenName&quot;, which both are strings.</p>
<p>The message corresponding to this description looks somewhat like this:</p>

<pre> &lt;sayHello xmlns=&quot;urn:HelloWorld&quot;&gt;
   &lt;s-gensym01 xsi:type=&quot;xsd:string&quot;&gt;Kutter&lt;/s-gensym01&gt;
   &lt;s-gensym02 xsi:type=&quot;xsd:string&quot;&gt;Martin&lt;/s-gensym02&gt;
 &lt;/sayHello&gt;
</pre>
<p>Any XML tag names may be used instead of the &quot;s-gensym01&quot; stuff - parameters are positional, the tag names have no meaning.</p>
<p>A client producing such a call is implemented like this:</p>

<pre> use SOAP::Lite;
 my $soap = SOAP::Lite-&gt;new( proxy =&gt; 'http://localhost:81/soap-wsdl-test/helloworld.pl');
 $soap-&gt;default_ns('urn:HelloWorld');
 my $som = $soap-&gt;call('sayHello', 'Kutter', 'Martin');
 die $som-&gt;faultstring if ($som-&gt;fault);
 print $som-&gt;result, &quot;\n&quot;;
</pre>
<p>You can of course use a one-liner, too...</p>
<p>Sometimes, rpc/encoded interfaces are described with WSDL definitions. A WSDL accepting &quot;named&quot; parameters with rpc/encoded looks like this:</p>

<pre> &lt;definitions xmlns:soap=&quot;http://schemas.xmlsoap.org/wsdl/soap/&quot;
   xmlns:s=&quot;http://www.w3.org/2001/XMLSchema&quot;
   xmlns:s0=&quot;urn:HelloWorld&quot;
   targetNamespace=&quot;urn:HelloWorld&quot;
   xmlns=&quot;http://schemas.xmlsoap.org/wsdl/&quot;&gt;
   &lt;types&gt;
     &lt;s:schema targetNamespace=&quot;urn:HelloWorld&quot;&gt;
     &lt;/s:schema&gt;
   &lt;/types&gt;
   &lt;message name=&quot;sayHello&quot;&gt;
     &lt;part name=&quot;name&quot; type=&quot;s:string&quot; /&gt;
     &lt;part name=&quot;givenName&quot; type=&quot;s:string&quot; /&gt;
   &lt;/message&gt;
   &lt;message name=&quot;sayHelloResponse&quot;&gt;
     &lt;part name=&quot;sayHelloResult&quot; type=&quot;s:string&quot; /&gt;
   &lt;/message&gt;
   &lt;portType name=&quot;Service1Soap&quot;&gt;
     &lt;operation name=&quot;sayHello&quot;&gt;
       &lt;input message=&quot;s0:sayHello&quot; /&gt;
       &lt;output message=&quot;s0:sayHelloResponse&quot; /&gt;
     &lt;/operation&gt;
   &lt;/portType&gt;
   &lt;binding name=&quot;Service1Soap&quot; type=&quot;s0:Service1Soap&quot;&gt;
     &lt;soap:binding transport=&quot;http://schemas.xmlsoap.org/soap/http&quot;
         style=&quot;rpc&quot; /&gt;
     &lt;operation name=&quot;sayHello&quot;&gt;
       &lt;soap:operation soapAction=&quot;urn:HelloWorld#sayHello&quot;/&gt;
       &lt;input&gt;
         &lt;soap:body use=&quot;encoded&quot;
           encodingStyle=&quot;http://schemas.xmlsoap.org/soap/encoding/&quot;/&gt;
       &lt;/input&gt;
       &lt;output&gt;
         &lt;soap:body use=&quot;encoded&quot;
           encodingStyle=&quot;http://schemas.xmlsoap.org/soap/encoding/&quot;/&gt;
       &lt;/output&gt;
     &lt;/operation&gt;
   &lt;/binding&gt;
   &lt;service name=&quot;HelloWorld&quot;&gt;
     &lt;port name=&quot;HelloWorldSoap&quot; binding=&quot;s0:Service1Soap&quot;&gt;
       &lt;soap:address location=&quot;http://localhost:81/soap-wsdl-test/helloworld.pl&quot; /&gt;
     &lt;/port&gt;
   &lt;/service&gt;
 &lt;/definitions&gt;
</pre>
<p>The message corresponding to this schema looks like this:</p>

<pre> &lt;sayHello xmlns=&quot;urn:HelloWorld&quot;&gt;
   &lt;name xsi:type=&quot;xsd:string&quot;&gt;Kutter&lt;/name&gt;
   &lt;givenName xsi:type=&quot;xsd:string&quot;&gt;Martin&lt;/givenName&gt;
 &lt;/sayHello&gt;
</pre>
<p>A web service client using this schema looks like this:</p>

<pre> use SOAP::Lite;
 my $soap = SOAP::Lite-&gt;service(&quot;file:say_hello_rpcenc.wsdl&quot;);
 eval { my $result = $soap-&gt;sayHello('Kutter', 'Martin'); };
 if ($@) {
     die $@;
 }
 print $som-&gt;result();
</pre>
<p>You may of course also use the following one-liner:</p>

<pre> perl -MSOAP::Lite -e 'print SOAP::Lite-&gt;service(&quot;file:say_hello_rpcenc.wsdl&quot;)\
   -&gt;sayHello('Kutter', 'Martin'), &quot;\n&quot;;'
</pre>
<p>A web service client (without a service description) looks like this.</p>

<pre> use SOAP::Lite;
 my $soap = SOAP::Lite-&gt;new( proxy =&gt; 'http://localhost:81/soap-wsdl-test/helloworld.pl');
 $soap-&gt;default_ns('urn:HelloWorld');
 my $som = $soap-&gt;call('sayHello',
    SOAP::Data-&gt;name('name')-&gt;value('Kutter'),
    SOAP::Data-&gt;name('givenName')-&gt;value('Martin')
 );
 die $som-&gt;faultstring if ($som-&gt;fault);
 print $som-&gt;result, &quot;\n&quot;;
</pre>
<p><i>RPC/LITERAL</i></p>
<p>SOAP web services using the document/literal message encoding are usually described by some Web Service Definition. Our web service has the following WSDL description:</p>

<pre> &lt;definitions xmlns:soap=&quot;http://schemas.xmlsoap.org/wsdl/soap/&quot;
   xmlns:s=&quot;http://www.w3.org/2001/XMLSchema&quot;
   xmlns:s0=&quot;urn:HelloWorld&quot;
   targetNamespace=&quot;urn:HelloWorld&quot;
   xmlns=&quot;http://schemas.xmlsoap.org/wsdl/&quot;&gt;
   &lt;types&gt;
     &lt;s:schema targetNamespace=&quot;urn:HelloWorld&quot;&gt;
       &lt;s:complexType name=&quot;sayHello&quot;&gt;
         &lt;s:sequence&gt;
           &lt;s:element minOccurs=&quot;0&quot; maxOccurs=&quot;1&quot; name=&quot;name&quot;
              type=&quot;s:string&quot; /&gt;
           &lt;s:element minOccurs=&quot;0&quot; maxOccurs=&quot;1&quot; name=&quot;givenName&quot;
              type=&quot;s:string&quot; nillable=&quot;1&quot; /&gt;
         &lt;/s:sequence&gt;
       &lt;/s:complexType&gt;
       &lt;s:complexType name=&quot;sayHelloResponse&quot;&gt;
         &lt;s:sequence&gt;
           &lt;s:element minOccurs=&quot;0&quot; maxOccurs=&quot;1&quot; name=&quot;sayHelloResult&quot;
              type=&quot;s:string&quot; /&gt;
         &lt;/s:sequence&gt;
       &lt;/s:complexType&gt;
     &lt;/s:schema&gt;
   &lt;/types&gt;
   &lt;message name=&quot;sayHello&quot;&gt;
     &lt;part name=&quot;parameters&quot; type=&quot;s0:sayHello&quot; /&gt;
   &lt;/message&gt;
   &lt;message name=&quot;sayHelloResponse&quot;&gt;
     &lt;part name=&quot;parameters&quot; type=&quot;s0:sayHelloResponse&quot; /&gt;
   &lt;/message&gt;
   &lt;portType name=&quot;Service1Soap&quot;&gt;
     &lt;operation name=&quot;sayHello&quot;&gt;
       &lt;input message=&quot;s0:sayHello&quot; /&gt;
       &lt;output message=&quot;s0:sayHelloResponse&quot; /&gt;
     &lt;/operation&gt;
   &lt;/portType&gt;
   &lt;binding name=&quot;Service1Soap&quot; type=&quot;s0:Service1Soap&quot;&gt;
     &lt;soap:binding transport=&quot;http://schemas.xmlsoap.org/soap/http&quot;
         style=&quot;rpc&quot; /&gt;
     &lt;operation name=&quot;sayHello&quot;&gt;
       &lt;soap:operation soapAction=&quot;urn:HelloWorld#sayHello&quot;/&gt;
       &lt;input&gt;
         &lt;soap:body use=&quot;literal&quot; namespace=&quot;urn:HelloWorld&quot;/&gt;
       &lt;/input&gt;
       &lt;output&gt;
         &lt;soap:body use=&quot;literal&quot; namespace=&quot;urn:HelloWorld&quot;/&gt;
       &lt;/output&gt;
     &lt;/operation&gt;
   &lt;/binding&gt;
   &lt;service name=&quot;HelloWorld&quot;&gt;
     &lt;port name=&quot;HelloWorldSoap&quot; binding=&quot;s0:Service1Soap&quot;&gt;
       &lt;soap:address location=&quot;http://localhost:80//helloworld.pl&quot; /&gt;
     &lt;/port&gt;
   &lt;/service&gt;
  &lt;/definitions&gt;
</pre>
<p>The XML message (inside the SOAP Envelope) look like this:</p>

<pre> &lt;ns0:sayHello xmlns:ns0=&quot;urn:HelloWorld&quot;&gt;
    &lt;parameters&gt;
      &lt;name&gt;Kutter&lt;/name&gt;
      &lt;givenName&gt;Martin&lt;/givenName&gt;
    &lt;/parameters&gt;
 &lt;/ns0:sayHello&gt;
 &lt;sayHelloResponse xmlns:ns0=&quot;urn:HelloWorld&quot;&gt;
    &lt;parameters&gt;
        &lt;sayHelloResult&gt;Hello Martin Kutter!&lt;/sayHelloResult&gt;
    &lt;/parameters&gt;
 &lt;/sayHelloResponse&gt;
</pre>
<p>This is the SOAP::Lite implementation for the web service client:</p>

<pre> use SOAP::Lite +trace;
 my $soap = SOAP::Lite-&gt;new( proxy =&gt; 'http://localhost:80/helloworld.pl');
 $soap-&gt;on_action( sub { &quot;urn:HelloWorld#sayHello&quot; });
 $soap-&gt;autotype(0)-&gt;readable(1);
 $soap-&gt;default_ns('urn:HelloWorld');
 my $som = $soap-&gt;call('sayHello', SOAP::Data-&gt;name('parameters')-&gt;value(
    \SOAP::Data-&gt;value([
        SOAP::Data-&gt;name('name')-&gt;value( 'Kutter' ),
        SOAP::Data-&gt;name('givenName')-&gt;value('Martin'),
    ]))
);
 die $som-&gt;fault-&gt;{ faultstring } if ($som-&gt;fault);
 print $som-&gt;result, &quot;\n&quot;;
</pre>
<p><i>DOCUMENT/LITERAL</i></p>
<p>SOAP web services using the document/literal message encoding are usually described by some Web Service Definition. Our web service has the following WSDL description:</p>

<pre> &lt;definitions xmlns:soap=&quot;http://schemas.xmlsoap.org/wsdl/soap/&quot;
    xmlns:s=&quot;http://www.w3.org/2001/XMLSchema&quot;
    xmlns:s0=&quot;urn:HelloWorld&quot;
    targetNamespace=&quot;urn:HelloWorld&quot;
    xmlns=&quot;http://schemas.xmlsoap.org/wsdl/&quot;&gt;
   &lt;types&gt;
     &lt;s:schema targetNamespace=&quot;urn:HelloWorld&quot;&gt;
       &lt;s:element name=&quot;sayHello&quot;&gt;
         &lt;s:complexType&gt;
           &lt;s:sequence&gt;
              &lt;s:element minOccurs=&quot;0&quot; maxOccurs=&quot;1&quot; name=&quot;name&quot; type=&quot;s:string&quot; /&gt;
               &lt;s:element minOccurs=&quot;0&quot; maxOccurs=&quot;1&quot; name=&quot;givenName&quot; type=&quot;s:string&quot; nillable=&quot;1&quot; /&gt;
           &lt;/s:sequence&gt;
          &lt;/s:complexType&gt;
        &lt;/s:element&gt;
        &lt;s:element name=&quot;sayHelloResponse&quot;&gt;
          &lt;s:complexType&gt;
            &lt;s:sequence&gt;
              &lt;s:element minOccurs=&quot;0&quot; maxOccurs=&quot;1&quot; name=&quot;sayHelloResult&quot; type=&quot;s:string&quot; /&gt;
            &lt;/s:sequence&gt;
        &lt;/s:complexType&gt;
      &lt;/s:element&gt;
    &lt;/types&gt;
    &lt;message name=&quot;sayHelloSoapIn&quot;&gt;
      &lt;part name=&quot;parameters&quot; element=&quot;s0:sayHello&quot; /&gt;
    &lt;/message&gt;
    &lt;message name=&quot;sayHelloSoapOut&quot;&gt;
      &lt;part name=&quot;parameters&quot; element=&quot;s0:sayHelloResponse&quot; /&gt;
    &lt;/message&gt;
    &lt;portType name=&quot;Service1Soap&quot;&gt;
      &lt;operation name=&quot;sayHello&quot;&gt;
        &lt;input message=&quot;s0:sayHelloSoapIn&quot; /&gt;
        &lt;output message=&quot;s0:sayHelloSoapOut&quot; /&gt;
      &lt;/operation&gt;
    &lt;/portType&gt;
    &lt;binding name=&quot;Service1Soap&quot; type=&quot;s0:Service1Soap&quot;&gt;
      &lt;soap:binding transport=&quot;http://schemas.xmlsoap.org/soap/http&quot;
          style=&quot;document&quot; /&gt;
      &lt;operation name=&quot;sayHello&quot;&gt;
        &lt;soap:operation soapAction=&quot;urn:HelloWorld#sayHello&quot;/&gt;
        &lt;input&gt;
          &lt;soap:body use=&quot;literal&quot; /&gt;
        &lt;/input&gt;
        &lt;output&gt;
          &lt;soap:body use=&quot;literal&quot; /&gt;
        &lt;/output&gt;
      &lt;/operation&gt;
    &lt;/binding&gt;
    &lt;service name=&quot;HelloWorld&quot;&gt;
      &lt;port name=&quot;HelloWorldSoap&quot; binding=&quot;s0:Service1Soap&quot;&gt;
        &lt;soap:address location=&quot;http://localhost:80//helloworld.pl&quot; /&gt;
      &lt;/port&gt;
    &lt;/service&gt;
 &lt;/definitions&gt;
</pre>
<p>The XML message (inside the SOAP Envelope) look like this:</p>

<pre> &lt;sayHello xmlns=&quot;urn:HelloWorld&quot;&gt;
   &lt;name&gt;Kutter&lt;/name&gt;
   &lt;givenName&gt;Martin&lt;/givenName&gt;
 &lt;/sayHello&gt;
 &lt;sayHelloResponse&gt;
   &lt;sayHelloResult&gt;Hello Martin Kutter!&lt;/sayHelloResult&gt;
 &lt;/sayHelloResponse&gt;
</pre>
<p>You can call this web service with the following client code:</p>

<pre> use SOAP::Lite;
 my $soap = SOAP::Lite-&gt;new( proxy =&gt; 'http://localhost:80/helloworld.pl');
 $soap-&gt;on_action( sub { &quot;urn:HelloWorld#sayHello&quot; });
 $soap-&gt;autotype(0);
 $soap-&gt;default_ns('urn:HelloWorld');
 my $som = $soap-&gt;call(&quot;sayHello&quot;,
    SOAP::Data-&gt;name('name')-&gt;value( 'Kutter' ),
    SOAP::Data-&gt;name('givenName')-&gt;value('Martin'),
);
 die $som-&gt;fault-&gt;{ faultstring } if ($som-&gt;fault);
 print $som-&gt;result, &quot;\n&quot;;
</pre> <h3>Differences between the implementations</h3>
<p>You may have noticed that there's little difference between the rpc/encoded, rpc/literal and the document/literal example's implementation. In fact, from SOAP::Lite's point of view, the only differences between rpc/literal and document/literal that parameters are always named.</p>
<p>In our example, the rpc/encoded variant already used named parameters (by using two messages), so there's no difference at all.</p>
<p>You may have noticed the somewhat strange idiom for passing a list of named parameters in the rpc/literal example:</p>

<pre> my $som = $soap-&gt;call('sayHello', SOAP::Data-&gt;name('parameters')-&gt;value(
    \SOAP::Data-&gt;value([
        SOAP::Data-&gt;name('name')-&gt;value( 'Kutter' ),
        SOAP::Data-&gt;name('givenName')-&gt;value('Martin'),
    ]))
 );
</pre>
<p>While SOAP::Data provides full control over the XML generated, passing hash-like structures require additional coding.</p> <h2>WRITING A SOAP SERVER</h2>
<p>See SOAP::Server, or SOAP::Transport.</p> <h2>FEATURES</h2> <h3>ATTACHMENTS</h3>
<p>&quot;SOAP::Lite&quot; features support for the SOAP with Attachments specification. Currently, SOAP::Lite only supports MIME based attachments. DIME based attachments are yet to be fully functional.</p>
<p><i>EXAMPLES</i></p>
<p>Client sending an attachment</p>
<p>&quot;SOAP::Lite&quot; clients can specify attachments to be sent along with a request by using the &quot;SOAP::Lite::parts()&quot; method, which takes as an argument an ARRAY of &quot;MIME::Entity&quot;'s.</p>

<pre>  use SOAP::Lite;
  use MIME::Entity;
  my $ent = build MIME::Entity
    Type        =&gt; &quot;image/gif&quot;,
    Encoding    =&gt; &quot;base64&quot;,
    Path        =&gt; &quot;somefile.gif&quot;,
    Filename    =&gt; &quot;saveme.gif&quot;,
    Disposition =&gt; &quot;attachment&quot;;
  my $som = SOAP::Lite
    -&gt;uri($SOME_NAMESPACE)
    -&gt;parts([ $ent ])
    -&gt;proxy($SOME_HOST)
    -&gt;some_method(SOAP::Data-&gt;name(&quot;foo&quot; =&gt; &quot;bar&quot;));
</pre>
<p>Client retrieving an attachment</p>
<p>A client accessing attachments that were returned in a response by using the &quot;SOAP::SOM::parts()&quot; accessor.</p>

<pre>  use SOAP::Lite;
  use MIME::Entity;
  my $soap = SOAP::Lite
    -&gt;uri($NS)
    -&gt;proxy($HOST);
  my $som = $soap-&gt;foo();
  foreach my $part (${$som-&gt;parts}) {
    print $part-&gt;stringify;
  }
</pre>
<p>Server receiving an attachment</p>
<p>Servers, like clients, use the SOAP::SOM module to access attachments transmitted to it.</p>

<pre>  package Attachment;
  use SOAP::Lite;
  use MIME::Entity;
  use strict;
  use vars qw(@ISA);
  @ISA = qw(SOAP::Server::Parameters);
  sub someMethod {
    my $self = shift;
    my $envelope = pop;
    foreach my $part (@{$envelope-&gt;parts}) {
      print &quot;AttachmentService: attachment found! (&quot;.ref($part).&quot;)\n&quot;;
    }
    # do something
  }
</pre>
<p>Server responding with an attachment</p>
<p>Servers wishing to return an attachment to the calling client need only return &quot;MIME::Entity&quot; objects along with SOAP::Data elements, or any other data intended for the response.</p>

<pre>  package Attachment;
  use SOAP::Lite;
  use MIME::Entity;
  use strict;
  use vars qw(@ISA);
  @ISA = qw(SOAP::Server::Parameters);
  sub someMethod {
    my $self = shift;
    my $envelope = pop;
    my $ent = build MIME::Entity
    'Id'          =&gt; &quot;&lt;1234&gt;&quot;,
    'Type'        =&gt; &quot;text/xml&quot;,
    'Path'        =&gt; &quot;some.xml&quot;,
    'Filename'    =&gt; &quot;some.xml&quot;,
    'Disposition' =&gt; &quot;attachment&quot;;
    return SOAP::Data-&gt;name(&quot;foo&quot; =&gt; &quot;blah blah blah&quot;),$ent;
  }
</pre> <h3>DEFAULT SETTINGS</h3>
<p>Though this feature looks similar to autodispatch they have (almost) nothing in common. This capability allows you specify default settings so that all objects created after that will be initialized with the proper default settings.</p>
<p>If you wish to provide common &quot;proxy()&quot; or &quot;uri()&quot; settings for all &quot;SOAP::Lite&quot; objects in your application you may do:</p>

<pre>  use SOAP::Lite
    proxy =&gt; 'http://localhost/cgi-bin/soap.cgi',
    uri =&gt; 'http://my.own.com/My/Examples';
  my $soap1 = new SOAP::Lite; # will get the same proxy()/uri() as above
  print $soap1-&gt;getStateName(1)-&gt;result;
  my $soap2 = SOAP::Lite-&gt;new; # same thing as above
  print $soap2-&gt;getStateName(2)-&gt;result;
  # or you may override any settings you want
  my $soap3 = SOAP::Lite-&gt;proxy('http://localhost/');
  print $soap3-&gt;getStateName(1)-&gt;result;
</pre>
<p><b>Any</b> &quot;SOAP::Lite&quot; properties can be propagated this way. Changes in object copies will not affect global settings and you may still change global settings with &quot;SOAP::Lite-&gt;self&quot; call which returns reference to global object. Provided parameter will update this object and you can even set it to &quot;undef&quot;:</p>

<pre>  SOAP::Lite-&gt;self(undef);
</pre>
<p>The &quot;use SOAP::Lite&quot; syntax also lets you specify default event handlers for your code. If you have different SOAP objects and want to share the same &quot;on_action()&quot; (or &quot;on_fault()&quot; for that matter) handler. You can specify &quot;on_action()&quot; during initialization for every object, but you may also do:</p>

<pre>  use SOAP::Lite
    on_action =&gt; sub {sprintf '%s#%s', @_};
</pre>
<p>and this handler will be the default handler for all your SOAP objects. You can override it if you specify a handler for a particular object. See <i>t/*.t</i> for example of <b>on_fault()</b> handler.</p>
<p>Be warned, that since &quot;use ...&quot; is executed at compile time <b>all</b> &quot;use&quot; statements will be executed <b>before</b> script execution that can make unexpected results. Consider code:</p>

<pre>  use SOAP::Lite proxy =&gt; 'http://localhost/';
  print SOAP::Lite-&gt;getStateName(1)-&gt;result;
  use SOAP::Lite proxy =&gt; 'http://localhost/cgi-bin/soap.cgi';
  print SOAP::Lite-&gt;getStateName(1)-&gt;result;
</pre>
<p><b>Both</b> SOAP calls will go to 'http://localhost/cgi-bin/soap.cgi'. If you want to execute &quot;use&quot; at run-time, put it in &quot;eval&quot;:</p>

<pre>  eval &quot;use SOAP::Lite proxy =&gt; 'http://localhost/cgi-bin/soap.cgi'; 1&quot; or die;
</pre>
<p>Or alternatively,</p>

<pre>  SOAP::Lite-&gt;self-&gt;proxy('http://localhost/cgi-bin/soap.cgi');
</pre> <h3>SETTING MAXIMUM MESSAGE SIZE</h3>
<p>One feature of &quot;SOAP::Lite&quot; is the ability to control the maximum size of a message a SOAP::Lite server will be allowed to process. To control this feature simply define $SOAP::Constants::MAX_CONTENT_SIZE in your code like so:</p>

<pre>  use SOAP::Transport::HTTP;
  use MIME::Entity;
  $SOAP::Constants::MAX_CONTENT_SIZE = 10000;
  SOAP::Transport::HTTP::CGI
    -&gt;dispatch_to('TemperatureService')
    -&gt;handle;
</pre> <h3>IN/OUT, OUT PARAMETERS AND AUTOBINDING</h3>
<p>&quot;SOAP::Lite&quot; gives you access to all parameters (both in/out and out) and also does some additional work for you. Lets consider following example:</p>

<pre>  &lt;mehodResponse&gt;
    &lt;res1&gt;name1&lt;/res1&gt;
    &lt;res2&gt;name2&lt;/res2&gt;
    &lt;res3&gt;name3&lt;/res3&gt;
  &lt;/mehodResponse&gt;
</pre>
<p>In that case:</p>

<pre>  $result = $r-&gt;result; # gives you 'name1'
  $paramout1 = $r-&gt;paramsout;      # gives you 'name2', because of scalar context
  $paramout1 = ($r-&gt;paramsout)[0]; # gives you 'name2' also
  $paramout2 = ($r-&gt;paramsout)[1]; # gives you 'name3'
</pre>
<p>or</p>

<pre>  @paramsout = $r-&gt;paramsout; # gives you ARRAY of out parameters
  $paramout1 = $paramsout[0]; # gives you 'res2', same as ($r-&gt;paramsout)[0]
  $paramout2 = $paramsout[1]; # gives you 'res3', same as ($r-&gt;paramsout)[1]
</pre>
<p>Generally, if server returns &quot;return (1,2,3)&quot; you will get 1 as the result and 2 and 3 as out parameters.</p>
<p>If the server returns &quot;return [1,2,3]&quot; you will get an ARRAY reference from &quot;result()&quot; and &quot;undef&quot; from &quot;paramsout()&quot;.</p>
<p>Results can be arbitrary complex: they can be an array references, they can be objects, they can be anything and still be returned by &quot;result()&quot; . If only one parameter is returned, &quot;paramsout()&quot; will return &quot;undef&quot;.</p>
<p>Furthermore, if you have in your output parameters a parameter with the same signature (name+type) as in the input parameters this parameter will be mapped into your input automatically. For example:</p>
<p><b>Server Code</b>:</p>

<pre>  sub mymethod {
    shift; # object/class reference
    my $param1 = shift;
    my $param2 = SOAP::Data-&gt;name('myparam' =&gt; shift() * 2);
    return $param1, $param2;
  }
</pre>
<p><b>Client Code</b>:</p>

<pre>  $a = 10;
  $b = SOAP::Data-&gt;name('myparam' =&gt; 12);
  $result = $soap-&gt;mymethod($a, $b);
</pre>
<p>After that, &quot;$result == 10 and $b-&gt;value == 24&quot;! Magic? Sort of.</p>
<p>Autobinding gives it to you. That will work with objects also with one difference: you do not need to worry about the name and the type of object parameter. Consider the &quot;PingPong&quot; example (<i>examples/My/PingPong.pm</i> and <i>examples/pingpong.pl</i>):</p>
<p><b>Server Code</b>:</p>

<pre>  package My::PingPong;
  sub new {
    my $self = shift;
    my $class = ref($self) || $self;
    bless {_num=&gt;shift} =&gt; $class;
  }
  sub next {
    my $self = shift;
    $self-&gt;{_num}++;
  }
</pre>
<p><b>Client Code</b>:</p>

<pre>  use SOAP::Lite +autodispatch =&gt;
    uri =&gt; 'urn:',
    proxy =&gt; 'http://localhost/';
  my $p = My::PingPong-&gt;new(10); # $p-&gt;{_num} is 10 now, real object returned
  print $p-&gt;next, &quot;\n&quot;;          # $p-&gt;{_num} is 11 now!, object autobinded
</pre> <h3>STATIC AND DYNAMIC SERVICE DEPLOYMENT</h3>
<p>Let us scrutinize the deployment process. When designing your SOAP server you can consider two kind of deployment: <b>static</b> and <b>dynamic</b>. For both, static and dynamic, you should specify &quot;MODULE&quot;, &quot;MODULE::method&quot;, &quot;method&quot; or &quot;PATH/&quot; when creating &quot;use&quot;ing the SOAP::Lite module. The difference between static and dynamic deployment is that in case of 'dynamic', any module which is not present will be loaded on demand. See the &quot;SECURITY&quot; section for detailed description.</p>
<p>When statically deploying a SOAP Server, you need to know all modules handling SOAP requests before.</p>
<p>Dynamic deployment allows extending your SOAP Server's interface by just installing another module into the dispatch_to path (see below).</p>
<p><i>STATIC DEPLOYMENT EXAMPLE</i></p>

<pre>  use SOAP::Transport::HTTP;
  use My::Examples;           # module is preloaded
  SOAP::Transport::HTTP::CGI
     # deployed module should be present here or client will get
     # 'access denied'
    -&gt; dispatch_to('My::Examples')
    -&gt; handle;
</pre>
<p>For static deployment you should specify the MODULE name directly.</p>
<p>You should also use static binding when you have several different classes in one file and want to make them available for SOAP calls.</p>
<p><i>DYNAMIC DEPLOYMENT EXAMPLE</i></p>

<pre>  use SOAP::Transport::HTTP;
  # name is unknown, module will be loaded on demand
  SOAP::Transport::HTTP::CGI
    # deployed module should be present here or client will get 'access denied'
    -&gt; dispatch_to('/Your/Path/To/Deployed/Modules', 'My::Examples')
    -&gt; handle;
</pre>
<p>For dynamic deployment you can specify the name either directly (in that case it will be &quot;require&quot;d without any restriction) or indirectly, with a PATH. In that case, the ONLY path that will be available will be the PATH given to the <b>dispatch_to()</b> method). For information how to handle this situation see &quot;SECURITY&quot; section.</p>
<p><i>SUMMARY</i></p>

<pre>  dispatch_to(
    # dynamic dispatch that allows access to ALL modules in specified directory
    PATH/TO/MODULES
    # 1. specifies directory
    # -- AND --
    # 2. gives access to ALL modules in this directory without limits
    # static dispatch that allows access to ALL methods in particular MODULE
    MODULE
    #  1. gives access to particular module (all available methods)
    #  PREREQUISITES:
    #    module should be loaded manually (for example with 'use ...')
    #    -- OR --
    #    you can still specify it in PATH/TO/MODULES
    # static dispatch that allows access to particular method ONLY
    MODULE::method
    # same as MODULE, but gives access to ONLY particular method,
    # so there is not much sense to use both MODULE and MODULE::method
    # for the same MODULE
  );
</pre>
<p>In addition to this &quot;SOAP::Lite&quot; also supports an experimental syntax that allows you to bind a specific URL or SOAPAction to a CLASS/MODULE or object.</p>
<p>For example:</p>

<pre>  dispatch_with({
    URI =&gt; MODULE,        # 'http://www.soaplite.com/' =&gt; 'My::Class',
    SOAPAction =&gt; MODULE, # 'http://www.soaplite.com/method' =&gt; 'Another::Class',
    URI =&gt; object,        # 'http://www.soaplite.com/obj' =&gt; My::Class-&gt;new,
  })
</pre>
<p>&quot;URI&quot; is checked before &quot;SOAPAction&quot;. You may use both the &quot;dispatch_to()&quot; and &quot;dispatch_with()&quot; methods in the same server, but note that &quot;dispatch_with()&quot; has a higher order of precedence. &quot;dispatch_to()&quot; will be checked only after &quot;URI&quot; and &quot;SOAPAction&quot; has been checked.</p>
<p>See also: EXAMPLE APACHE::REGISTRY USAGE, &quot;SECURITY&quot;</p> <h3>COMPRESSION</h3>
<p>&quot;SOAP::Lite&quot; provides you option to enable transparent compression over the wire. Compression can be enabled by specifying a threshold value (in the form of kilobytes) for compression on both the client and server sides:</p>
<p><i>Note: Compression currently only works for HTTP based servers and clients.</i></p>
<p><b>Client Code</b></p>

<pre>  print SOAP::Lite
    -&gt;uri('http://localhost/My/Parameters')
    -&gt;proxy('http://localhost/', options =&gt; {compress_threshold =&gt; 10000})
    -&gt;echo(1 x 10000)
    -&gt;result;
</pre>
<p><b>Server Code</b></p>

<pre>  my $server = SOAP::Transport::HTTP::CGI
    -&gt;dispatch_to('My::Parameters')
    -&gt;options({compress_threshold =&gt; 10000})
    -&gt;handle;
</pre>
<p>For more information see COMPRESSION in HTTP::Transport.</p> <h2>SECURITY</h2>
<p>For security reasons, the existing path for Perl modules (@INC) will be disabled once you have chosen dynamic deployment and specified your own &quot;PATH/&quot;. If you wish to access other modules in your included package you have several options:</p>
<dl> 
<dt>1.</dt> 
<dd>Switch to static linking:  <pre>   use MODULE;
   $server-&gt;dispatch_to('MODULE');
    </pre> <p>Which can also be useful when you want to import something specific from the deployed modules:</p>  <pre>   use MODULE qw(import_list);
    </pre> </dd> 
<dt>2.</dt> 
<dd>Change &quot;use&quot; to &quot;require&quot;. The path is only unavailable during the initialization phase. It is available once more during execution. Therefore, if you utilize &quot;require&quot; somewhere in your package, it will work.</dd> 
<dt>3.</dt> 
<dd>Wrap &quot;use&quot; in an &quot;eval&quot; block:  <pre>   eval 'use MODULE qw(import_list)'; die if $@;
    </pre> </dd> 
<dt>4.</dt> 
<dd>Set your include path in your package and then specify &quot;use&quot;. Don't forget to put @INC in a &quot;BEGIN{}&quot; block or it won't work. For example,  <pre>   BEGIN { @INC = qw(my_directory); use MODULE }
    </pre> </dd>
</dl> <h2>INTEROPERABILITY</h2> <h3>Microsoft .NET client with SOAP::Lite Server</h3>
<p>In order to use a .NET client with a SOAP::Lite server, be sure you use fully qualified names for your return values. For example:</p>

<pre>  return SOAP::Data-&gt;name('myname')
                   -&gt;type('string')
                   -&gt;uri($MY_NAMESPACE)
                   -&gt;value($output);
</pre>
<p>In addition see comment about default encoding in .NET Web Services below.</p> <h3>SOAP::Lite client with a .NET server</h3>
<p>If experiencing problems when using a SOAP::Lite client to call a .NET Web service, it is recommended you check, or adhere to all of the following recommendations:</p>
<dl> 
<dt>Declare a proper soapAction in your call</dt> 
<dd>For example, use &quot;on_action( sub { 'http://www.myuri.com/WebService.aspx#someMethod'; } )&quot;.</dd> 
<dt>Disable charset definition in Content-type header</dt> 
<dd>Some users have said that Microsoft .NET prefers the value of the Content-type header to be a mimetype exclusively, but SOAP::Lite specifies a character set in addition to the mimetype. This results in an error similar to:  <pre>  Server found request content type to be 'text/xml; charset=utf-8',
  but expected 'text/xml'
    </pre> <p>To turn off this behavior specify use the following code:</p>  <pre>  use SOAP::Lite;
  $SOAP::Constants::DO_NOT_USE_CHARSET = 1;
  # The rest of your code
    </pre> </dd> 
<dt>Use fully qualified name for method parameters</dt> 
<dd>For example, the following code is preferred:  <pre>  SOAP::Data-&gt;name(Query  =&gt; 'biztalk')
            -&gt;uri('http://tempuri.org/')
    </pre> <p>As opposed to:</p>  <pre>  SOAP::Data-&gt;name('Query'  =&gt; 'biztalk')
    </pre> </dd> 
<dt>Place method in default namespace</dt> 
<dd>For example, the following code is preferred:  <pre>  my $method = SOAP::Data-&gt;name('add')
                         -&gt;attr({xmlns =&gt; 'http://tempuri.org/'});
  my @rc = $soap-&gt;call($method =&gt; @parms)-&gt;result;
    </pre> <p>As opposed to:</p>  <pre>  my @rc = $soap-&gt;call(add =&gt; @parms)-&gt;result;
  # -- OR --
  my @rc = $soap-&gt;add(@parms)-&gt;result;
    </pre> </dd> 
<dt>Disable use of explicit namespace prefixes</dt> 
<dd>Some user's have reported that .NET will simply not parse messages that use namespace prefixes on anything but SOAP elements themselves. For example, the following XML would not be parsed:  <pre>  &lt;SOAP-ENV:Envelope ...attributes skipped&gt;
    &lt;SOAP-ENV:Body&gt;
      &lt;namesp1:mymethod xmlns:namesp1=&quot;urn:MyURI&quot; /&gt;
    &lt;/SOAP-ENV:Body&gt;
  &lt;/SOAP-ENV:Envelope&gt;
    </pre> <p>SOAP::Lite allows users to disable the use of explicit namespaces through the &quot;use_prefix()&quot; method. For example, the following code:</p>  <pre>  $som = SOAP::Lite-&gt;uri('urn:MyURI')
                   -&gt;proxy($HOST)
                   -&gt;use_prefix(0)
                   -&gt;myMethod();
    </pre> <p>Will result in the following XML, which is more palatable by .NET:</p>  <pre>  &lt;SOAP-ENV:Envelope ...attributes skipped&gt;
    &lt;SOAP-ENV:Body&gt;
      &lt;mymethod xmlns=&quot;urn:MyURI&quot; /&gt;
    &lt;/SOAP-ENV:Body&gt;
  &lt;/SOAP-ENV:Envelope&gt;
    </pre> </dd> 
<dt>Modify your .NET server, if possible</dt> 
<dd>Stefan Pharies &lt;stefanph@microsoft.com&gt;: <p>SOAP::Lite uses the SOAP encoding (section 5 of the soap 1.1 spec), and the default for .NET Web Services is to use a literal encoding. So elements in the request are unqualified, but your service expects them to be qualified. .Net Web Services has a way for you to change the expected message format, which should allow you to get your interop working. At the top of your class in the asmx, add this attribute (for Beta 1):</p>  <pre>  [SoapService(Style=SoapServiceStyle.RPC)]
    </pre> <p>Another source said it might be this attribute (for Beta 2):</p>  <pre>  [SoapRpcService]
    </pre> <p>Full Web Service text may look like:</p>  <pre>  &lt;%@ WebService Language=&quot;C#&quot; Class=&quot;Test&quot; %&gt;
  using System;
  using System.Web.Services;
  using System.Xml.Serialization;
  [SoapService(Style=SoapServiceStyle.RPC)]
  public class Test : WebService {
    [WebMethod]
    public int add(int a, int b) {
      return a + b;
    }
  }
    </pre> <p>Another example from Kirill Gavrylyuk &lt;kirillg@microsoft.com&gt;:</p> <p>&quot;You can insert [<b>SoapRpcService()</b>] attribute either on your class or on operation level&quot;.</p>  <pre>  &lt;%@ WebService Language=CS class=&quot;DataType.StringTest&quot;%&gt;
  namespace DataType {
    using System;
    using System.Web.Services;
    using System.Web.Services.Protocols;
    using System.Web.Services.Description;
   [SoapRpcService()]
   public class StringTest: WebService {
     [WebMethod]
     [SoapRpcMethod()]
     public string RetString(string x) {
       return(x);
     }
   }
 }
    </pre> <p>Example from Yann Christensen &lt;yannc@microsoft.com&gt;:</p>  <pre>  using System;
  using System.Web.Services;
  using System.Web.Services.Protocols;
  namespace Currency {
    [WebService(Namespace=&quot;http://www.yourdomain.com/example&quot;)]
    [SoapRpcService]
    public class Exchange {
      [WebMethod]
      public double getRate(String country, String country2) {
        return 122.69;
      }
    }
  }
    </pre> </dd>
</dl>
<p>Special thanks goes to the following people for providing the above description and details on .NET interoperability issues:</p>
<p>Petr Janata &lt;petr.janata@i.cz&gt;,</p>
<p>Stefan Pharies &lt;stefanph@microsoft.com&gt;,</p>
<p>Brian Jepson &lt;bjepson@jepstone.net&gt;, and others</p> <h2>TROUBLESHOOTING</h2>
<dl> 
<dt>SOAP::Lite serializes &quot;18373&quot; as an integer, but I want it to be a string!</dt> 
<dd>SOAP::Lite guesses datatypes from the content provided, using a set of common-sense rules. These rules are not 100% reliable, though they fit for most data. <p>You may force the type by passing a SOAP::Data object with a type specified:</p>  <pre> my $proxy = SOAP::Lite-&gt;proxy('http://www.example.org/soapservice');
 my $som = $proxy-&gt;myMethod(
     SOAP::Data-&gt;name('foo')-&gt;value(12345)-&gt;type('string')
 );
    </pre> <p>You may also change the precedence of the type-guessing rules. Note that this means fiddling with SOAP::Lite's internals - this may not work as expected in future versions.</p> <p>The example above forces everything to be encoded as string (this is because the string test is normally last and always returns true):</p>  <pre>  my @list = qw(-1 45 foo bar 3838);
  my $proxy = SOAP::Lite-&gt;uri($uri)-&gt;proxy($proxyUrl);
  my $lookup = $proxy-&gt;serializer-&gt;typelookup;
  $lookup-&gt;{string}-&gt;[0] = 0;
  $proxy-&gt;serializer-&gt;typelookup($lookup);
  $proxy-&gt;myMethod(\@list);
    </pre> <p>See SOAP::Serializer for more details.</p> </dd> 
<dt>&quot;+autodispatch&quot; doesn't work in Perl 5.8</dt> 
<dd>There is a bug in Perl 5.8's &quot;UNIVERSAL::AUTOLOAD&quot; functionality that prevents the &quot;+autodispatch&quot; functionality from working properly. The workaround is to use &quot;dispatch_from&quot; instead. Where you might normally do something like this:  <pre>   use Some::Module;
   use SOAP::Lite +autodispatch =&gt;
       uri =&gt; 'urn:Foo'
       proxy =&gt; 'http://...';
    </pre> <p>You would do something like this:</p>  <pre>   use SOAP::Lite dispatch_from(Some::Module) =&gt;
       uri =&gt; 'urn:Foo'
       proxy =&gt; 'http://...';
    </pre> </dd> 
<dt>Problems using SOAP::Lite's COM Interface</dt> 

</dl> <dl> 
<dt>Can't call method &quot;server&quot; on undefined value</dt> 
<dd>You probably did not register <i>Lite.dll</i> using &quot;regsvr32 Lite.dll&quot;</dd> 
<dt>Failed to load PerlCtrl Runtime</dt> 
<dd>It is likely that you have install Perl in two different locations and the location of ActiveState's Perl is not the first instance of Perl specified in your PATH. To rectify, rename the directory in which the non-ActiveState Perl is installed, or be sure the path to ActiveState's Perl is specified prior to any other instance of Perl in your PATH.</dd>
</dl> 
<dl> 
<dt>Dynamic libraries are not found</dt> 
<dd>If you are using the Apache web server, and you are seeing something like the following in your webserver log file:  <pre>  Can't load '/usr/local/lib/perl5/site_perl/.../XML/Parser/Expat/Expat.so'
    for module XML::Parser::Expat: dynamic linker: /usr/local/bin/perl:
    libexpat.so.0 is NEEDED, but object does not exist at
    /usr/local/lib/perl5/.../DynaLoader.pm line 200.
    </pre> <p>Then try placing the following into your <i>httpd.conf</i> file and see if it fixes your problem.</p>  <pre> &lt;IfModule mod_env.c&gt;
     PassEnv LD_LIBRARY_PATH
 &lt;/IfModule&gt;
    </pre> </dd> 
<dt>SOAP client reports &quot;500 unexpected EOF before status line seen</dt> 
<dd>See &quot;Apache is crashing with segfaults&quot;</dd> 
<dt>Apache is crashing with segfaults</dt> 
<dd>Using &quot;SOAP::Lite&quot; (or XML::Parser::Expat) in combination with mod_perl causes random segmentation faults in httpd processes. To fix, try configuring Apache with the following:  <pre> RULE_EXPAT=no
    </pre> <p>If you are using Apache 1.3.20 and later, try configuring Apache with the following option:</p>  <pre> ./configure --disable-rule=EXPAT
    </pre> <p>See http://archive.covalent.net/modperl/2000/04/0185.xml for more details and lot of thanks to Robert Barta &lt;rho@bigpond.net.au&gt; for explaining this weird behavior.</p> <p>If this doesn't address the problem, you may wish to try &quot;-Uusemymalloc&quot;, or a similar option in order to instruct Perl to use the system's own &quot;malloc&quot;.</p> <p>Thanks to Tim Bunce &lt;Tim.Bunce@pobox.com&gt;.</p> </dd> 
<dt>CGI scripts do not work under Microsoft Internet Information Server (IIS)</dt> 
<dd>CGI scripts may not work under IIS unless scripts use the &quot;.pl&quot; extension, opposed to &quot;.cgi&quot;.</dd> 
<dt>Java SAX parser unable to parse message composed by SOAP::Lite</dt> 
<dd>In some cases SOAP messages created by &quot;SOAP::Lite&quot; may not be parsed properly by a SAX2/Java XML parser. This is due to a known bug in &quot;org.xml.sax.helpers.ParserAdapter&quot;. This bug manifests itself when an attribute in an XML element occurs prior to the XML namespace declaration on which it depends. However, according to the XML specification, the order of these attributes is not significant. <p>http://www.megginson.com/SAX/index.html</p> <p>Thanks to Steve Alpert (Steve_Alpert@idx.com) for pointing on it.</p> </dd>
</dl> <h2>PERFORMANCE</h2>
<dl> 
<dt>Processing of XML encoded fragments</dt> 
<dd>&quot;SOAP::Lite&quot; is based on XML::Parser which is basically wrapper around James Clark's expat parser. Expat's behavior for parsing XML encoded string can affect processing messages that have lot of encoded entities, like XML fragments, encoded as strings. Providing low-level details, parser will call <b>char()</b> callback for every portion of processed stream, but individually for every processed entity or newline. It can lead to lot of calls and additional memory manager expenses even for small messages. By contrast, XML messages which are encoded as base64Binary, don't have this problem and difference in processing time can be significant. For XML encoded string that has about 20 lines and 30 tags, number of call could be about 100 instead of one for the same string encoded as base64Binary. <p>Since it is parser's feature there is NO fix for this behavior (let me know if you find one), especially because you need to parse message you already got (and you cannot control content of this message), however, if your are in charge for both ends of processing you can switch encoding to base64 on sender's side. It will definitely work with SOAP::Lite and it <b>may</b> work with other toolkits/implementations also, but obviously I cannot guarantee that.</p> <p>If you want to encode specific string as base64, just do &quot;SOAP::Data-&gt;type(base64 =&gt; $string)&quot; either on client or on server side. If you want change behavior for specific instance of SOAP::Lite, you may subclass &quot;SOAP::Serializer&quot;, override &quot;as_string()&quot; method that is responsible for string encoding (take a look into &quot;as_base64Binary()&quot;) and specify <b>new</b> serializer class for your SOAP::Lite object with:</p>  <pre>  my $soap = new SOAP::Lite
    serializer =&gt; My::Serializer-&gt;new,
    ..... other parameters
    </pre> <p>or on server side:</p>  <pre>  my $server = new SOAP::Transport::HTTP::Daemon # or any other server
    serializer =&gt; My::Serializer-&gt;new,
    ..... other parameters
    </pre> <p>If you want to change this behavior for <b>all</b> instances of SOAP::Lite, just substitute &quot;as_string()&quot; method with &quot;as_base64Binary()&quot; somewhere in your code <b>after</b> &quot;use SOAP::Lite&quot; and <b>before</b> actual processing/sending:</p>  <pre>  *SOAP::Serializer::as_string = \&amp;SOAP::XMLSchema2001::Serializer::as_base64Binary;
    </pre> <p>Be warned that last two methods will affect <b>all</b> strings and convert them into base64 encoded. It doesn't make any difference for SOAP::Lite, but it <b>may</b> make a difference for other toolkits.</p> </dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<ul> <li>No support for multidimensional, partially transmitted and sparse arrays (however arrays of arrays are supported, as well as any other data structures, and you can add your own implementation with SOAP::Data).</li> <li>Limited support for WSDL schema.</li> <li>XML::Parser::Lite relies on Unicode support in Perl and doesn't do entity decoding.</li> <li>Limited support for mustUnderstand and Actor attributes.</li>
</ul> <h2>PLATFORM SPECIFICS</h2>
<dl> 
<dt>MacOS</dt> 
<dd>Information about XML::Parser for MacPerl could be found here: <p>http://bumppo.net/lists/macperl-modules/1999/07/msg00047.html</p> <p>Compiled XML::Parser for MacOS could be found here:</p> <p>http://www.perl.com/CPAN-local/authors/id/A/AS/ASANDSTRM/XML-Parser-2.27-bin-1-MacOS.tgz</p> </dd>
</dl> <h2>RELATED MODULES</h2> <h3>Transport Modules</h3>
<p>SOAP::Lite allows one to add support for additional transport protocols, or server handlers, via separate modules implementing the SOAP::Transport::* interface. The following modules are available from CPAN:</p>
<dl> 
<dt>•</dt> 
<dd>SOAP-Transport-HTTP-Nginx <p>SOAP::Transport::HTTP::Nginx provides a transport module for nginx (&lt;http://nginx.net/&gt;)</p> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>You can download the latest version SOAP::Lite for Unix or SOAP::Lite for Win32 from the following sources:</p>

<pre> * CPAN:                http://search.cpan.org/search?dist=SOAP-Lite
</pre>
<p>You are welcome to send e-mail to the maintainers of SOAP::Lite with your comments, suggestions, bug reports and complaints.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Special thanks to Randy J. Ray, author of <i>Programming Web Services with Perl</i>, who has contributed greatly to the documentation effort of SOAP::Lite.</p>
<p>Special thanks to O'Reilly publishing which has graciously allowed SOAP::Lite to republish and redistribute the SOAP::Lite reference manual found in Appendix B of <i>Programming Web Services with Perl</i>.</p>
<p>And special gratitude to all the developers who have contributed patches, ideas, time, energy, and help in a million different forms to the development of this software.</p> <h2>HACKING</h2>
<p>Latest development takes place on GitHub.com. Come on by and fork it.</p>
<p>git@github.com:redhotpenguin/perl-soaplite.git</p>
<p>Also see the HACKING file.</p>
<p>Actively recruiting maintainers for this module. Come and get it on!</p> <h2>REPORTING BUGS</h2>
<p>Please use rt.cpan.org or github to report bugs. Pull requests are preferred.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2007 Paul Kulchenko. All rights reserved.</p>
<p>Copyright (C) 2007-2008 Martin Kutter</p>
<p>Copyright (C) 2013 Fred Moyer</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This text and all associated documentation for this library is made available under the Creative Commons Attribution-NoDerivs 2.0 license. http://creativecommons.org/licenses/by-nd/2.0/</p> <h2>AUTHORS</h2>
<p>Paul Kulchenko (paulclinger@yahoo.com)</p>
<p>Randy J. Ray (rjray@blackperl.com)</p>
<p>Byrne Reese (byrne@majordojo.com)</p>
<p>Martin Kutter (martin.kutter@fen-net.de)</p>
<p>Fred Moyer (fred@redhotpenguin.com)</p>
