---
title: "Net::DBus::Binding::Message::MethodCall(3)"
name: "net-dbus-binding-message-methodcall"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-binding-message-methodcall/"
description: "Net::DBus::Binding::Message::MethodCall – a message encoding a method call"
---

<p>Net::DBus::Binding::Message::MethodCall – a message encoding a method call</p> <h2>DESCRIPTION</h2>
<p>This module is part of the low-level DBus binding APIs, and should not be used by application code. No guarantees are made about APIs under the &quot;Net::DBus::Binding::&quot; namespace being stable across releases.</p>
<p>This module provides a convenience constructor for creating a message representing a method call.</p> <h2>METHODS</h2>
<dl> 
<dt>my $call = Net::DBus::Binding::Message::MethodCall-&gt;new( service_name =&gt; $service, object_path =&gt; $object, interface =&gt; $interface, method_name =&gt; $name);</dt> 
<dd>Create a message representing a call on the object located at the path &quot;object_path&quot; within the client owning the well-known name given by &quot;service_name&quot;. The method to be invoked has the name &quot;method_name&quot; within the interface specified by the &quot;interface&quot; parameter.</dd>
</dl> <h2>AUTHOR</h2>
<p>Daniel P. Berrange.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004-2009 Daniel P. Berrange</p> <h2>SEE ALSO</h2>
<p>Net::DBus::Binding::Message</p>
