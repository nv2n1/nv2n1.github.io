---
title: "Net::XMPP::Client(3)"
name: "net-xmpp-client"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-xmpp-client/"
description: "Net::XMPP::Client – XMPP Client Module"
---

<p>Net::XMPP::Client – XMPP Client Module</p> <h2>SYNOPSIS</h2>
<pre><code>Net::XMPP::Client is a module that provides a developer easy access to the Extensible Messaging and Presence Protocol (XMPP).</code></pre><h2>DESCRIPTION</h2>
<p>Client.pm uses Protocol.pm to provide enough high level APIs and automation of the low level APIs that writing an XMPP Client in Perl is trivial. For those that wish to work with the low level you can do that too, but those functions are covered in the documentation for each module.</p>
<p>Net::XMPP::Client provides functions to connect to an XMPP server, login, send and receive messages, set personal information, create a new user account, manage the roster, and disconnect. You can use all or none of the functions, there is no requirement.</p>
<p>For more information on how the details for how Net::XMPP is written please see the help for Net::XMPP itself.</p>
<p>For a full list of high level functions available please see Net::XMPP::Protocol.</p> <h3>Basic Functions</h3>
<pre>    use Net::XMPP;
    $Con = Net::XMPP::Client-&gt;new();
    $Con-&gt;SetCallbacks(...);
    $Con-&gt;Execute(hostname=&gt;&quot;jabber.org&quot;,
                  username=&gt;&quot;bob&quot;,
                  password=&gt;&quot;XXXX&quot;,
                  resource=&gt;&quot;Work&quot;
                 );
</pre>
<p>For the list of available functions see Net::XMPP::Protocol.</p>

<pre>  $Con-&gt;Disconnect();
</pre>  <h2>Basic Functions</h2> <h3>new</h3>
<pre>    new(debuglevel=&gt;0|1|2,
        debugfile=&gt;string,
        debugtime=&gt;0|1)
</pre>
<p>creates the Client object. debugfile should be set to the path for the debug log to be written. If set to &quot;stdout&quot; then the debug will go there. debuglevel controls the amount of debug. For more information about the valid setting for debuglevel, debugfile, and debugtime see Net::XMPP::Debug.</p> <h3>Connect</h3>
<pre>    Connect(hostname=&gt;string,
            port=&gt;integer,
            timeout=&gt;int,
            connectiontype=&gt;string,
            tls=&gt;0|1,
            srv=&gt;0|1,
            componentname=&gt;string)
</pre>
<p>opens a connection to the server listed in the hostname (default localhost), on the port (default 5222) listed, using the connectiontype listed (default tcpip). The two connection types available are:</p>

<pre>  tcpip  standard TCP socket
  http   TCP socket, but with the
         headers needed to talk
         through a web proxy
</pre>
<p>If you specify tls, then it TLS will be used if it is available as a feature.</p>
<p>If srv is specified AND Net::DNS is installed and can be loaded, then an SRV query is sent to srv.hostname and the results processed to replace the hostname and port. If the lookup fails, or Net::DNS cannot be loaded, then hostname and port are left alone as the defaults.</p>
<p>Alternatively, you may manually specify componentname as the domain portion of the jid and leave hostname set to the actual hostname of the XMPP server.</p> <h3>Execute</h3>
<pre>    Execute(hostname=&gt;string,       
            port=&gt;int,              
            tls=&gt;0|1,               
            username=&gt;string,       
            password=&gt;string,       
            resource=&gt;string,       
            register=&gt;0|1,          
            connectiontype=&gt;string, 
            connecttimeout=&gt;string, 
            connectattempts=&gt;int,   
            connectsleep=&gt;int,      
            processtimeout=&gt;int)
</pre>
<p>Generic inner loop to handle connecting to the server, calling Process, and reconnecting if the connection is lost. There are five callbacks available that are called at various places:</p>

<pre> onconnect - when the client has
             made a connection.
 onauth - when the connection is
          made and user has been
          authed.  Essentially,
          this is when you can
        start doing things
        as a Client.  Like
        send presence, get your
        roster, etc...
  onprocess - this is the most
              inner loop and so
              gets called the most.
              Be very very careful
              what you put here
              since it can
              *DRASTICALLY* affect
              performance.
  ondisconnect - when the client
                 disconnects from
                 the server.
  onexit - when the function gives
           up trying to connect and
           exits.
</pre>
<p>The arguments are passed straight on to the Connect function, except for connectattempts and connectsleep. connectattempts is the number of times that the Component should try to connect before giving up. -1 means try forever. The default is -1. connectsleep is the number of seconds to sleep between each connection attempt.</p>
<p>If you specify register=&gt;1, then the Client will attempt to register the sepecified account for you, if it does not exist.</p> <h3>Process</h3>
<pre>    Process(integer)
</pre>
<p>takes the timeout period as an argument. If no timeout is listed then the function blocks until a packet is received. Otherwise it waits that number of seconds and then exits so your program can continue doing useful things. NOTE: This is important for GUIs. You need to leave time to process GUI commands even if you are waiting for packets. The following are the possible return values, and what they mean:</p>

<pre>    1   - Status ok, data received.
    0   - Status ok, no data received.
  undef - Status not ok, stop processing.
</pre>
<p>IMPORTANT: You need to check the output of every Process. If you get an undef then the connection died and you should behave accordingly.</p> <h3>Disconnect</h3>
<pre>    Disconnect()
</pre>
<p>closes the connection to the server.</p> <h3>Connected</h3>
<pre>    Connected()
</pre>
<p>returns 1 if the Transport is connected to the server, and 0 if not.</p> <h2>AUTHOR</h2>
<p>Originally authored by Ryan Eatmon.</p>
<p>Previously maintained by Eric Hacker.</p>
<p>Currently maintained by Darian Anthony Patrick.</p> <h2>COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the LGPL 2.1.</p>
