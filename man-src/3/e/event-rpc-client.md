---
title: "Event::RPC::Client(3)"
name: "event-rpc-client"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-rpc-client/"
description: "Event::RPC::Client – Client API to connect to Event::RPC Servers"
---

<p>Event::RPC::Client – Client API to connect to Event::RPC Servers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Event::RPC::Client;
  my $rpc_client = Event::RPC::Client-&gt;new (
    #-- Required arguments
    host =&gt; "localhost",    # or "unix/" for Unix Domain socket
    port =&gt; 5555,           # or path to Unix Domain socket
    #-- Optional arguments
    classes   =&gt; [ "Event::RPC::Test" ],
    class_map =&gt; { "Event::RPC::Test" =&gt; "My::Event::RPC::Test" },
    ssl         =&gt; 1,
    ssl_ca_file =&gt; "some/ca.crt",
    ssl_ca_path =&gt; "some/ca/dir",
    ssl_opts    =&gt; { SSL_verifycn_name =&gt; 'server-hostname' },
    timeout     =&gt; 10,
    auth_user =&gt; "fred",
    auth_pass =&gt; Event::RPC-&gt;crypt("fred",$password),
    insecure_msg_fmt_ok =&gt; 1,
    error_cb =&gt; sub {
      my ($client, $error) = @_;
      print "An RPC error occurred: $error\n";
      $client-&gt;disconnect;
      exit;
    },
  );
  $rpc_client-&gt;set_max_packet_size(2*1024*1024*1024);
  $rpc_client-&gt;connect;
  
  #-- And now use classes and methods to which the
  #-- server allows access via RPC, here My::TestModule
  #-- from the Event::RPC::Server manpage SYNPOSIS.
  my $obj = My::TestModule-&gt;new( data =&gt; "foobar" );
  print "obj says hello: ".$obj-&gt;hello."\n";
  $obj-&gt;set_data("new foobar");
  print "updated data: ".$obj-&gt;get_data."\n";
  $rpc_client-&gt;disconnect;</code></pre><h2>DESCRIPTION</h2>
<p>Use this module to write clients accessing objects and methods exported by a Event::RPC driven server.</p>
<p>Just connect to the server over the network, optionally with SSL and user authentication, and then simply use the exported classes and methods like having them locally in the client.</p>
<p>General information about the architecture of Event::RPC driven applications is collected in the Event::RPC manpage.</p>
<p>The following documentation describes the client connection options in detail.</p> <h2>CONFIGURATION OPTIONS</h2>
<p>You need to specify at least the server hostname and TCP port to connect a Event::RPC server instance. If the server requires a SSL connection or user authentication you need to supply the corresponding options as well, otherwise connecting will fail.</p>
<p>All options described here may be passed to the <b>new()</b> constructor of Event::RPC::Client. As well you may set or modify them using set_OPTION style mutators, but not after <b>connect()</b> was called! All options may be read using get_OPTION style accessors.</p> <h3>REQUIRED OPTIONS</h3>
<p>These are necessary to connect the server:</p>
<dl> 
<dt><b>host</b></dt> 
<dd>This is the hostname of the server running Event::RPC::Server. Use a IP address or DNS name here. <p>Set &quot;unix/&quot; for Unix Domain socket.</p> </dd> 
<dt><b>port</b></dt> 
<dd>This is the TCP port or Unix Domain socket path the server is listening to.</dd>
</dl> <h3>NETWORK OPTIONS</h3>
<dl> 
<dt><b>timeout</b></dt> 
<dd>Specify a timeout (in seconds), which is applied when connecting the server.</dd>
</dl> <h3>CLASS IMPORT OPTION</h3>
<dl> 
<dt><b>classes</b></dt> 
<dd>This is reference to a list of classes which should be imported into the client. You get a warning if you request a class which is not exported by the server. <p>By default all server classes are imported. Use this feature if your server exports a huge list of classes, but your client doesn't need all of them. This saves memory in the client and connect performance increases.</p> </dd> 
<dt><b>class_map</b></dt> 
<dd>Optionally you can map the class names from the server to a different name on the local client using the <b>class_map</b> hash. <p>This is necessary if you like to use the same classes locally and remotely. Imported classes from the server are by default registered under the same name on the client, so this conflicts with local classes named identically.</p> <p>On the client you access the remote classes under the name assigned in the class map. For example with this map</p>  <pre>  class_map =&gt; { &quot;Event::ExecFlow::Job&quot; =&gt; &quot;_srv::Event::ExecFlow::Job&quot; }
    </pre> <p>you need to write this on the client, if you like to create an object remotely on the server:</p>  <pre>  my $server_job = _srv::Event::ExecFlow::Job-&gt;new ( ... );
    </pre> <p>and this to create an object on the client:</p>  <pre>  my $client_job = Event::ExecFlow::Job-&gt;new ( ... );
    </pre> <p>The server knows nothing of the renaming on client side, so you still write this on the server to create objects there:</p>  <pre>  my $job = Event::ExecFlow::Job-&gt;new ( ... );
    </pre> </dd>
