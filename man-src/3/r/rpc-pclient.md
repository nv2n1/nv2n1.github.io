---
title: "RPC::pClient(3)"
name: "rpc-pclient"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc-pclient/"
description: "RPC::pClient – Perl extension for writing pRPC clients"
---

<p>RPC::pClient – Perl extension for writing pRPC clients</p> <h2>SYNOPSIS</h2>
<pre><code>  use RPC::pClient;
  $sock = IO::Socket::INET-&gt;new('PeerAddr' =&gt; 'joes.host.de',
                                'PeerPort' =&gt; 2570,
                                'Proto' =&gt; 'tcp');
  $connection = new RPC::pClient('sock' =&gt; $sock,
                                 'application' =&gt; 'My App',
                                 'version' =&gt; '1.0',
                                 'user' =&gt; 'joe',
                                 'password' =&gt; 'hello!');</code></pre><h2>DESCRIPTION</h2>
<p>pRPC (Perl RPC) is a package that simplifies the writing of Perl based client/server applications. RPC::pServer is the package used on the server side, and you guess what RPC::pClient is for. See <b>RPC::pClient</b>(3) for this part.</p>
<p>pRPC works by defining a set of of functions that may be executed by the client. For example, the server might offer a function &quot;multiply&quot; to the client. Now a function call</p>

<pre>    @result = $con-&gt;Call('multiply', $a, $b);
</pre>
<p>on the client will be mapped to a corresponding call</p>

<pre>    multiply($con, $data, $a, $b);
</pre>
<p>on the server. (See the <i>funcTable</i> description below for $data.) The function calls result will be returned to the client and stored in the array @result. Simple, eh? :-)</p> <h3>Client methods</h3>
<dl> 
<dt>new</dt> 
<dd>The client constructor. Returns a client object or an error string, thus you typically use it like this:  <pre>    $client = RPC::pClient-&gt;new ( ... );
    if (!ref($client)) {
        print STDERR &quot;Error while creating client object: $client\n&quot;;
    } else {
        # Do real stuff
        ...
    }
    </pre> </dd> 
<dt>Call</dt> 
<dd>calls a function on the server; the arguments are a function name, followed by function arguments. It returns the function results, if successful. After executing <b>Call()</b> you should always check the <i>error</i> attribute: An empty string indicates success. Thus the equivalent to  <pre>    $c = Add($a, $b)
    # Use $c
    ...
    </pre> <p>is</p>  <pre>    $c = $client-&gt;Call(&quot;Add&quot;, $a, $b);
    if ($client-&gt;error) {
        # Do something in case of error
        ...
    } else {
        # Use $c
        ...
    }
    </pre> </dd> 
<dt>CallInt</dt> 
<dd>Similar to and internally used by <i>Call</i>. Receives the same arguments, but the result is prepended by a status value: If this status value is TRUE, then all went fine and the following result array is valid. Otherwise an error occurred and the error message follows immediately after the status code. Example:  <pre>    my($status, @result) = $client-&gt;CallInt(&quot;Add&quot;, $a, $b);
    if (!$status) {
        #  Do something in case of error
        my $errmsg = shift @result  ||  &quot;Unknown error&quot;;
        ...
    } else {
        ...
    }
    </pre> </dd> 
<dt>Encrypt</dt> 
<dd>This method can be used to get or set the <i>cipher</i> attribute, thus the encryption mode. If the method is passed an argument, the argument will be used as the new encryption mode. ('undef' for no encryption.) In either case the current encryption mode will be returned. Example:  <pre>    # Get the current encryption mode
    $mode = $server-&gt;Encrypt();
    # Currently disable encryption
    $server-&gt;Encrypt(undef);
    # Switch back to the old mode
    $server-&gt;Encrypt($mode);
    </pre> </dd>
</dl> <h3>Client attributes</h3>
<p>Client attributes will typically be supplied with the &quot;new&quot; constructor.</p>
<dl> 
<dt>sock</dt> 
<dd>An object of type IO::Socket, which should be connected to the server.</dd> 
<dt>cipher</dt> 
<dd>This attribute can be used to add encryption quite easily. pRPC is not bound to a certain encryption method, but to a block encryption API. The attribute is an object supporting the methods <i>blocksize</i>, <i>encrypt</i> and <i>decrypt</i>. For example, the modules Crypt::DES and Crypt::IDEA support such an interface. <p>Note that you can set or remove encryption on the fly (putting &quot;undef&quot; as attribute value will stop encryption), but you have to be sure, that both sides change the encryption mode.</p> <p>Do <b>not</b> modify this attribute directly, use the <i>encrypt</i> method instead! However, it is legal to pass the attribute to the constructor.</p> <p>Example:</p>  <pre>    use Crypt::DES;
    $crypt = DES-&gt;new(pack(&quot;H*&quot;, &quot;0123456789abcdef&quot;));
    $client-&gt;Encrypt($crypt);
    # or, to stop encryption
    $client-&gt;Encrypt(undef);
    </pre> </dd> 
<dt>application</dt> 
 
<dt>version</dt> 
 
<dt>user</dt> 
 
<dt>password</dt> 
<dd>it is part of the pRPC authorization process, that the client must obeye a login procedure where he will pass an application name, a protocol version and optionally a user name and password. You do not care for that (except passing the right values, of course :-), this is done within the client constructor.</dd> 
<dt>io</dt> 
<dd>this attribute is the Storable object created for communication with the server. You may use this, for example, when you want to change the encryption mode with <b>Storable::Encrypt()</b>. See <b><a href="/docs/linux/man/3-storable/">Storable</a></b>(3).</dd>
</dl> <h2>EXAMPLE</h2>
<pre>    #!/usr/local/bin/perl -T
    use 5.0004;               # Yes, this really *is* required.
    use strict;               # Always a good choice.
    use IO::Socket();
    use RPC::pClient;
    # Constants
    my $MY_APPLICATION = &quot;Test Application&quot;;
    my $MY_VERSION = 1.0;
    my $MY_USER = &quot;foo&quot;;
    my $MY_PASSWORD = &quot;bar&quot;;
    # Connect to the server
    my $sock = IO::Socket::INET-&gt;new('PeerAddr' =&gt; 'joes.host.de',
                                     'PeerPort' =&gt; 5000,
                                     'Proto' =&gt; 'tcp');
    if (!defined($sock)) {
        die &quot;Cannot connect: $!\n&quot;;
    }
    # Login procedure
    my $client = RPC::pClient-&gt;new('sock' =&gt; $sock,
                                   'application' =&gt; $MY_APPLICATION,
                                   'version' =&gt; $MY_VERSION,
                                   'user' =&gt; $MY_USER,
                                   'password' =&gt; $MY_PASSWORD);
    if (!ref($client)) {
        die &quot;Cannot create client: $client\n&quot;;
    }
    # Call multiply function
    my $a = $client-&gt;Call(&quot;multiply&quot;, 3, 4);
    if ($client-&gt;error) {
        die &quot;An error occurred while multiplying: $a\n&quot;;
    }
</pre> <h2>AUTHOR</h2>
<p>Jochen Wiedmann, wiedmann@neckar-alb.de</p> <h2>SEE ALSO</h2>
<p><b>pRPC::Server</b>(3), <b><a href="/docs/linux/man/3-storable/">Storable</a></b>(3), <b>Sys::Syslog</b>(3)</p>
<p>For an example application, see <b>DBD::pNET</b>(3).</p>
