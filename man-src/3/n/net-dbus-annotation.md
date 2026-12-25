---
title: "Net::DBus::Annotation(3)"
name: "net-dbus-annotation"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-annotation/"
description: "Net::DBus::Annotation – annotations for changing behaviour of APIs"
---

<p>Net::DBus::Annotation – annotations for changing behaviour of APIs</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::DBus::Annotation qw(:call);
  my $object = $service-&gt;get_object("/org/example/systemMonitor");
  # Block until processes are listed
  my $processes = $object-&gt;list_processes("someuser");
  # Just throw away list of processes, pretty pointless
  # in this example, but useful if the method doesn't have
  # a return value
  $object-&gt;list_processes(dbus_call_noreply, "someuser");
  # List processes &amp; get on with other work until
  # the list is returned.
  my $asyncreply = $object-&gt;list_processes(dbus_call_async, "someuser");
  ... some time later...
  my $processes = $asyncreply-&gt;get_data;
  # List processes, with a shorter 10 second timeout, instead of
  # the default 60 seconds
  my $object-&gt;list_processes(dbus_call_timeout, 10 * 1000, "someuser");</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a number of annotations which will be useful when dealing with the DBus APIs. There are annotations for switching remote calls between sync, async and no-reply mode. More annotations may be added over time.</p> <h2>METHODS</h2>
<dl> 
<dt>dbus_call_sync</dt> 
<dd>Requests that a method call be performed synchronously, waiting for the reply or error return to be received before continuing.</dd> 
<dt>dbus_call_async</dt> 
<dd>Requests that a method call be performed a-synchronously, returning a pending call object, which will collect the reply when it eventually arrives.</dd> 
<dt>dbus_call_noreply</dt> 
<dd>Requests that a method call be performed a-synchronously, discarding any possible reply or error message.</dd> 
<dt>dbus_call_timeout</dt> 
<dd>Indicates that the next parameter for the method call will specify the time to wait for a reply in milliseconds. If omitted, then the default timeout for the object will be used</dd>
</dl> <h2>AUTHOR</h2>
<p>Daniel Berrange &lt;dan@berrange.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copright (C) 2006-2011, Daniel Berrange.</p> <h2>SEE ALSO</h2>
<p>Net::DBus, Net::DBus::RemoteObject</p>
