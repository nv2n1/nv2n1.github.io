---
title: "Net::DBus::Service(3)"
name: "net-dbus-service"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-service/"
description: "Net::DBus::Service – Provide a service to the bus for clients to use"
---

<p>Net::DBus::Service – Provide a service to the bus for clients to use</p> <h2>SYNOPSIS</h2>
<pre><code>  package main;
  use Net::DBus;
  # Attach to the bus
  my $bus = Net::DBus-&gt;find;
  # Acquire a service 'org.demo.Hello'
  my $service = $bus-&gt;export_service("org.demo.Hello");
  # Export our object within the service
  my $object = Demo::HelloWorld-&gt;new($service);
  ....rest of program...</code></pre><h2>DESCRIPTION</h2>
<p>This module represents a service which is exported to the message bus. Once a service has been exported, it is possible to create and export objects to the bus.</p> <h2>METHODS</h2>
<dl> 
<dt>my $service = Net::DBus::Service-&gt;new($bus, $name);</dt> 
<dd>Create a new service, attaching to the bus provided in the $bus parameter, which should be an instance of the Net::DBus object. The $name parameter is the qualified service name. It is not usually necessary to use this constructor, since services can be created via the &quot;export_service&quot; method on the Net::DBus object. <p>When $name is not specified or is &quot;undef&quot; then returned handle to the service is identified only by the unique name of client's connection to the bus.</p> </dd> 
<dt>my $bus = $service-&gt;get_bus;</dt> 
<dd>Retrieves the Net::DBus object to which this service is attached.</dd> 
<dt>my $name = $service-&gt;get_service_name</dt> 
<dd>Retrieves the qualified name by which this service is known on the bus.</dd>
</dl> <h2>AUTHOR</h2>
<p>Daniel P. Berrange</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2011 Daniel P. Berrange</p> <h2>SEE ALSO</h2>
<p>Net::DBus, Net::DBus::Object, Net::DBus::RemoteService</p>
