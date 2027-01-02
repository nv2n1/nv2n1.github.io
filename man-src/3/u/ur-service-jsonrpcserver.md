---
title: "UR::Service::JsonRpcServer(3)"
name: "ur-service-jsonrpcserver"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-service-jsonrpcserver/"
description: "UR::Service::JsonRpcServer – A self-contained JSON-RPC server for UR namespaces"
---

<p>UR::Service::JsonRpcServer – A self-contained JSON-RPC server for UR namespaces</p> <h2>SYNOPSIS</h2>
<pre><code>    use lib '/path/to/your/moduletree';
    use YourNamespace;
    my $rpc = UR::Service::JsonRpcServer-&gt;create(host =&gt; 'localhost',
                                                 port =&gt; '8080',
                                                 api_root =&gt; 'URapi',
                                                 docroot =&gt; '/html/pages/path',
                                               );
    $rpc-&gt;process();</code></pre><h2>Description</h2>
<p>This is a class containing an implementation of a JSON-RPC server to respond to requests involving UR-based namespaces and their objects. It uses Net::HTTPServer as the web server back-end library.</p>
<p>Incoming requests are divided into two major categories:</p>
<dl> 
<dt>http://server:port/&quot;api-root&quot;/class/Namespace/Class</dt> 
<dd>This is the URL for a call to a class metnod on &quot;Namespace::Class&quot;</dd> 
<dt>http://server:port/&quot;api-root&quot;/obj/Namespace/Class/id</dt> 
<dd>This is the URL for a method call on an object of class Namespace::Class with the given id</dd>
</dl> <h2>Constructor</h2>
<p>The constructor takes the following named parameters:</p>
<dl> 
<dt>host</dt> 
<dd>The hostname to listen on. This can be an ip address, host name, or undef. The default value is '0.0.0.0'. This argument is passed along verbatim to the Net::HTTPServer constructor.</dd> 
<dt>port</dt> 
<dd>The TCP port to listen on. The default value is 8080. This argument is passed along verbatim to the Net::HTTPServer constructor.</dd> 
<dt>api_root</dt> 
<dd>The root path that the http server will listen for requests on. The constructor registers two paths with the Net::HTTPServer with <b>RegisterRegex()</b> for /&quot;api_root&quot;/class/* and /&quot;api_root&quot;/obj/* to respond to class and instance metod calls.</dd>
</dl>
<p>All other arguments are passed along to the Net::HTTPServer constructor.</p> <h2>Methods</h2>
<dl> 
<dt>$rpc-&gt;<b>process()</b></dt> 
<dd>A wrapper to the Net::HTTPServer <b>Process()</b> method. With no arguments, this call will block forever from the perspective of the caller, and process all http requests coming in. You can optionally pass in a timeout value in seconds, and it will respond to requests for the given number of seconds before returning.</dd>
</dl> <h2>Client Side</h2>
<p>There are (or will be) client-side code in both Perl and Javascript. The Perl code is (will be) implemented as a UR::Context layer that will return light-weight object instances containing only class info and IDs. All method calls will be serialized and sent over the wire for the server process to execute them.</p>
<p>The Javascript interface is defined in the file urinterface.js. An example:</p>

<pre>    var UR = new URInterface('http://localhost:8080/URApi/');  // Connect to the server
    var FooThingy = UR.get_class('Foo::Thingy');  // Get the class object for Foo::Thingy
    var thingy = FooThingy.get(1234);  // Retrieve an instance with ID 1234
    var result = thingy.call('method_name', 1, 2, 3);  // Call $thingy-&gt;method_name(1,2,3) on the server
</pre> <h2>SEE ALSO</h2>
<p>Ney::HTTPServer, urinterface.js</p>
