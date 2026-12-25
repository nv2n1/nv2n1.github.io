---
title: "Net::DBus::Binding::Message::MethodReturn(3)"
name: "net-dbus-binding-message-methodreturn"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-binding-message-methodreturn/"
description: "Net::DBus::Binding::Message::MethodReturn – a message encoding a method return"
---

<p>Net::DBus::Binding::Message::MethodReturn – a message encoding a method return</p> <h2>DESCRIPTION</h2>
<p>This module is part of the low-level DBus binding APIs, and should not be used by application code. No guarantees are made about APIs under the &quot;Net::DBus::Binding::&quot; namespace being stable across releases.</p>
<p>This module provides a convenience constructor for creating a message representing an method return.</p> <h2>METHODS</h2>
<dl> 
<dt>my $return = Net::DBus::Binding::Message::MethodReturn-&gt;new( call =&gt; $method_call);</dt> 
<dd>Create a message representing a reply to the method call passed in the &quot;call&quot; parameter.</dd>
</dl> <h2>AUTHOR</h2>
<p>Daniel P. Berrange.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Daniel P. Berrange</p> <h2>SEE ALSO</h2>
<p>Net::DBus::Binding::Message</p>
