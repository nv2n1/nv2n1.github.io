---
title: "UR::Service::RPC::Message(3)"
name: "ur-service-rpc-message"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-service-rpc-message/"
description: "UR::Service::RPC::Message – Serializable object appropriate for sending RPC messages"
---

<p>UR::Service::RPC::Message – Serializable object appropriate for sending RPC messages</p> <h2>SYNOPSIS</h2>
<pre><code>  my $msg = UR::Service::RPC::Message-&gt;create(
                           target_class =&gt; 'URT::RPC::Thingy',
                           method_name  =&gt; 'join',
                           params       =&gt; ['-', @join_args],
                           'wantarray'  =&gt; 0,
                         );
  $msg-&gt;send($fh);
  my $resp = UR::Service::RPC::Message-&gt;recv($fh, 5);</code></pre><h2>DESCRIPTION</h2>
<p>This class is used as a message-passing interface by the RPC service modules.</p> <h2>PROPERTIES</h2>
<p>These properties should be filled in by the initiating caller</p>
<dl> 
<dt>method_name =&gt; Text</dt> 
<dd>The name of the subroutine the initiator whishes to call.</dd> 
<dt>target_class =&gt; Text</dt> 
<dd>The namespace the initiator wants the subroutine to be called in</dd> 
<dt>params =&gt; ARRAY</dt> 
<dd>List of parameters to pass to the subroutine</dd> 
<dt>wantarray =&gt; Boolean</dt> 
<dd>What <b>wantarray()</b> context the subroutine should be called in.</dd>
</dl>
<p>These properties are assigned after the RPC call to the subroutine</p>
<dl> 
<dt>return_values =&gt; ARRAY</dt> 
<dd>List of values returned by the subroutine</dd> 
<dt>exception</dt> 
<dd>On the receiving side, the subroutine is called within an eval. If there was an exception, &quot;exception&quot; stores the value of $@, or the empty string. The receiving side should also fill-in &quot;exception&quot; if there was an authentication failure.</dd> 
<dt>fh</dt> 
<dd>&quot;recv&quot; fills this in with the file handle the message was read from.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>send</dt> 
<dd> <pre>  $bytes = $msg-&gt;send($fh);
    </pre> <p>Serializes the Message object with FreezeThaw and writes the data to the filehandle $fh. Returns the number of bytes written. $bytes will be false if there was an error.</p> </dd> 
<dt>recv</dt> 
<dd> <pre>  $response = UR::Service::RPC::Message-&gt;recv($fh,$timeout);
  $response = $msg-&gt;recv();
    </pre> <p>Reads a serialized Message from the filehandle and constructs a Message object that is then returned to the caller. In the first case, it reads from the given filehandle, waiting a maximum of $timeout seconds with select before giving up. In the second case, it reads from whatever filehandle is stored in $msg to read data from.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>UR::Service::RPC::Server, UR::Service::RPC::Executor</p>
