---
title: "Net::DBus::Binding::Message::Error(3)"
name: "net-dbus-binding-message-error"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-binding-message-error/"
description: "Net::DBus::Binding::Message::Error – a message encoding a method call error"
---

<p>Net::DBus::Binding::Message::Error – a message encoding a method call error</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::DBus::Binding::Message::Error;
  my $error = Net::DBus::Binding::Message::Error-&gt;new(
      replyto =&gt; $method_call,
      name =&gt; "org.example.myobject.FooException",
      description =&gt; "Unable to do Foo when updating bar");
  $connection-&gt;send($error);</code></pre><h2>DESCRIPTION</h2>
<p>This module is part of the low-level DBus binding APIs, and should not be used by application code. No guarantees are made about APIs under the &quot;Net::DBus::Binding::&quot; namespace being stable across releases.</p>
<p>This module provides a convenience constructor for creating a message representing an error condition.</p> <h2>METHODS</h2>
<dl> 
<dt>my $error = Net::DBus::Binding::Message::Error-&gt;new( replyto =&gt; $method_call, name =&gt; $name, description =&gt; $description);</dt> 
<dd>Creates a new message, representing an error which occurred during the handling of the method call object passed in as the &quot;replyto&quot; parameter. The &quot;name&quot; parameter is the formal name of the error condition, while the &quot;description&quot; is a short piece of text giving more specific information on the error.</dd> 
<dt>my $name = $error-&gt;get_error_name</dt> 
<dd>Returns the formal name of the error, as previously passed in via the &quot;name&quot; parameter in the constructor.</dd>
</dl> <h2>AUTHOR</h2>
<p>Daniel P. Berrange.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004-2009 Daniel P. Berrange</p> <h2>SEE ALSO</h2>
<p>Net::DBus::Binding::Message</p>
