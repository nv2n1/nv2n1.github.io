---
title: "Net::EPP::Client(3)"
name: "net-epp-client"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-client/"
description: "Net::EPP::Client – a client library for the TLS transport <https://www.rfc-editor.org/rfc/rfc5734.html> of the Extensible Provisioning Protocol (EPP) <https://www.rfc-editor.org/info/std69>."
---

<p>Net::EPP::Client – a client library for the TLS transport &lt;https://www.rfc-editor.org/rfc/rfc5734.html&gt; of the Extensible Provisioning Protocol (EPP) &lt;https://www.rfc-editor.org/info/std69&gt;.</p> <h2>SYNOPSIS</h2>
<pre><code>        #!/usr/bin/perl
        use Net::EPP::Client;
        use strict;
        my $epp = Net::EPP::Client-&gt;new('host'  =&gt; 'epp.nic.tld');
        my $greeting = $epp-&gt;connect;
        $epp-&gt;send_frame('login.xml');
        my $answer = $epp-&gt;get_frame;
        my $answer = $epp-&gt;request('&lt;epp&gt;&lt;logout /&gt;&lt;/epp&gt;');</code></pre><h2>DESCRIPTION</h2>
<p>RFC 5743 &lt;https://www.rfc-editor.org/rfc/rfc5734.html&gt; defines a TCP- (and TLS-) based transport model for EPP, and this module implements a client for that model. You can establish and manage EPP connections and send and receive responses over this connection.</p>
<p>&quot;Net::EPP::Client&quot; is a low-level EPP client. If you are writing applications, you should use Net::EPP::Simple instead.</p> <h2>CONSTRUCTOR</h2>
<pre>        my $epp = Net::EPP::Client-&gt;new(%PARAMS);
</pre>
<p>The constructor method creates a new EPP client object. It accepts a number of parameters:</p>
<ul> <li>&quot;host&quot; <p>MANDATORY. Specifies the computer to connect to. This may be a DNS hostname or an IP address. If a hostname is provided, IPv6 will be used if available.</p> </li> <li>&quot;port&quot; <p>OPTIONAL. Specifies the TCP port to connect to. This defaults to 700.</p> </li> <li>&quot;ssl&quot; <p>OPTIONAL. If the value of this parameter is false, then a plaintext connection will be created. Otherwise, IO::Socket::SSL will be used to provide an encrypted connection.</p> </li> <li>&quot;frames&quot; <p>DEPRECATED. If the value of this parameter is false, then the request() and get_frame() methods (see below) will return strings instead of &quot;Net::EPP::Frame::Response&quot; objects.</p> </li>
</ul> <h2>METHODS</h2> <h3>CONNECTING TO A SERVER</h3>
<pre>        my $greeting = $epp-&gt;connect(%PARAMS);
</pre>
<p>This method establishes the TCP connection. You can use the %PARAMS hash to specify arguments that will be passed on to the constructors for IO::Socket::IP (such as a timeout) or IO::Socket::SSL (such as certificate information). Which of these modules will be used is determined by the &quot;ssl&quot; parameter that was provided when instantiating the object. See the relevant manpage for examples.</p>
<p>This method will croak() if connection fails, so be sure to use eval() if you want to catch the error.</p>
<p>By default, the return value for connect() will be the EPP &lt;greeting&gt; frame returned by the server. Please note that the same caveat about blocking applies to this method as to get_frame() (see below).</p>
<p>If you want to get the greeting yourself, set $params{no_greeting} to 1.</p>
<p>If TLS is enabled, then you can use %params to configure a client certificate and/or server certificate validation behaviour.</p> <h3>COMMUNICATING WITH THE SERVER</h3>
<pre>        my $answer = $epp-&gt;request($question);
</pre>
<p>This is a simple wrapper around get_frame() and send_frame() (see below). This method accepts a &quot;question&quot; frame as an argument, sends it to the server, and then returns the next frame the server sends back.</p> <h3>GETTING A FRAME FROM THE SERVER</h3>
<pre>        my $frame = $epp-&gt;get_frame;
</pre>
<p>This method returns an EPP response frame from the server. This will be a Net::EPP::Frame::Response object unless the &quot;frames&quot; argument to the constructor was false, in which case it will be a string containing a blob of XML.</p>
<p><b>Important Note</b>: this method will block your program until it receives the full frame from the server. That could be a bad thing for your program, so you might want to consider using the alarm() function to apply a timeout, like so:</p>

<pre>        my $timeout = 10; # ten seconds
        eval {
                local $SIG{ALRM} = sub { die &quot;alarm\n&quot; };
                alarm($timeout);
                my $frame = $epp-&gt;get_frame;
                alarm(0);
        };
        if ($@ ne '') {
                alarm(0);
                print &quot;timed out\n&quot;;
        }
</pre>
<p>If the connection to the server closes before the response can be received, or the server returned a mal-formed frame, this method will croak().</p> <h3>SENDING A FRAME TO THE SERVER</h3>
<pre>        $epp-&gt;send_frame($frame);
</pre>
<p>This sends a request frame to the server. $frame may be one of:</p>
<ul> <li>a scalar containing XML</li> <li>a scalar containing a filename</li> <li>an XML::LibXML::Document object (or an instance of a subclass)</li> <li>an XML::DOM::Document object (or an instance of a subclass)</li>
</ul> <h3>DISCONNECTING FROM THE SERVER</h3>
<pre>        $epp-&gt;disconnect;
</pre>
<p>This closes the connection. An EPP server should always close a connection after a &lt;logout&gt; frame has been received and acknowledged; this method is provided to allow you to clean up on the client side, or close the connection out of sync with the server.</p>

<pre>    $connected = $epp-&gt;connected;
</pre>
<p>Returns a boolean if &quot;Net::EPP::Simple&quot; has a connection to the server. Note that this connection might have dropped, use ping() to test it.</p>

<pre>    $socket = $epp-&gt;connection;
</pre>
<p>Returns the underlying socket.</p> <h2>COPYRIGHT</h2>
<p>This module is (c) 2008 - 2023 CentralNic Ltd and 2024 Gavin Brown. This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
