---
title: "SOAP::WSDL::Manual::Cookbook(3)"
name: "soap-wsdl-manual-cookbook"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-manual-cookbook/"
description: "SOAP::WSDL::Manual::Cookbook – SOAP::WSDL recipes"
---

<p>SOAP::WSDL::Manual::Cookbook – SOAP::WSDL recipes</p> <h3>Accessing HTTPS webservices</h3>
<p>You need Crypt::SSLeay installed to access HTTPS webservices.</p> <h3>Accessing protected web services</h3>
<p>Passing a username and password, or a client certificate and key, to the transport layer is highly dependent on the transport backend. The descriptions below are for HTTP(S) transport using LWP::UserAgent</p>
<p><i>Accessing HTTP(S) webservices with basic/digest authentication</i></p>
<p>When using SOAP::WSDL::Transport::HTTP (SOAP::Lite not installed), add a method called &quot;get_basic_credentials&quot; to SOAP::WSDL::Transport::HTTP:</p>

<pre> *SOAP::WSDL::Transport::HTTP::get_basic_credentials = sub {
    return ($user, $password);
 };
</pre>
<p>When using SOAP::Transport::HTTP (SOAP::Lite is installed), do the same to this backend:</p>

<pre> *SOAP::Transport::HTTP::Client::get_basic_credentials = sub {
     return ($user, $password);
 };
</pre>
<p><i>Accessing HTTP(S) webservices protected by NTLM authentication</i></p>
<p>If you want to connect to a windows server using some Windows Domain Login, please consider using Kerberos instead of the (older) NTLM mechanism - see below.</p>
<p>Kerberos and NTLM are (currently) mutually exclusive - when LWP::Authen::Negotiate is installed, it will always be queried (and will always raise an error), even if you don't want to use it. See http://rt.cpan.org/Public/Bug/Display.html?id=32826 for details.</p>
<p>You need the NTLM distribution installed to access webservices protected by NTLM authentication. More specifically, you need the Authen::NTLM module from this distribution. Note that this is different from the Authen::NTML distribution by Yee Man Chan also available from CPAN.</p>
<p>Your user credentials usually need to include the windows domain or the windows hostname like this:</p>

<pre> testdomain\testuser
</pre>
<p>or</p>

<pre> \\testhost\testuser
</pre>
<p>Besides passing user credentials as when accessing a web service protected by basic or digest authentication, you also need to enforce connection keep_alive on the transport backens.</p>
<p>To do so, pass a <i>proxy</i> argument to the <b>new()</b> method of the generated class. This unfortunately means that you have to set the endpoint URL, too:</p>

<pre> my $interface = MyInterfaces::SERVICE_NAME::PORT_NAME-&gt;new({
     proxy =&gt; [ $url, keep_alive =&gt; 1 ]
 });
</pre>
<p>You may, of course, decide to just hack the generated class. Be advised that subclassing might be a more appropriate solution - re-generating overwrites changes in interface classes.</p>
<p><i>Accessing HTTP(S) webservices protected by NTLMv2</i></p>
<p>There are different variants of NTLM, and by default Authen::NTLM uses the v1 variant.</p>
<p>NTLM is a connection-based handshake authentication protocol, which requires three or more requests on the same connection:</p>

<pre>    Request    POST
    Response   401 Unauthorized
               WWW-Authenticate: NTLM
    Request    Authorization: NTLM &lt;base64-encoded type-1-message&gt;
    Response   401 Unauthorized
               WWW-Authenticate: NTLM &lt;base64-encoded type-2-message&gt;
    Request    Authorization: NTLM &lt;base64-encoded type-3-message&gt;
    Response   200 Ok
</pre>
<p>If you try to access a NTLMv2 protected web service and switch on LWP::Debug by saying</p>

<pre> use LWP::Debug qw(+);
</pre>
<p>you should see at least two lines containing something like</p>

<pre> Authorization NTLM TlRMTVNTUAABAAAAB7IAAAAAAAAAAAAAAwADACAAAABmb28=
 ...
 Authorization NTLM TlRMTVNTUAABAAAAB7IAAAAAAAAAAAAAAw ... much longer ... ADACAAAABmb28=
</pre>
<p>If you're talking to a Server using NTLMv2 exclusively, you will only the first line in the debug output, and then an error.</p>
<p>To explicitly enable NTLMv2, do the following in your client:</p>

<pre> use Authen::NTLM;
 ntlmv2(1);
</pre>
<p>This globally enables the use of NTLMv2. Note that this is a global setting: All clients running in the same perl interpreter will be affected. This can cause unexpected issues when running under mod_perl.</p>
<p><i>Accessing webservices protected by HTTP Kerberos Authentication</i></p>
<p>Use the LWP::Authen::Negotiate plugin from CPAN. You need to set up GSSAPI to perform the Kerberos authentication, though. How to do this is implementation specific (MIT or Heimdahl). See your Kerberos/GSSAPI documentation for details.</p>
<p>(Newer) Windows Web Services usually allow one to use both the Negotiate (Kerberos) and NTLM authentication scheme.</p>
<p><i>Accessing HTTPS webservices protected by certificate authentication</i></p>
<p>You need Crypt::SSLeay installed to access HTTPS webservices.</p>
<p>See Crypt::SSLeay on how to configure client certificate authentication.</p> <h2>XML OUTPUT</h2> <h3>Outputting namespaces as prefixes</h3>
<p>Q: I need to interface with a SOAP server which doesn't accept the following format:</p>

