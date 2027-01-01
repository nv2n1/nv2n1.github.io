---
title: "SOAP::Transport(3)"
name: "soap-transport"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-transport/"
description: "SOAP::Transport – an abstract class extended by more specialized transport modules"
---

<p>SOAP::Transport – an abstract class extended by more specialized transport modules</p> <h2>DESCRIPTION</h2>
<p>Objects of the SOAP::Transport class manage two roles: they manage both the parameters related to transport as set through the containing SOAP::Lite object, and they abstract the selection and loading of an appropriate transport module. This is done with an AUTOLOAD function within the class that intercepts all methods beyond the two defined next and reroutes them to the underlying transport implementation code.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>    $trans = SOAP::Transport-&gt;new;
    </pre> <p>This is the constructor, which isn't usually called by an application directly. An application can use this to create a fresh new SOAP::Transport object, which may be installed using the SOAP::Lite-&gt;transport method defined earlier. No arguments are recognized.</p> </dd> 
<dt>proxy(optional URL string)</dt> 
<dd> <pre>    $trans-&gt;proxy('http://www.blackperl.com/SOAP');
    </pre> <p>Gets or sets the proxy (endpoint). This method must be called before any other methods are called. The proper transport code is loaded based on the scheme specified by the URL itself (http, jabber, etc.). Until this method is called the first time with a URL string, the underlying code has yet to be loaded, and the methods aren't available. When getting the current proxy (calling with no parameters), the returned value is a reference to the client object created from the protocol class that matched the endpoint, not the endpoint itself.</p> </dd>
</dl> <h2>SOAP Transport Sub-Classes</h2>
<p>Because the bulk of the work is done within the &quot;SOAP::Lite&quot; module itself, many of the transport-level modules are very simple in their implementations. Transport modules are expected to define both client and server classes within their files. If a module defines only one of the types, it is assumed that the transport protocol itself supports only that side of the conversation. An example is SOAP::Transport::FTP, which provides only a &quot;SOAP::Transport::FTP::Client&quot; class.</p>
<p>&quot;SOAP::Transport::FTP&quot; - Client class only</p>
<p>&quot;SOAP::Transport::HTTP&quot; - Client, and server classes for CGI, FCGI, Daemon and mod_perl</p>
<p>&quot;SOAP::Transport::IO&quot; - Server class only</p>
<p>&quot;SOAP::Transport::JABBER&quot; - Server and Client classes</p>
<p>&quot;SOAP::Transport::LOCAL&quot; - Client class only</p>
<p>&quot;SOAP::Transport::MAILTO&quot; - Client class only</p>
<p>&quot;SOAP::Transport::MQ&quot; - Server and Client classes</p>
<p>&quot;SOAP::Transport::POP3&quot; - Server class only</p>
<p>&quot;SOAP::Transport::TCP&quot; - Server and Client classes</p> <h3>METHODS</h3>
<p>Each SOAP::Transport sub-class is expected to define (or inherit, if it is subclassing another transport class) at least two methods. Any newly developed transport classes are also expected to adhere to this interface. Clients are expected to implement the &quot;new&quot; and &quot;send_receive&quot; methods, and servers are expected to implement the &quot;new&quot; and &quot;handle&quot; methods. Here they are:</p>
<dl> 
<dt>new(optional key/value pairs)</dt> 
<dd> <pre>    $object = $class-&gt;new(%params);
    </pre> <p>Creates a new object instance and returns it. Like the constructors for both &quot;SOAP::Lite&quot; and SOAP::Server classes, all arguments passed in are treated as key/value pairs, where the key is expected to be one of the methods the class supports, and the value is the argument (or list reference of arguments) to the method.</p> </dd> 
<dt>send_receive(key/value pairs)</dt> 
<dd> <pre>    $client-&gt;send_recieve(%hash_table);
    </pre> <p>(Required for client classes only) When the SOAP::Lite objects attempt to send out requests, the means for doing so is to attempt to call this method on the object held within the SOAP::Transport object contained within the client itself. All clients are expected to provide this, and the call to this method always passes four values for the hash keys:</p> </dd>
