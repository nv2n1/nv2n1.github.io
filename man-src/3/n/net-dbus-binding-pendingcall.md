---
title: "Net::DBus::Binding::PendingCall(3)"
name: "net-dbus-binding-pendingcall"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-binding-pendingcall/"
description: "Net::DBus::Binding::PendingCall – A handler for pending method replies"
---

<p>Net::DBus::Binding::PendingCall – A handler for pending method replies</p> <h2>SYNOPSIS</h2>
<pre><code>  my $call = Net::DBus::Binding::PendingCall-&gt;new(method_call =&gt; $call,
                                                  pending_call =&gt; $reply);
  # Wait for completion
  $call-&gt;block;
  # And get the reply message
  my $msg = $call-&gt;get_reply;</code></pre><h2>DESCRIPTION</h2>
<p>This object is used when it is necessary to make asynchronous method calls. It provides the means to be notified when the reply is finally received.</p> <h2>METHODS</h2>
<dl> 
<dt>my $call = Net::DBus::Binding::PendingCall-&gt;new(method_call =&gt; $method_call, pending_call =&gt; $pending_call);</dt> 
<dd>Creates a new pending call object, with the &quot;method_call&quot; parameter being a reference to the &quot;Net::DBus::Binding::Message::MethodCall&quot; object whose reply is being waiting for. The &quot;pending_call&quot; parameter is a reference to the raw C pending call object.</dd> 
<dt>$call-&gt;cancel</dt> 
<dd>Cancel the pending call, causing any reply that is later received to be discarded.</dd> 
<dt>my $boolean = $call-&gt;get_completed</dt> 
<dd>Returns a true value if the pending call has received its reply, or a timeout has occurred.</dd> 
<dt>$call-&gt;block</dt> 
<dd>Block the caller until the reply is received or a timeout occurrs.</dd> 
<dt>my $msg = $call-&gt;get_reply;</dt> 
<dd>Retrieves the &quot;Net::DBus::Binding::Message&quot; object associated with the complete call.</dd> 
<dt>$call-&gt;set_notify($coderef);</dt> 
<dd>Sets a notification function to be invoked when the pending call completes. The callback will be passed a single argument which is this pending call object.</dd>
</dl> <h2>AUTHOR</h2>
<p>Daniel P. Berrange</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2011 Daniel P. Berrange</p> <h2>SEE ALSO</h2>
<p>Net::DBus::Binding::Connection, Net::DBus::Binding::Message, Net::DBus::ASyncReply</p>
