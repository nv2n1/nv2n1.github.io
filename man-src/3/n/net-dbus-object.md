---
title: "Net::DBus::Object(3)"
name: "net-dbus-object"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-object/"
description: "Net::DBus::Object – Implement objects to export to the bus"
---

<p>Net::DBus::Object – Implement objects to export to the bus</p> <h2>SYNOPSIS</h2>
<pre><code>  # Connecting an object to the bus, under a service
  package main;
  use Net::DBus;
  # Attach to the bus
  my $bus = Net::DBus-&gt;find;
  # Acquire a service 'org.demo.Hello'
  my $service = $bus-&gt;export_service("org.demo.Hello");
  # Export our object within the service
  my $object = Demo::HelloWorld-&gt;new($service);
  ....rest of program...
  # Define a new package for the object we're going
  # to export
  package Demo::HelloWorld;
  # Specify the main interface provided by our object
  use Net::DBus::Exporter qw(org.example.demo.Greeter);
  # We're going to be a DBus object
  use base qw(Net::DBus::Object);
  # Export a 'Greeting' signal taking a stringl string parameter
  dbus_signal("Greeting", ["string"]);
  # Export 'Hello' as a method accepting a single string
  # parameter, and returning a single string value
  dbus_method("Hello", ["string"], ["string"]);
  sub new {
      my $class = shift;
      my $service = shift;
      my $self = $class-&gt;SUPER::new($service, "/org/demo/HelloWorld");
      bless $self, $class;
      return $self;
  }
  sub Hello {
    my $self = shift;
    my $name = shift;
    $self-&gt;emit_signal("Greeting", "Hello $name");
    return "Said hello to $name";
  }
  # Export 'Goodbye' as a method accepting a single string
  # parameter, and returning a single string, but put it
  # in the 'org.exaple.demo.Farewell' interface
  dbus_method("Goodbye", ["string"], ["string"], "org.example.demo.Farewell");
  sub Goodbye {
    my $self = shift;
    my $name = shift;
    $self-&gt;emit_signal("Greeting", "Goodbye $name");
    return "Said goodbye to $name";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This the base for implementing objects which are directly exported to the bus. The methods implemented in a subclass are mapped to methods on the bus. By using this class, an application is directly tieing the RPC functionality into its object model. Applications may thus prefer to use the &quot;Net::DBus::ProxyObject&quot; class which allows the RPC functionality to be maintained separately from the core object model, by proxying RPC method calls.</p> <h2>METHODS</h2>
<dl> 
<dt>my $object = Net::DBus::Object-&gt;new($service, $path)</dt> 
<dd>This creates a new DBus object with an path of $path registered within the service $service. The $path parameter should be a string complying with the usual DBus requirements for object paths, while the $service parameter should be an instance of Net::DBus::Service. The latter is typically obtained by calling the &quot;export_service&quot; method on the Net::DBus object.</dd> 
<dt>my $object = Net::DBus::Object-&gt;new($parentobj, $subpath)</dt> 
<dd>This creates a new DBus child object with an path of $subpath relative to its parent $parentobj. The $subpath parameter should be a string complying with the usual DBus requirements for object paths, while the $parentobj parameter should be an instance of Net::DBus::BaseObject or a subclass.</dd>
</dl> <h2>AUTHOR</h2>
<p>Daniel P. Berrange</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2011 Daniel P. Berrange</p> <h2>SEE ALSO</h2>
<p>Net::DBus, Net::DBus::Service, Net::DBus::BaseObject, Net::DBus::ProxyObject, Net::DBus::Exporter, Net::DBus::RemoteObject</p>
