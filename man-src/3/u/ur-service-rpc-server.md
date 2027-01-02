---
title: "UR::Service::RPC::Server(3)"
name: "ur-service-rpc-server"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-service-rpc-server/"
description: "UR::Service::RPC::Server – Class for implementing RPC servers"
---

<p>UR::Service::RPC::Server – Class for implementing RPC servers</p> <h2>SYNOPSIS</h2>
<pre><code>  my $executer = Some::Exec::Class-&gt;create(fh =&gt; $fh);
  my $server = UR::Service::RPC::Server-&gt;create();
  $server-&gt;add_executer($executer);
  $server-&gt;loop(5);  # Process messages for 5 seconds</code></pre><h2>DESCRIPTION</h2>
<p>The RPC server implementation isn't fleshed out very well yet, and may change in the future.</p> <h2>METHODS</h2>
<dl> 
<dt>add_executer</dt> 
<dd> <pre>  $server-&gt;add_executer($exec);
    </pre> <p>Incorporate a new UR::Service::RPC::Executer instance to this server. It adds the Executer's filehandle to its own internal IO::Select object.</p> </dd> 
<dt>loop</dt> 
<dd> <pre>  $server-&gt;loop();
  $server-&gt;loop(0);
  $server-&gt;loop($timeout);
    </pre> <p>Enter the Server's event loop for the given number of seconds. If the timeout is undef, it will stay in the loop forever. If the timeout is 0, it will make a single pass though the readable filehandles and call &quot;execute&quot; on their Executer objects.</p> <p>If the return value of an Executer's &quot;execute&quot; method is false, that Executer's file handle is removed from the internal Select object.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>UR::Service::RPC::Executer, UR::Service::RPC::Message</p>
