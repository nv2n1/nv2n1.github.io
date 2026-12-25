---
title: "Net::DBus::ASyncReply(3)"
name: "net-dbus-asyncreply"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-asyncreply/"
description: "Net::DBus::ASyncReply – asynchronous method reply handler"
---

<p>Net::DBus::ASyncReply – asynchronous method reply handler</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::DBus::Annotation qw(:call);
  my $object = $service-&gt;get_object("/org/example/systemMonitor");
  # List processes &amp; get on with other work until
  # the list is returned.
  my $asyncreply = $object-&gt;list_processes(dbus_call_async, "someuser");
  while (!$asyncreply-&gt;is_ready) {
    ... do some background work..
  }
  my $processes = $asyncreply-&gt;get_result;</code></pre><h2>DESCRIPTION</h2>
<p>This object provides a handler for receiving asynchronous method replies. An asynchronous reply object is generated when making remote method call with the &quot;dbus_call_async&quot; annotation set.</p> <h2>METHODS</h2>
<dl> 
<dt>$asyncreply-&gt;discard_result;</dt> 
<dd>Indicates that the caller is no longer interested in receiving the reply &amp; that it should be discarded. After calling this method, this object should not be used again.</dd> 
<dt>$asyncreply-&gt;wait_for_result;</dt> 
<dd>Blocks the caller waiting for completion of the of the asynchronous reply. Upon returning from this method, the result can be obtained with the &quot;get_result&quot; method.</dd> 
<dt>my $boolean = $asyncreply-&gt;is_ready;</dt> 
<dd>Returns a true value if the asynchronous reply is now complete (or a timeout has occurred). When this method returns true, the result can be obtained with the &quot;get_result&quot; method.</dd> 
<dt>$asyncreply-&gt;set_notify($coderef);</dt> 
<dd>Sets a notify function which will be invoked when the asynchronous reply finally completes. The callback will be invoked with a single parameter which is this object.</dd> 
<dt>my @data = $asyncreply-&gt;get_result;</dt> 
<dd>Retrieves the data associated with the asynchronous reply. If a timeout occurred, then this method will throw an exception. This method can only be called once the reply is complete, as indicated by the &quot;is_ready&quot; method returning a true value. After calling this method, this object should no longer be used.</dd>
</dl> <h2>AUTHOR</h2>
<p>Daniel Berrange &lt;dan@berrange.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copright (C) 2006-2011, Daniel Berrange.</p> <h2>SEE ALSO</h2>
<p>Net::DBus, Net::DBus::RemoteObject, Net::DBus::Annotation</p>
