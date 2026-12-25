---
title: "Net::DBus::Dumper(3)"
name: "net-dbus-dumper"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-dumper/"
description: "Net::DBus::Dumper – Stringify Net::DBus objects suitable for printing"
---

<p>Net::DBus::Dumper – Stringify Net::DBus objects suitable for printing</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::DBus::Dumper;
  use Net::DBus;
  # Dump out info about the bus
  my $bus = Net::DBus-&gt;find;
  print dbus_dump($bus);
  # Dump out info about a service
  my $service = $bus-&gt;get_service("org.freedesktop.DBus");
  print dbus_dump($service);
  # Dump out info about an object
  my $object = $service-&gt;get_object("/org/freedesktop/DBus");
  print dbus_dump($object);</code></pre><h2>DESCRIPTION</h2>
<p>This module serves as a debugging aid, providing a means to stringify a DBus related object in a form suitable for printing out. It can stringify any of the Net::DBus:* objects, generating the following information for each</p>
<dl> 
<dt>Net::DBus</dt> 
<dd>A list of services registered with the bus</dd> 
<dt>Net::DBus::Service =item Net::DBus::RemoteService</dt> 
<dd>The service name</dd> 
<dt>Net::DBus::Object =item Net::DBus::RemoteObject</dt> 
<dd>The list of all exported methods, and signals, along with their parameter and return types.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>my @data = dbus_dump($object);</dt> 
<dd>Generates a stringified representation of an object. The object passed in as the parameter must be an instance of one of Net::DBus, Net::DBus::RemoteService, Net::DBus::Service, Net::DBus::RemoteObject, Net::DBus::Object. The stringified representation will be returned as a list of strings, with newlines in appropriate places, such that it can be passed string to the &quot;print&quot; method.</dd>
</dl> <h2>BUGS</h2>
<p>It should print out a list of object paths registered against a service, but this only currently works for service implemented in Perl</p> <h2>AUTHOR</h2>
<p>Daniel P. Berrange</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2011 Daniel P. Berrange</p> <h2>SEE ALSO</h2>
<p>Net::DBus, Net::DBus::RemoteService, Net::DBus::Service, Net::DBus::RemoteObject, Net::DBus::Object, Data::Dumper.</p>
