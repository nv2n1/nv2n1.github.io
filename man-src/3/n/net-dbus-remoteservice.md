---
title: "Net::DBus::RemoteService(3)"
name: "net-dbus-remoteservice"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-remoteservice/"
description: "Net::DBus::RemoteService – Access services provided on the bus"
---

<p>Net::DBus::RemoteService – Access services provided on the bus</p> <h2>SYNOPSIS</h2>
<pre><code>  my $bus = Net::DBus-&gt;find;
  my $service = $bus-&gt;get_service("org.freedesktop.DBus");
  my $object = $service-&gt;get_object("/org/freedesktop/DBus");
  foreach (@{$object-&gt;ListNames}) {
    print "$_\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object provides a handle to a remote service on the bus. From this handle it is possible to access objects associated with the service. If a service is not running, an attempt will be made to activate it the first time a method is called against one of its objects.</p> <h2>METHODS</h2>
<dl> 
<dt>my $service = Net::DBus::RemoteService-&gt;new($bus, $owner, $service_name);</dt> 
<dd>Creates a new handle for a remote service. The $bus parameter is an instance of Net::DBus, $owner is the name of the client providing the service, while $service_name is the well known name of the service on the bus. Service names consist of two or more tokens, separated by periods, while the tokens comprise the letters a-z, A-Z, 0-9 and _, for example &quot;org.freedesktop.DBus&quot;. There is generally no need to call this constructor, instead the &quot;get_service&quot; method on Net::DBus should be used. This caches handles to remote services, eliminating repeated retrieval of introspection data.</dd> 
<dt>my $bus = $service-&gt;get_bus;</dt> 
<dd>Retrieves a handle for the bus to which this service is attached. The returned object will be an instance of Net::DBus.</dd> 
<dt>my $service_name = $service-&gt;get_service_name</dt> 
<dd>Retrieves the name of the remote service as known to the bus.</dd> 
<dt>my $owner_name = $service-&gt;get_owner_name;</dt> 
<dd>Retrieves the name of the client owning the service at the time it was connected to.</dd> 
<dt>my $object = $service-&gt;get_object($object_path[, $interface]); =item my $object = $service-&gt;get_object($object_path, \%params);</dt> 
<dd>Retrieves a handle to the remote object provided by the service with the name of $object_path. If the optional $interface parameter is provided, the object will immediately be cast to the designated interface. NB, it is only necessary to cast an object to a specific interface if there are multiple interfaces on the object providing methods with the same name, or the remote object does support introspection. The returned object will be an instance of Net::DBus::RemoteObject. <p>An alternate form of the method is available, passing a hash reference of extra parameters. Valid keys in the hash are &quot;interface&quot; specifying the interface name to cast to, and &quot;timeout&quot; specifying a timeout in milliseconds</p> </dd> 
<dt>my $timeout = $service-&gt;timeout(60 * 1000);</dt> 
<dd>Sets or retrieves the timeout value which will be used for DBus requests belongs to this service. The value is in milliseconds. If the timeout for a service is undefined, then the default timeout from the bus will apply.</dd>
</dl> <h2>AUTHOR</h2>
<p>Daniel Berrange &lt;dan@berrange.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copright (C) 2004-2011, Daniel Berrange.</p> <h2>SEE ALSO</h2>
<p>Net::DBus::RemoteObject, Net::DBus::Service, Net::DBus</p>
