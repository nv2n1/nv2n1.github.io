---
title: "Net::DBus::Binding::Value(3)"
name: "net-dbus-binding-value"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-binding-value/"
description: "Net::DBus::Binding::Value – Strongly typed data value"
---

<p>Net::DBus::Binding::Value – Strongly typed data value</p> <h2>SYNOPSIS</h2>
<pre><code>  # Import the convenience functions
  use Net::DBus qw(:typing);
  # Call a method with passing an int32
  $object-&gt;doit(dint32("3"));</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple wrapper around a raw Perl value, associating an explicit DBus type with the value. This is used in cases where a client is communicating with a server which does not provide introspection data, but for which the basic data types are not sufficient. This class should not be used directly, rather the convenience functions in Net::DBus be called.</p> <h2>METHODS</h2>
<dl> 
<dt>my $value = Net::DBus::Binding::Value-&gt;new($type, $value);</dt> 
<dd>Creates a wrapper for the perl value $value marking it as having the dbus data type $type. It is not necessary to call this method directly, instead the data typing methods in the Net::DBus object should be used.</dd> 
<dt>my $raw = $value-&gt;value</dt> 
<dd>Returns the raw perl value wrapped by this object</dd> 
<dt>my $type = $value-&gt;type</dt> 
<dd>Returns the dbus data type this value is marked as having</dd>
</dl> <h2>AUTHOR</h2>
<p>Daniel P. Berrange</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004-2011 Daniel P. Berrange</p> <h2>SEE ALSO</h2>
<p>Net::DBus, Net::DBus::Binding::Introspector, Net::DBus::Binding::Iterator</p>