</dl> <h3>SSL OPTIONS</h3>
<p>If the server accepts only SSL connections you need to enable ssl here in the client as well. By default the SSL connection will be established without any peer verification, which makes Man-in-the-Middle attacks possible. If you want to prevent that, you need to set either <b>ssl_ca_file</b> or <b>ssl_ca_path</b> option.</p>
<dl> 
<dt><b>ssl</b></dt> 
<dd>Set this option to 1 to encrypt the network connection using SSL.</dd> 
<dt><b>ssl_ca_file</b></dt> 
<dd>Path to the the Certificate Authority's certificate file (ca.crt), your server key was signed with.</dd> 
<dt><b>ssl_ca_path</b></dt> 
<dd>Path of a directory containing several trusted certificates with a proper index. Please refer to the OpenSSL documentation for details about setting up such a directory.</dd> 
<dt><b>ssl_opts</b></dt> 
<dd>This optional parameter takes a hash reference of options passed to IO::Socket::SSL-&gt;new(...) to have more control over the SSL connection. For example you can set the 'SSL_verifycn_name' here if the server certificate common name doesn't match to the hostname you use to resolve the server IP or use you have to use a static server IP address or something like that.</dd>
</dl> <h3>AUTHENTICATION OPTIONS</h3>
<p>If the server requires user authentication you need to set the following options:</p>
<dl> 
<dt><b>auth_user</b></dt> 
<dd>A valid username.</dd> 
<dt><b>auth_pass</b></dt> 
<dd>The corresponding password, encrypted using Perl's <b>crypt()</b> function, using the username as the salt. <p>Event::RPC has a convenience function for generating such a crypted password, although it's currently just a wrapper around Perl's builtin <b>crypt()</b> function, but probably this changes someday, so better use this method:</p>  <pre>  $crypted_pass = Event::RPC-&gt;crypt($user, $pass);
    </pre> </dd>
</dl>
<p>If the passed credentials are invalid the Event::RPC::Client-&gt;<b>connect()</b> method throws a correspondent exception.</p> <h3>MESSAGE FORMAT OPTIONS</h3>
<p>Event::RPC supports different CPAN modules for data serialisation, named &quot;message formats&quot; here:</p>

<pre>  SERL -- Sereal::Encoder, Sereal::Decoder
  CBOR -- CBOR::XS
  JSON -- JSON::XS
  STOR -- Storable
</pre>
<p>Server and client negotiate automatically which format is best to use. The server sends a list of supported formats to the client which takes the first one which is available.</p>
<p>For the client there is one option to influence this format negotiation mechanism:</p>
<dl> 
<dt><b>insecure_msg_fmt_ok</b></dt> 
<dd>The Storable module is known to be insecure, so it should be taken as the last option only. By default the Client would do so. You can prevent that by setting this option explicitly to 0. It's enabled by default. Most likely the connection will fail in that case, because the server only will offer Storable if no other serialiser is available.</dd>
</dl> <h3>ERROR HANDLING</h3>
<p>Any exceptions thrown on the server during execution of a remote method will result in a corresponding exception on the client. So you can use normal exception handling with eval {} when executing remote methods.</p>
<p>But besides this the network connection between your client and the server may break at any time. This raises an exception as well, but you can override this behaviour with the following attribute:</p>
<dl> 
<dt><b>error_cb</b></dt> 
<dd>This subroutine is called if any error occurs in the network communication between the client and the server. The actual Event::RPC::Client object and an error string are passed as arguments. <p>This is <b>no</b> generic exception handler for exceptions thrown from the executed methods on the server! If you like to catch such exceptions you need to put an eval {} around your method calls, as you would do for local method calls.</p> <p>If you don't specify an <b>error_cb</b> an exception is thrown instead.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$rpc_client-&gt;<b>connect</b></dt> 
<dd>This establishes the configured connection to the server. An exception is thrown if something goes wrong, e.g. server not available, credentials are invalid or something like this.</dd> 
<dt>$rpc_client-&gt;<b>disconnect</b></dt> 
<dd>Closes the connection to the server. You may omit explicit disconnecting since it's done automatically once the Event::RPC::Client object gets destroyed.</dd> 
<dt>$rpc_client-&gt;<b>set_max_packet_size</b> ( $bytes )</dt> 
<dd>By default Event::RPC does not handle network packages which exceed 2 GB in size (was 4 MB with version 1.04 and earlier). <p>You can change this value using this method at any time, but 4 GB is the maximum. An attempt of the server to send a bigger packet will be aborted and reported as an exception on the client and logged as an error message on the server.</p> <p>Note: you have to set the same value on client and server side!</p> </dd> 
<dt>$rpc_client-&gt;<b>get_max_packet_size</b></dt> 
<dd>Returns the currently active max packet size.</dd>
</dl> <h2>READY ONLY ATTRIBUTES</h2>
<dl> 
<dt>$rpc_client-&gt;<b>get_server_version</b></dt> 
<dd>Returns the Event::RPC version number of the server after connecting.</dd> 
<dt>$rpc_client-&gt;<b>get_server_protocol</b></dt> 
<dd>Returns the Event::RPC protocol number of the server after connecting.</dd> 
<dt>$rpc_client-&gt;<b>get_client_version</b></dt> 
<dd>Returns the Event::RPC version number of the client.</dd> 
<dt>$rpc_client-&gt;<b>get_client_protocol</b></dt> 
<dd>Returns the Event::RPC protocol number of the client.</dd>
</dl> <h2>AUTHORS</h2>
<pre>  Jörn Reder &lt;joern AT zyn.de&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2015 by Jörn Reder &lt;joern AT zyn.de&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
