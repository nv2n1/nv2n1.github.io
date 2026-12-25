---
title: "Net::DBus::Binding::Bus(3)"
name: "net-dbus-binding-bus"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-binding-bus/"
description: "Net::DBus::Binding::Bus – Handle to a well-known message bus instance"
---

<p>Net::DBus::Binding::Bus – Handle to a well-known message bus instance</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::DBus::Binding::Bus;
  # Get a handle to the system bus
  my $bus = Net::DBus::Binding::Bus-&gt;new(type =&gt; &amp;Net::DBus::Binding::Bus::SYSTEM);</code></pre><h2>DESCRIPTION</h2>
<p>This is a specialization of the Net::DBus::Binding::Connection module providing convenience constructor for connecting to one of the well-known bus types. There is no reason to use this module directly, instead get a handle to the bus with the &quot;session&quot; or &quot;system&quot; methods in Net::DBus.</p> <h2>METHODS</h2>
<dl> 
<dt>my $bus = Net::DBus::Binding::Bus-&gt;new(type =&gt; $type);</dt> 
 
<dt>my $bus = Net::DBus::Binding::Bus-&gt;new(address =&gt; $addr);</dt> 
<dd>Open a connection to a message bus, either a well known bus type specified using the &quot;type&quot; parameter, or an arbitrary bus specified using the &quot;address&quot; parameter. If the &quot;private&quot; parameter is set to a true value, then a private connection to the bus is obtained. The caller must explicitly disconnect this bus instance before releasing the last instance of the object.</dd> 
<dt>$bus-&gt;request_name($service_name)</dt> 
<dd>Send a request to the bus registering the well known name specified in the $service_name parameter. If another client already owns the name, registration will be queued up, pending the exit of the other client.</dd> 
<dt>my $name = $bus-&gt;get_unique_name</dt> 
<dd>Returns the unique name by which this processes' connection to the bus is known. Unique names are never re-used for the entire lifetime of the bus daemon.</dd> 
<dt>$bus-&gt;add_match($rule)</dt> 
<dd>Register a signal match rule with the bus controller, allowing matching broadcast signals to routed to this client.</dd> 
<dt>$bus-&gt;remove_match($rule)</dt> 
<dd>Unregister a signal match rule with the bus controller, preventing further broadcast signals being routed to this client</dd>
</dl> <h2>AUTHOR</h2>
<p>Daniel P. Berrange</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004-2011 Daniel P. Berrange</p> <h2>SEE ALSO</h2>
<p>Net::DBus::Binding::Connection, Net::DBus</p>
