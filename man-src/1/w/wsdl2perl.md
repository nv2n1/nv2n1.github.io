---
title: "wsdl2perl(1)"
name: "wsdl2perl"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wsdl2perl/"
description: "wsdl2perl – create perl bindings for SOAP webservices."
---

<p>wsdl2perl – create perl bindings for SOAP webservices.</p> <h2>SYNOPSIS</h2>
<pre><code> wsdl2perl -t TYPE_PREFIX -e ELEMENT_PREFIX -m TYPEMAP_PREFIX \
   -i INTERFACE_PREFIX -b BASE_DIR URL</code></pre><h2>OPTIONS</h2>
<pre> NAME            SHORT  DESCRIPTION
 ----------------------------------------------------------------------------
 prefix            p   Prefix for all generated classes. If you set &quot;-p=Foo&quot;,
                       you will get &quot;FooAttributes&quot;, &quot;FooTypes&quot;,
                                           &quot;FooElements&quot; and so on.
 attribute_prefix  a   Prefix for XML attribute classes.
                       Default: MyAttributes
 type_prefix       t   Prefix for type classes.
                       Default: MyTypes
 element_prefix    e   Prefix for element classes.
                       Default: MyElements
 typemap_prefix    m   Prefix for typemap classes.
                       Default: MyTypemaps
 interface_prefix  i   Prefix for interface classes.
                       Default: MyInterfaces
 server_prefix     sp  Prefix for server classes.
                       Default: MyServer
 base_path         b   Path to create classes in.
                       Default: .
 typemap_include   mi  File to include in typemap. Must eval() to a valid
                       perl hash (not a hash ref !).
 proxy             x   HTTP(S) proxy to use (if any). wsdl2perl will also
                       use the proxy settings specified via the HTTP_PROXY
                       and HTTPS_PROXY environment variables.
 keep_alive            Use http keep_alive.
 user                  Username for HTTP authentication
 password              Password. wsdl2perl will prompt if not given.
 generator         g   Generator to use.
                       Default: XSD
 server            s   Generate a server interface (currently only CGI
                       supported)
 help              h   Show help content
</pre> <h2>DESCRIPTION</h2>
<p>Generates a interface class for a SOAP web service described by a WSDL definition.</p>
<p>The following classes are created:</p>
<ul> <li>A interface class for every SOAP port in service <p>Interface classes are what you will mainly deal with: They provide a method for accessing every web service method.</p> <p>If you chose to generate Server interfaces, a class for every SOAP port in every Web service.</p> <p>You'll have to implement a method for each of the implemented methods. You may implement these methods in the CGI script / handler, or in any class to dispatch calls to.</p> </li> <li>A typemap for every service <p>Typemaps are used internally by SOAP::WSDL for parsing the SOAP message into object trees.</p> <p>If the WSDL definition is incomplete, you may need to add some lines to your typemap. Especially definitions for faults are sometimes left out.</p> <p>Additional typemap content may be included by passing a file name as typemap_include (mi) option.</p> </li> <li>A type class for every element, complexType or simpleType definition <p>You may need to write additional type classes if your WSDL is incomplete.</p> <p>For writing your own lib classes, see SOAP::WSDL::XSD::Typelib::Element, SOAP::WSDL::XSD::Typelib::ComplexType and SOAP::WSDL::XSD::Typelib::SimpleType.</p> </li>
</ul> <h2>TROUBLESHOOTING</h2> <h3>Accessing HTTPS URLs</h3>
<p>You need Crypt::SSLeay installed for accessing HTTPS URLs.</p> <h3>Accessing protected documents</h3>
<p>Use the -u option for specifying the user name. You will be prompted for a password.</p>
<p>Alternatively, you may specify a passowrd with --password on the command line.</p> <h3>Accessing documents protected by NTLM authentication</h3>
<p>Set the --keep_alive option.</p>
<p>Note that accessing documents protected by NTLM authentication is currently untested, because I have no access to a system using NTLM authentication. If you try it, I would be glad if you could just drop me a note about success or failure.</p> <h2>LICENSE</h2>
<p>Copyright 2007 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p>
