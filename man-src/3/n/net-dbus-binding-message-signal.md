---
title: "Net::DBus::Binding::Message::Signal(3)"
name: "net-dbus-binding-message-signal"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-binding-message-signal/"
description: "Net::DBus::Binding::Message::Signal – a message encoding a signal"
---

<p>Net::DBus::Binding::Message::Signal – a message encoding a signal</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::DBus::Binding::Message::Signal;
  my $signal = Net::DBus::Binding::Message::Signal-&gt;new(
      object_path =&gt; "/org/example/myobject",
      interface =&gt; "org.example.myobject",
      signal_name =&gt; "foo_changed");
  $connection-&gt;send($signal);</code></pre><h2>DESCRIPTION</h2>
<p>This module is part of the low-level DBus binding APIs, and should not be used by application code. No guarantees are made about APIs under the &quot;Net::DBus::Binding::&quot; namespace being stable across releases.</p>
<p>This module provides a convenience constructor for creating a message representing a signal.</p> <h2>METHODS</h2>
<dl> 
<dt>my $signal = Net::DBus::Binding::Message::Signal-&gt;new( object_path =&gt; $path, interface =&gt; $interface, signal_name =&gt; $name);</dt> 
<dd>Creates a new message, representing a signal [to be] emitted by the object located under the path given by the &quot;object_path&quot; parameter. The name of the signal is given by the &quot;signal_name&quot; parameter, and is scoped to the interface given by the &quot;interface&quot; parameter.</dd>
</dl> <h2>AUTHOR</h2>
<p>Daniel P. Berrange.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004-2009 Daniel P. Berrange</p> <h2>SEE ALSO</h2>
<p>Net::DBus::Binding::Message</p>