<pre> &lt;SOAP-ENV:Envelope xmlns:xsi=&quot;http://www.w3.org/2001/XMLSchema-instance&quot;
     xmlns:SOAP-ENV=&quot;http://schemas.xmlsoap.org/soap/envelope/&quot;&gt;
     &lt;SOAP-ENV:Body&gt;
         &lt;getElement xmlns=&quot;http://services.company.com/&quot;&gt;
             &lt;elementId&gt;12345&lt;/elementId&gt;
         &lt;/getElement&gt;
     &lt;/SOAP-ENV:Body&gt;
 &lt;/SOAP-ENV:Envelope&gt;
</pre>
<p>Instead, it requires this:</p>

<pre> &lt;SOAP-ENV:Envelope xmlns:xsi=&quot;http://www.w3.org/2001/XMLSchema-instance&quot;
     xmlns:ns2=&quot;http://services.company.com/&quot;
     xmlns:SOAP-ENV=&quot;http://schemas.xmlsoap.org/soap/envelope/&quot;&gt;
     &lt;SOAP-ENV:Body&gt;
         &lt;ns2:getElement&gt;
             &lt;ns2:elementId&gt;12345&lt;/ns2:elementId&gt;
         &lt;/ns2:getElement&gt;
     &lt;/SOAP-ENV:Body&gt;
 &lt;/SOAP-ENV:Envelope&gt;
</pre>
<p>How do I do this using SOAP::WSDL?</p>
<p>A: The following steps are necessary to achieve this result:</p>
<p>First, you would need to write a new serializer, which is quite easy, as it just creates the envelope and calls -&gt;<b>serialize_qualified()</b> on $header and $body to fill them in. The new serializer has to declare all namespace prefixes used, the rest is just the same as the original XSD serializer.</p>
<p>Second, you'd need to overwrite the start_tag method in SOAP::WSDL::XSD::Typelib::Element to use the appropriate prefixes for the body elements.</p>
<p>In contrast to the original method, it would probably look up the appropriate prefix from some data set in the serializer class, so this could be the appropriate place to load SOAP::WSDL::XSD::Typelib::Element and override the method.</p>
<p>Something like this should do (without the handling of specialties like empty or nil elements):</p>

<pre> %PREFIX_OF = { 'http://services.company.com/' =&gt; 'ns2' };
 *SOAP::WSDL::XSD::Typelib::Element::start_tag = sub {
     # use prefix instead of xmlns attribute and copy the rest from
     # SOAP::WSDL::XSD::Typelib::Element::start_tag
     my $prefix = $PREFIX_OF{ $_[0]-&gt;get_xmlns() };
     my $name = $_[1]-&gt;{ name } || $self-&gt;__get_name();
     return &quot;&lt;$prefix:$name&gt;&quot;;
 }
</pre> <h2>Skipping unknown XML elements - &quot;lax&quot; XML processing</h2>
<p>SOAP::WSDL's default serializer SOAP::WSDL::Deserializer::XSD is a &quot;strict&quot; XML processor in the sense that it throws an exception on encountering unknown XML elements.</p>
<p>SOAP::WSDL::Deserializer::XSD allows switching off the stric XML processing by passing the &quot;strict =&gt; 0&quot; option.</p> <h3>Disabling strict XML processing in a Client</h3>
<p>Pass the following as &quot;deserializer_args&quot;:</p>

<pre> { strict =&gt; 0 }
</pre>
<p>Example: The generated SOAP client is assumed to be &quot;MyInterface::Test&quot;.</p>

<pre> use MyInterface::Test;
 my $soap = MyInterface::Test-&gt;new({
     deserializer_args =&gt; { strict =&gt; 0 }
 });
 my $result = $soap-&gt;SomeMethod();
</pre> <h3>Disabling strict XML processing in a CGI based server</h3>
<p>You have to set the deserializer in the transport class explicitly to a SOAP::WSDL::Deserializer object with the &quot;strict&quot; option set to 0.</p>
<p>Example: The generated SOAP server is assumed to be &quot;MyServer::Test&quot;.</p>

<pre> use strict;
 use MyServer::Test;
 use SOAP::WSDL::Deserializer::XSD;
 my $soap = MyServer::Test-&gt;new({
     transport_class =&gt; 'SOAP::WSDL::Server::CGI',
     dispatch_to =&gt; 'main',
 });
 $soap-&gt;get_transport()-&gt;set_deserializer(
    SOAP::WSDL::Deserializer::XSD-&gt;new({ strict =&gt; 0 })
 );
 $soap-&gt;handle();
</pre> <h3>Disabling strict XML processing in a mod_perl based server</h3>
<p>Sorry, this is not implemented yet - you'll have to write your own handler class based on SOAP::WSDL::Server::Mod_Perl2.</p> <h2>Changing the encoding of a SOAP request</h2>
<p>SOAP::WSDL uses utf-8 per default: utf-8 is the de-facto standard for webservice ommunication.</p>
<p>However, you can change the encoding the transport layer announces by calling &quot;set_encoding($encoding)&quot; on a client object.</p>
<p>You probably have to write your own serializer class too, because the default serializer has the utf-8 encoding hardcoded in the envelope.</p>
<p>Just look into SOAP::WSDL::Serializer on how to do that.</p>
<p>Don't forget to register your serializer at the serializer factory SOAP::WSDL::Factory::Serializer.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2008, 2009 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself.</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 583 $
 $LastChangedBy: kutterma $
 $Id: $
 $HeadURL: $
</pre>
