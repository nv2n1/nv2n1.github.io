---
title: "SOAP::WSDL::Client(3)"
name: "soap-wsdl-client"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-client/"
description: "SOAP::WSDL::Client – SOAP::WSDL's SOAP Client"
---

<p>SOAP::WSDL::Client – SOAP::WSDL's SOAP Client</p> <h2>SYNOPSIS</h2>
<pre><code> use SOAP::WSDL::Client;
 my $soap = SOAP::WSDL::Client-&gt;new({
     proxy =&gt; 'http://www.example.org/webservice/test'
 });
 $soap-&gt;call( \%method, $body, $header);</code></pre><h2>METHODS</h2> <h3>call</h3>
<pre> $soap-&gt;call( \%method, \@parts );
</pre>
<p>%method is a hash with the following keys:</p>

<pre> Name           Description
 ----------------------------------------------------
 operation      operation name
 soap_action    SOAPAction HTTP header to use
 style          Operation style. One of (document|rpc)
 use            SOAP body encoding. One of (literal|encoded)
</pre>
<p>The style and use keys have no influence yet.</p>
<p>@parts is a list containing the elements of the message parts.</p>
<p>For backward compatibility, call may also be called as below:</p>

<pre> $soap-&gt;call( $method, \@parts );
</pre>
<p>In this case, $method is the SOAP operation name, and the SOAPAction header is guessed from the first part's namespace and the operation name (which is mostly correct, but may fail). Operation style and body encoding are assumed to be document/literal</p> <h3>Configuration methods</h3>
<p><i>outputxml</i></p>

<pre> $soap-&gt;outputxml(1);
</pre>
<p>When set, <b>call()</b> returns the raw XML of the SOAP Envelope.</p>
<p><i>set_content_type</i></p>

<pre> $soap-&gt;set_content_type('application/xml; charset: utf8');
</pre>
<p>Sets the content type and character encoding.</p>
<p>You probably should not use a character encoding different from utf8: SOAP::WSDL::Client will not convert the request into a different encoding (yet).</p>
<p>To leave out the encoding, just set the content type without appending charset like this:</p>

<pre>  $soap-&gt;set_content_type('text/xml');
</pre>
<p>Default:</p>

<pre> text/xml; charset: utf8
</pre>
<p><i>set_prefix</i></p>

<pre> $soap-&gt;set_prefix('ns2');
</pre>
<p>If set, alters the serialization of the request XML such that the supplied value is used as a namespace prefix for SOAP method calls. By way of example, the default XML serialization returns something like this:</p>

<pre>    &lt;?xml version=&quot;1.0&quot;?&gt;
    &lt;SOAP-ENV:Envelope
        xmlns:xsi=&quot;http://www.w3.org/2001/XMLSchema-instance&quot;
        xmlns:SOAP-ENV=&quot;http://schemas.xmlsoap.org/soap/envelope/&quot;&gt;
      &lt;SOAP-ENV:Body&gt;
        &lt;getElementId xmlns=&quot;http://services.exmaple.org/&quot;&gt;
          &lt;elementId&gt;12345&lt;/elementId&gt;
        &lt;/getElementId&gt;
      &lt;/SOAP-ENV:Body&gt;
    &lt;/SOAP-ENV:Envelope&gt;
</pre>
<p>If the sample <b>set_prefix()</b> call above is used prior to calling your SOAP method, the XML serialization returns this instead:</p>

<pre>    &lt;?xml version=&quot;1.0&quot;?&gt;
    &lt;SOAP-ENV:Envelope
        xmlns:xsi=&quot;http://www.w3.org/2001/XMLSchema-instance&quot;
        xmlns:SOAP-ENV=&quot;http://schemas.xmlsoap.org/soap/envelope/&quot;
        xmlns:ns2=&quot;http://services.example.org/&quot;&gt;
      &lt;SOAP-ENV:Body&gt;
        &lt;ns2:getElementId&gt;
          &lt;elementId&gt;12345&lt;/elementId&gt;
        &lt;/ns2:getElementId&gt;
      &lt;/SOAP-ENV:Body&gt;
    &lt;/SOAP-ENV:Envelope&gt;
</pre>
<p>This is useful in cases where, for instance, one is communicating with a JAX &lt;https://jax-ws.dev.java.net/&gt; webservice, which tends to understand the latter but not the former. Note that this implementation is currently limited to a single additional namespace; if you require multiple custom namespaces, you should probably look into creating your own serializer.</p> <h3>Features different from SOAP::Lite</h3>
<p>SOAP::WSDL does not aim to be a complete replacement for SOAP::Lite - the SOAP::Lite module has its strengths and weaknesses and SOAP::WSDL is designed as a cure for the weakness of little WSDL support - nothing more, nothing less.</p>
<p>Nonetheless SOAP::WSDL mimics part of SOAP::Lite's API and behaviour, so SOAP::Lite users can switch without looking up every method call in the documentation.</p>
<p>A few things are quite different from SOAP::Lite, though:</p>
<p><i>SOAP request data</i></p>
<p>SOAP request data may either be given as message object, or as a hash ref (in which case it will automatically be encoded into a message object).</p>
<p><i>Return values</i></p>
<p>The result from <b>call()</b> is not a SOAP::SOM object, but a message object.</p>
<p>Message objects' classes may be generated from WSDL definitions automatically - see SOAP::WSDL::Generator::Typelib on how to generate your own WSDL based message class library.</p>
<p><i>Fault handling</i></p>
<p>SOAP::WSDL::Client returns a fault object on errors, even on transport layer errors.</p>
<p>The fault object is a SOAP1.1 fault object of the following &quot;SOAP::WSDL::SOAP::Typelib::Fault11&quot;.</p>
<p>SOAP::WSDL::SOAP::Typelib::Fault11 objects are false in boolean context, so you can just do something like:</p>

<pre> my $result = $soap-&gt;call($method, $data);
 if ($result) {
    # handle result
 }
 else {
    die $result-&gt;faultstring();
 }
</pre>
<p><i>outputxml</i></p>
<p>SOAP::Lite returns only the content of the SOAP body when outputxml is set to true. SOAP::WSDL::Client returns the complete XML response.</p>
<p><i>Auto-Dispatching</i></p>
<p>SOAP::WSDL::Client <b>does not</b> support auto-dispatching.</p>
<p>This is on purpose: You may easily create interface classes by using SOAP::WSDL::Client and implementing something like</p>

<pre> sub mySoapMethod {
     my $self = shift;
     $soap_wsdl_client-&gt;call( mySoapMethod, @_);
 }
</pre>
<p>You may even do this in a class factory - see wsdl2perl for creating such interfaces.</p> <h2>TROUBLESHOOTING</h2> <h3>Accessing protected web services</h3>
<p>Accessing protected web services is very specific for the transport backend used.</p>
<p>In general, you may pass additional arguments to the set_proxy method (or a list ref of the web service address and any additional arguments to the new method's <i>proxy</i> argument).</p>
<p>Refer to the appropriate transport module for documentation.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2004-2007 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 851 $
 $LastChangedBy: kutterma $
 $Id: Client.pm 851 2009-05-15 22:45:18Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Client.pm $
</pre>
