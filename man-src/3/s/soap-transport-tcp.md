---
title: "SOAP::Transport::TCP(3)"
name: "soap-transport-tcp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-transport-tcp/"
description: "SOAP::Transport::TCP – TCP Transport Support for SOAP::Lite"
---

<p>SOAP::Transport::TCP – TCP Transport Support for SOAP::Lite</p> <h3>SOAP::Transport::TCP</h3>
<p>The classes provided by this module implement direct TCP/IP communications methods for both clients and servers.</p>
<p>The connections don't use HTTP or any other higher-level protocol. These classes are selected when the client or server object being created uses an endpoint URI that starts with tcp://. Both client and server classes support using Secure Socket Layer if it is available. If any of the parameters to a new method from either of the classes begins with SSL_ (such as SSL_server in place of Server), the class attempts to load the IO::Socket::SSL package and use it to create socket objects.</p>
<p>Both of the following classes catch methods that are intended for the socket objects and pass them along, allowing calls such as $client-&gt;accept( ) without including the socket class in the inheritance tree.</p>
<p><i>SOAP::Transport::TCP::Client</i></p>
<p>Inherits from: SOAP::Client.</p>
<p>The TCP client class defines only two relevant methods beyond new and send_receive. These methods are:</p>
<dl> 
<dt>SSL(<i>optional new boolean value</i>)</dt> 
<dd> <pre>    if ($client-&gt;SSL) # Execute only if in SSL mode
    </pre> <p>Reflects the attribute that denotes whether the client object is using SSL sockets for communications.</p> </dd> 
<dt>io_socket_class</dt> 
<dd> <pre>    ($client-&gt;io_socket_class)-&gt;new(%options);
    </pre> <p>Returns the name of the class to use when creating socket objects for internal use in communications. As implemented, it returns one of IO::Socket::INET or IO::Socket::SSL, depending on the return value of the previous SSL method.</p> </dd>
</dl>
<p>If an application creates a subclass that inherits from this client class, either method is a likely target for overloading.</p>
<p>The new method behaves identically to most other classes, except that it detects the presence of SSL-targeted values in the parameter list and sets the SSL method appropriately if they are present.</p>
<p>The send_receive method creates a socket of the appropriate class and connects to the configured endpoint. It then sets the socket to nonblocking I/O, sends the message, shuts down the client end of the connection (preventing further writing), and reads the response back from the server. The socket object is discarded after the response and appropriate status codes are set on the client object.</p>
<p><i>SOAP::Transport::TCP::Server</i></p>
<p>Inherits from: SOAP::Server.</p>
<p>The server class also defines the same two additional methods as in the client class:</p>
<dl> 
<dt>SSL(<i>optional new boolean value</i>)</dt> 
<dd> <pre>    if ($client-&gt;SSL) # Execute only if in SSL mode
    </pre> <p>Reflects the attribute that denotes whether the client object is using SSL sockets for communications.</p> </dd> 
<dt>io_socket_class</dt> 
<dd> <pre>    ($client-&gt;io_socket_class)-&gt;new(%options);
    </pre> <p>Returns the name of the class to use when creating socket objects for internal use in communications. As implemented, it returns one of IO::Socket::INET or IO::Socket::SSL, depending on the return value of the previous SSL method. The new method also manages the automatic selection of SSL in the same fashion as the client class does.</p> <p>The handle method in this server implementation isn't designed to be called once with each new request. Rather, it is called with no arguments, at which time it enters into an infinite loop of waiting for a connection, reading the request, routing the request and sending back the serialized response. This continues until the process itself is interrupted by an untrapped signal or similar means.</p> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2004 Paul Kulchenko. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<p>Written by Paul Kulchenko.</p>
<p>Split from SOAP::Lite and SOAP-Transport-TCP packaging by Martin Kutter</p>