</dl> <dl> 
<dt>action</dt> 
<dd>The URI specifying the action being performed, usually the result from the on_action hook on the client object.</dd> 
<dt>encoding</dt> 
<dd>The URI of the encoding scheme that governs the message being sent.</dd> 
<dt>endpoint</dt> 
<dd>The URI specifying the endpoint to which the message is being sent.</dd> 
<dt>envelope</dt> 
<dd>The XML content of the message to be sent. It is generally the return value of the envelope method from the SOAP::Serializer object instance that the client object maintains.</dd> 
<dt>parts</dt> 
<dd>Attachments to add to the request. Currently this only supports an array of MIME::Entity objects, but in theory could support attachments of any format.</dd>
</dl> 
<dl> 
<dt>handle</dt> 
<dd> <pre>    $server-&gt;handle;
    </pre> <p>(Required for server classes only.) This method is the central point for the various server classes to provide an interface to handling requests. The exact set and nature of parameters generally varies based on the classes themselves.</p> </dd>
</dl> <h3>SOAP::Transport::HTTP</h3>
<p>The most commonly used transport module is the HTTP implementation. This is loaded whenever an endpoint is given that starts with the characters, http:// or https://. This is also the most involved of the transport modules, defining not only a client class but several different server classes as well.</p>
<p><i>HTTP PROXY SETTINGS</i></p>
<p>Because &quot;SOAP::Client&quot; inherits from &quot;LWP::UserAgent&quot;, you can use any of &quot;LWP::UserAgent&quot;'s proxy settings. For example:</p>

