---
title: "XMLRPC::Lite(3)"
name: "xmlrpc-lite"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlrpc-lite/"
description: "XMLRPC::Lite – client and server implementation of XML-RPC protocol"
---

<p>XMLRPC::Lite – client and server implementation of XML-RPC protocol</p> <h2>SYNOPSIS</h2>
<dl> 
<dt>Client</dt> 
<dd> <pre>  use XMLRPC::Lite;
  print XMLRPC::Lite
      -&gt; proxy('http://betty.userland.com/RPC2')
      -&gt; call('examples.getStateStruct', {state1 =&gt; 12, state2 =&gt; 28})
      -&gt; result;
    </pre> </dd> 
<dt>CGI server</dt> 
<dd> <pre>  use XMLRPC::Transport::HTTP;
  my $server = XMLRPC::Transport::HTTP::CGI
    -&gt; dispatch_to('methodName')
    -&gt; handle
  ;
    </pre> </dd> 
<dt>Daemon server</dt> 
<dd> <pre>  use XMLRPC::Transport::HTTP;
  my $daemon = XMLRPC::Transport::HTTP::Daemon
    -&gt; new (LocalPort =&gt; 80)
    -&gt; dispatch_to('methodName')
  ;
  print &quot;Contact to XMLRPC server at &quot;, $daemon-&gt;url, &quot;\n&quot;;
  $daemon-&gt;handle;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>XMLRPC::Lite is a Perl modules which provides a simple nterface to the XML-RPC protocol both on client and server side. Based on SOAP::Lite module, it gives you access to all features and transports available in that module.</p>
<p>See <i>t/26-xmlrpc.t</i> for client examples and <i>examples/XMLRPC/*</i> for server implementations.</p> <h2>DEPENDENCIES</h2>
<pre> SOAP::Lite
</pre> <h2>SEE ALSO</h2>
<pre> SOAP::Lite
</pre> <h2>CREDITS</h2>
<p>The <b>XML-RPC</b> standard is Copyright (c) 1998-2001, UserLand Software, Inc. See &lt;http://www.xmlrpc.com&gt; for more information about the <b>XML-RPC</b> specification.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2001 Paul Kulchenko. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Paul Kulchenko (paulclinger@yahoo.com)</p>