<pre>   SOAP::Lite-&gt;proxy(&quot;http://endpoint.server/&quot;,
                     proxy =&gt; [&quot;http&quot; =&gt; &quot;http://my.proxy.server&quot;]);
</pre>
<p>or</p>

<pre>   $soap-&gt;transport-&gt;proxy(&quot;http&quot; =&gt; &quot;http://my.proxy.server&quot;);
</pre>
<p>The above code samples should specify a proxy server for you. And should you use &quot;HTTP_proxy_user&quot; and &quot;HTTP_proxy_pass&quot; for proxy authorization, &quot;SOAP::Lite&quot; will handle it properly.</p>
<p><i>HTTP BASIC AUTHENTICATION</i></p>
<p>HTTP Basic authentication is accomplished by overriding the get_basic_credentials subroutine in &quot;LWP::UserAgent&quot; (which &quot;SOAP::Transport::HTTP::Client&quot; is a subclass):</p>

<pre>  BEGIN {
    sub SOAP::Transport::HTTP::Client::get_basic_credentials {
      return 'username' =&gt; 'password';
    }
  }
</pre>
<p><i>COOKIE-BASED AUTHENTICATION</i></p>

<pre>    use HTTP::Cookies;
    my $cookies = HTTP::Cookies-&gt;new(ignore_discard =&gt; 1);
    # you may also add 'file' if you want to keep them between sessions
    my $soap = SOAP::Lite-&gt;proxy('http://localhost/');
    $soap-&gt;transport-&gt;cookie_jar($cookies);
</pre>
<p>Or, alternatively, you can do the above on a single line:</p>

<pre>  $soap-&gt;proxy('http://localhost/',
               cookie_jar =&gt; HTTP::Cookies-&gt;new(ignore_discard =&gt; 1));
</pre>
<p>Cookies will be taken from the response and provided to the request. You may access and manipulate cookies received, as well as add cookies of your own by using the &quot;HTTP::Cookies&quot; interfaces.</p>
<p><i>SSL CERTIFICATE AUTHENTICATION</i></p>
<p>The default SSL implementation for the HTTP client library LWP::UserAgent used by SOAP::Lite is IO::Socket::SSL.</p>
<p>To enable certificate based authentication, you'll have to pass your certificate and key as additional options to the <b>proxy()</b> method like this:</p>

<pre>    $soap-&gt;proxy( $url, ssl_opts =&gt; {
        SSL_cert_file =&gt; 'client-cert.pem',
        SSL_key_file  =&gt; 'client-key.pem'
    });
</pre>
<p>Or you can set them later like this:</p>

<pre>    $soap-&gt;transport-&gt;ssl_opts(
        SSL_cert_file =&gt; 'client-cert.pem',
        SSL_key_file  =&gt; 'client-key.pem'
    );
</pre>
<p>If you're using Crypt::SSLeay, the following applies:</p>
<p>To get certificate authentication working you need to set three environment variables: &quot;HTTPS_CERT_FILE&quot;, &quot;HTTPS_KEY_FILE&quot;, and optionally &quot;HTTPS_CERT_PASS&quot;. This can be done either through the command line, or directly within your Perl script using the $ENV variable:</p>

<pre>  $ENV{HTTPS_CERT_FILE} = 'client-cert.pem';
  $ENV{HTTPS_KEY_FILE}  = 'client-key.pem';
</pre>
<p>These settings are referenced by &quot;Crypt::SSLeay&quot;. Other options (e.g. CA peer verification) can be specified in a similar way. See Crypt::SSLeay documentation for more information.</p>
<p>Please note that you probably should not be using Crypt::SSLeay because it does not perform hostname verification; LWP::UserAgent uses IO::Socket::SSL by default. See also &lt;https://metacpan.org/pod/Crypt::SSLeay#DO-YOU-NEED-Crypt::SSLeay&gt;.</p>
<p>Those who would like to use encrypted keys may find the following thread in the SOAP::Lite newsgroup helpful:</p>
<p>http://groups.yahoo.com/group/soaplite/message/729</p>
<p><i>COMPRESSION</i></p>
<p>SOAP::Lite provides you with the option for enabling compression over the wire using HTTP <i>only</i> in both the server and client contexts, provided that you have Compress::Zlib installed. Compression and decompression is done transparently to your application.</p>
<p>A server will respond with an encoded/compressed message only if the client has asserted that it can accept it (indicated by client sending an &quot;Accept-Encoding&quot; HTTP header with a 'deflate' or '*' value).</p>
<p>&quot;SOAP::Lite&quot; clients all have fallback logic implemented so that if a server doesn't understand the specified encoding (i.e. &quot;Content-Encoding: deflate&quot;) and returns the proper HTTP status code (415 NOT ACCEPTABLE), the client will repeat the request without using encoding/compression. The client will then store this server in a per-session cache, so that all subsequent requests to that server will be transmitted without encoding.</p>
<p>Compression is enabled on the client side by specifying the &quot;compress_threshold&quot; option, and if the size of the current request exceeds that threshold.</p>
<p><b>Client Code Sample</b></p>

<pre>  print SOAP::Lite
    -&gt;uri('http://localhost/My/Parameters')
    -&gt;proxy('http://localhost/', options =&gt; {compress_threshold =&gt; 10000})
    -&gt;echo(1 x 10000)
    -&gt;result;
</pre>
<p>Servers will respond with a compressed message if the &quot;compress_threshold&quot; option has been specified, if the size of the current response exceeds that threshold, and if the calling client transmitted the proper &quot;Accept-Encoding&quot; HTTP Header.</p>
<p><b>Server Code Sample</b></p>

<pre>  my $server = SOAP::Transport::HTTP::CGI
    -&gt;dispatch_to('My::Parameters')
    -&gt;options({compress_threshold =&gt; 10000})
    -&gt;handle;
</pre>
<p>See also: Compress::Zlib</p>
<p><i>SOAP::Transport::HTTP::Client</i></p>
<p>Inherits from: SOAP::Client, LWP::UserAgent (from the LWP package).</p>
<p>With this class, clients are able to use HTTP for sending messages. This class provides just the basic new and send_receive methods. Objects of this class understand the compress_threshold option and use it if the server being communicated to also understands it.</p>
<p>CHANGING THE DEFAULT USERAGENT CLASS</p>
<p>By default, &quot;SOAP::Transport::HTTP::Client&quot; extends &quot;LWP::UserAgent&quot;. But under some circumstances, a user may wish to change the default UserAgent class with their in order to better handle persist connections, or to &quot;LWP::UserAgent::ProxyAny&quot;, for example, which has better Win32/Internet Explorer interoperability.</p>
<p>One can use the code below as an example of how to change the default UserAgent class.</p>

<pre>  use SOAP::Lite;
  use SOAP::Transport::HTTP;
  $SOAP::Transport::HTTP::Client::USERAGENT_CLASS = &quot;My::UserAgent&quot;;
  my $client = SOAP::Lite-&gt;proxy(..)-&gt;uri(..);
  my $som = $client-&gt;myMethod();
</pre>
<p>There is one caveat, however. The UserAgent class you use, <i>MUST</i> also be a subclass of &quot;LWP::UserAgent&quot;. If it is not, then &quot;SOAP::Lite&quot; will issue the following error: &quot;Could not load UserAgent class &lt;USERAGENT CLASS&gt;.&quot;</p>
<p>HTTP-KEEP-ALIVE, TIMEOUTS, AND MORE</p>
<p>Because &quot;SOAP::Transport::HTTP::Client&quot; extends &quot;LWP::UserAgent&quot;, all methods available &quot;LWP::UserAgent&quot; are also available to your SOAP Clients. For example, using &quot;LWP::UserAgent&quot; HTTP keep alive's are accomplished using the following code:</p>

<pre>  my $ua = LWP::UserAgent-&gt;new(
        keep_alive =&gt; 1,
        timeout    =&gt; 30
  );
</pre>
<p>Therefore, the same initialization parameters you would pass to &quot;LWP::UserAgent&quot; can also be passed to your SOAP::Lite client's &quot;proxy&quot; subroutine like so:</p>

<pre>    my $soap = SOAP::Lite
       -&gt;uri($uri)
       -&gt;proxy($proxyUrl,
           timeout =&gt; 30,
           keep_alive =&gt; 1,
         );
</pre>
<p>This is true for all initialization parameters and methods of &quot;LWP::UserAgent&quot;.</p>
<p>METHODS</p>
<dl> 
<dt>http_request</dt> 
<dd>This method gives you access to a prototype of the HTTP Request object that will be transmitted to a SOAP::Server. The actual request used is a copy of that object. <p>Do not use this method for anything else than setting prototypic behaviour for the client object.</p> </dd> 
<dt>http_response</dt> 
<dd>This method gives you access to the HTTP Response object that will be, or was transmitted to a SOAP Server. It returns a HTTP::Response object.</dd>
</dl>
<p><i>SOAP::Transport::HTTP::Server</i></p>
<p>Inherits from: SOAP::Server.</p>
<p>This is the most basic of the HTTP server implementations. It provides the <br/> basic methods, new and handle. The handle method's behavior is defined here, <br/> along with other methods specific to this class. The role of this class is <br/> primarily to act as a superclass for the other HTTP-based server classes.</p>
<dl> 
<dt>handle</dt> 
<dd> <pre>    $server-&gt;handle;
    </pre> <p>Expects the request method to have been used to associate a HTTP::Request object with the server object prior to being called. This method retrieves that object reference to get at the request being handled.</p> </dd> 
<dt>request(<i>optional value</i>)</dt> 
<dd> <pre>    $server-&gt;request($req_object)
    </pre> <p>Gets or sets the HTTP::Request object reference that the server will process within the handle method.</p> </dd> 
<dt>response(<i>optional value</i>)</dt> 
<dd> <pre>    $server-&gt;response(HTTP::Response-&gt;new(...));
    </pre> <p>Gets or sets the HTTP::Response object reference that the server has prepared for sending back to the client.</p> </dd> 
<dt>make_response(<i>code</i>, <i>body</i>)</dt> 
<dd> <pre>    $server-&gt;make_response(200, $body_xml);
    </pre> <p>Constructs and returns an object of the HTTP::Response class, using the response code and content provided.</p> </dd> 
<dt>make_fault(<i>fault arguments</i>)</dt> 
<dd> <pre>    $server-&gt;response($server-&gt;make_fault(@data));
    </pre> <p>Creates a HTTP::Response object reference using a predefined HTTP response code to signify that a fault has occurred. The arguments are the same as those for the make_fault method of the SOAP::Server class.</p> </dd> 
<dt>product_tokens</dt> 
<dd>This method takes no arguments and simply returns a string identifying the elements of the server class itself. It is similar to the product_tokens methods in the HTTP::Daemon and Apache classes.</dd>
</dl>
<p><i>SOAP::Transport::HTTP::CGI</i></p>
<p>Inherits from: SOAP::Transport::HTTP::Server.</p>
<p>This class is a direct subclass of SOAP::Transport::HTTP::Server and defines no additional methods. It includes logic in its implementation of the handle method that deals with the request headers and parameters specific to a CGI environment.</p>
<p>EXAMPLE CGI</p>
<p>The following code sample is a CGI based Web Service that converts celsius to fahrenheit:</p>

<pre>    #!/usr/bin/perl
    use SOAP::Transport::HTTP;
    SOAP::Transport::HTTP::CGI
      -&gt;dispatch_to('C2FService')
      -&gt;handle;
    BEGIN {
      package C2FService;
      use vars qw(@ISA);
      @ISA = qw(Exporter SOAP::Server::Parameters);
      use SOAP::Lite;
      sub c2f {
        my $self = shift;
        my $envelope = pop;
        my $temp = $envelope-&gt;dataof(&quot;//c2f/temperature&quot;);
        return SOAP::Data-&gt;name('convertedTemp' =&gt; (((9/5)*($temp-&gt;value)) + 32));
      }
    }
</pre>
<p>EXAMPLE APACHE::REGISTRY USAGE</p>
<p>Using a strictly CGI based Web Service has certain performance drawbacks. Running the same CGI under the Apache::Registery system has certain performance gains.</p>
<p><b>httpd.conf</b></p>

<pre>  Alias /mod_perl/ &quot;/Your/Path/To/Deployed/Modules&quot;
  &lt;Location /mod_perl&gt;
    SetHandler perl-script
    PerlHandler Apache::Registry
    PerlSendHeader On
    Options +ExecCGI
  &lt;/Location&gt;
</pre>
<p><b>soap.cgi</b></p>

<pre>  use SOAP::Transport::HTTP;
  SOAP::Transport::HTTP::CGI
    -&gt;dispatch_to('/Your/Path/To/Deployed/Modules', 'Module::Name', 'Module::method')
    -&gt;handle;
</pre>
<p><i>WARNING: Dynamic deployments with </i><i>&quot;Apache::Registry&quot;</i><i> will fail because the module will be only loaded dynamically the first time. Subsequent calls will produce &quot;denied access&quot; errors because once the module is already in memory </i><i>&quot;SOAP::Lite&quot;</i><i> will bypass dynamic deployment. To work around this, simply specify both the full PATH and MODULE name in </i><i>&quot;dispatch_to()&quot;</i><i> and the module will be loaded dynamically, but will then work as if under static deployment. See </i><i>examples/server/soap.mod_cgi</i><i> as an example.</i></p>
<p><i>SOAP::Transport::HTTP::Daemon</i></p>
<p>Inherits from: SOAP::Transport::HTTP::Server.</p>
<p>The SOAP::Transport::HTTP::Daemon class encapsulates a reference to an object of the HTTP::Daemon class (from the LWP package). The class catches methods that aren't provided locally or by the superclass and attempts to call them on the HTTP::Daemon object. Thus, all methods defined in the documentation for that class are available to this class as well. Any that conflict with methods in SOAP::Transport::HTTP::Server (such as product_tokens) go to the superclass. Additionally, the behavior of the handle method is specific to this class:</p>
<dl> 
<dt>handle</dt> 
<dd>When invoked, this method enters into the typical accept loop in which it waits for a request on the socket that the daemon object maintains and deals with the content of the request. When all requests from the connection returned by the accept method of the HTTP::Daemon object have been processed, this method returns.</dd>
</dl>
<p>REUSING SOCKETS ON RESTART</p>
<p>Often when implementing an HTTP daemon, sockets will get tied up when you try to restart the daemon server. This prevents the server from restarting. Often users will see an error like &quot;Cannot start server: port already in use.&quot; To circumvent this, instruct SOAP::Lite to reuse open sockets using &quot;Reuse =&gt; 1&quot;:</p>

<pre>  my $daemon = SOAP::Transport::HTTP::Daemon
                  -&gt; new (LocalPort =&gt; 80000, Reuse =&gt; 1)
</pre>
<p>EXAMPLE DAEMON SERVER</p>

<pre>  use SOAP::Transport::HTTP;
  # change LocalPort to 81 if you want to test it with soapmark.pl
  my $daemon = SOAP::Transport::HTTP::Daemon
    -&gt; new (LocalAddr =&gt; 'localhost', LocalPort =&gt; 80)
    # specify list of objects-by-reference here
    -&gt; objects_by_reference(qw(My::PersistentIterator My::SessionIterator My::Chat))
    # specify path to My/Examples.pm here
    -&gt; dispatch_to('/Your/Path/To/Deployed/Modules', 'Module::Name', 'Module::method')
  ;
  print &quot;Contact to SOAP server at &quot;, $daemon-&gt;url, &quot;\n&quot;;
  $daemon-&gt;handle;
</pre>
<p><i>SOAP::Transport::HTTP::Apache</i></p>
<p>Inherits from: SOAP::Transport::HTTP::Server.</p>
<p>This class provides an integration of the SOAP::Server base class with the mod_perl extension for Apache. To work as a location handler, the package provides a method called handler, for which handle is made an alias. The new method isn't functionally different from the superclass. Here are the other methods provided by this class:</p>
<dl> 
<dt>handler(<i>Apache request</i>)</dt> 
<dd> <pre>    $server-&gt;handler($r)
    </pre> <p>Defines the basis for a location handler in the mod_perl fashion. The method expects an Apache request object as the parameter, from which it pulls the body of the request and calls the superclass handle method.</p> <p>Note that in this class, the local method named handle is aliased to this method.</p> </dd> 
<dt>configure(<i>Apache request</i>)</dt> 
<dd> <pre>    $server-&gt;configure(Apache-&gt;request);
    </pre> <p>Per-location configuration information can be provided to the server object using the Apache DirConfig directive and calling this method on the object itself. When invoked, the method reads the directory configuration information from Apache and looks for lines of the form:</p>  <pre>    method =&gt; param
    </pre> <p>Each line that matches the pattern is regarded as a potential method to call on the server object, with the remaining token taken as the parameter to the method. Methods that take hash references as arguments may be specified as:</p>  <pre>    method =&gt; key =&gt; param, key =&gt; param
    </pre> <p>The key/value pairs will be made into a hash reference on demand. If the server object doesn't recognize the named method as valid, it ignores the line.</p> </dd>
</dl>
<p>EXAMPLE APACHE MOD_PERL SERVER</p>
<p>See <i>examples/server/Apache.pm</i> and Apache::SOAP for more information.</p>
<p><b>httpd.conf</b></p>

<pre>  &lt;Location /soap&gt;
    SetHandler perl-script
    PerlHandler SOAP::Apache
    PerlSetVar options &quot;compress_threshold =&gt; 10000&quot;
  &lt;/Location&gt;
</pre>
<p><b>SOAP::Apache.pm</b></p>

<pre>  package SOAP::Apache;
  use SOAP::Transport::HTTP;
  my $server = SOAP::Transport::HTTP::Apache
    -&gt;dispatch_to('/Your/Path/To/Deployed/Modules', 'Module::Name', 'Module::method');
  sub handler { $server-&gt;handler(@_) }
  1;
</pre>
<p>See also Apache::SOAP.</p>
<p><i>SOAP::Transport::HTTP::FCGI</i></p>
<p>Inherits from: SOAP::Transport::HTTP::CGI.</p>
<p>This is an extension of the SOAP::Transport::HTTP::CGI that implements the differences needed for the FastCGI protocol. None of the methods are functionally different.</p> <h3>SOAP::Transport::IO</h3>
<p>The SOAP::Transport::IO-based class allows for a sort of I/O proxying by allowing the application to configure what files or filehandles are used. This module supplies only a server class.</p>
<p><i>SOAP::Transport::IO::Server</i></p>
<p>Inherits from: SOAP::Server.</p>
<p>The server class defined here inherits all methods from SOAP::Server, and adds two additional methods specific to the nature of the class:</p>
<dl> 
<dt>in</dt> 
<dd> <pre>    $server-&gt;in(IO::File-&gt;new($file));
    </pre> <p>Gets or sets the current filehandle being used as the input source.</p> </dd> 
<dt>out</dt> 
<dd> <pre>    $server-&gt;out(\*STDERR);
    </pre> <p>Gets or sets the filehandle being used as the output destination.</p> </dd>
</dl> <h3>SOAP::Transport::LOCAL</h3>
<p>The SOAP::Transport::LOCAL module is designed to provide a no-transport client class for tracing and debugging communications traffic. It links SOAP::Client and SOAP::Server so that the same object that &quot;sends&quot; the request also &quot;receives&quot; it.</p>
<p><i>SOAP::Transport::LOCAL::Client</i></p>
<p>Inherits from: SOAP::Client, SOAP::Server. The implementations of the new and send_receive methods aren't noticeably different in their interface. Their behavior warrants description, however:</p>
<dl> 
<dt>new</dt> 
<dd>When the constructor creates a new object of this class, it sets up a few things beyond the usual SOAP::Client layout. The is_success method is set to a default value of 1. The dispatch_to method inherited from SOAP::Server is called with the current value of the global array @INC, allowing the client to call any methods that can be found in the current valid search path. And as with most of the constructors in this module, the optional key/value pairs are treated as method names and parameters.</dd> 
<dt>send_receive</dt> 
<dd>The implementation of this method simply passes the envelope portion of the input data to the handle method of SOAP::Server. While no network traffic results (directly) from this, it allows for debug signals to be sent through the SOAP::Trace facility.</dd>
</dl> <h3>SOAP::Transport::MAILTO</h3>
<p>This transport class manages SMTP-based sending of messages from a client perspective. It doesn't provide a server class. The class gets selected when a client object passes a URI to proxy or endpoint that starts with the characters, mailto:.</p>
<p><i>SOAP::Transport::MAILTO::Client</i></p>
<p>Inherits from: SOAP::Client.</p>
<p>The client class for this protocol doesn't define any new methods. The constructor functions in the same style as the others class constructors. The functionality of the send_receive method is slightly different from other classes, however.</p>
<p>When invoked, the send_receive method uses the MIME::Lite package to encapsulate and transmit the message. Because mail messages are one-way communications (the reply being a separate process), there is no response message to be returned by the method. Instead, all the status-related attributes (code, message, status, is_success) are set, and no value is explicitly returned.</p> <h3>SOAP::Transport::POP3</h3>
<p>POP3 support is limited to a server implementation. Just as the MAILTO class detailed earlier operates by sending requests without expecting to process a response, the server described here accepts request messages and dispatches them without regard for sending a response other than that which POP3 defines for successful delivery of a message.</p>
<p><i>SOAP::Transport::POP3::Server</i></p>
<p>Inherits from: SOAP::Server.</p>
<p>The new method of this class creates an object of the Net::POP3 class to use internally for polling a specified POP3 server for incoming messages. When an object of this class is created, it expects an endpoint to be specified with a URI that begins with the characters pop:// and includes user ID and password information as well as the hostname itself.</p>
<p>The handle method takes the messages present in the remote mailbox and passes them (one at a time) to the superclass handle method. Each message is deleted after being routed. All messages in the POP3 mailbox are presumed to be SOAP messages.</p>
<p>Methods for the Net::POP3 object are detected and properly routed, allowing operations such as $server-&gt;ping( ).</p>
<p>This means that the endpoint string doesn't need to provide the user ID and password because the login method from the POP3 API may be used directly.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Special thanks to O'Reilly publishing which has graciously allowed SOAP::Lite to republish and redistribute large excerpts from <i>Programming Web Services with Perl</i>, mainly the SOAP::Lite reference found in Appendix B.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2004 Paul Kulchenko. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<p>Paul Kulchenko (paulclinger@yahoo.com)</p>
<p>Randy J. Ray (rjray@blackperl.com)</p>
<p>Byrne Reese (byrne@majordojo.com)</p>
