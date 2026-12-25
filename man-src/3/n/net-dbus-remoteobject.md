---
title: "Net::DBus::RemoteObject(3)"
name: "net-dbus-remoteobject"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-remoteobject/"
description: "Net::DBus::RemoteObject – Access objects provided on the bus"
---

<p>Net::DBus::RemoteObject – Access objects provided on the bus</p> <h2>SYNOPSIS</h2>
<pre><code>  my $service = $bus-&gt;get_service("org.freedesktop.DBus");
  my $object = $service-&gt;get_object("/org/freedesktop/DBus");
  print "Names on the bus {\n";
  foreach my $name (sort @{$object-&gt;ListNames}) {
      print "  ", $name, "\n";
  }
  print "}\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the API for accessing remote objects available on the bus. It uses the autoloader to fake the presence of methods based on the API of the remote object. There is also support for setting callbacks against signals, and accessing properties of the object.</p> <h2>METHODS</h2>
<dl> 
<dt>my $object = Net::DBus::RemoteObject-&gt;new($service, $object_path[, $interface], \%params);</dt> 
<dd>Creates a new handle to a remote object. The $service parameter is an instance of the Net::DBus::RemoteService method, and $object_path is the identifier of an object exported by this service, for example &quot;/org/freedesktop/DBus&quot;. For remote objects which implement more than one interface it is possible to specify an optional name of an interface as the third parameter. This is only really required, however, if two interfaces in the object provide methods with the same name, since introspection data can be used to automatically resolve the correct interface to call cases where method names are unique. Rather than using this constructor directly, it is preferable to use the &quot;get_object&quot; method on Net::DBus::RemoteService, since this caches handles to remote objects, eliminating unnecessary introspection data lookups. <p>The %params parameter contains extra configuration parameters for the object. Currently a single parameter is supported, &quot;timeout&quot; which takes a value in milliseconds to use as the timeout for method calls on the object.</p> </dd> 
<dt>my $object = $object-&gt;as_interface($interface);</dt> 
<dd>Casts the object to a specific interface, returning a new instance of the Net::DBus::RemoteObject specialized to the desired interface. It is only necessary to cast objects to a specific interface, if two interfaces export methods or signals with the same name, or the remote object does not support introspection.</dd> 
<dt>my $service = $object-&gt;get_service</dt> 
<dd>Retrieves a handle for the remote service on which this object is attached. The returned object is an instance of Net::DBus::RemoteService</dd> 
<dt>my $path = $object-&gt;get_object_path</dt> 
<dd>Retrieves the unique path identifier for this object within the service.</dd> 
<dt>my $object = $object-&gt;get_child_object($subpath, [$interface])</dt> 
<dd>Retrieves a handle to a child of this object, identified by the relative path $subpath. The returned object is an instance of &quot;Net::DBus::RemoteObject&quot;. The optional $interface parameter can be used to immediately cast the object to a specific type.</dd> 
<dt>my $sigid = $object-&gt;connect_to_signal($name, $coderef);</dt> 
<dd>Connects a callback to a signal emitted by the object. The $name parameter is the name of the signal within the object, and $coderef is a reference to an anonymous subroutine. When the signal $name is emitted by the remote object, the subroutine $coderef will be invoked, and passed the parameters from the signal. A unique $sigid will be returned, which can be later passed to &quot;disconnect_from_signal&quot; to remove the handler</dd> 
<dt>$object-&gt;disconnect_from_signal($name, $sigid);</dt> 
<dd>Disconnects from a signal emitted by the object. The $name parameter is the name of the signal within the object. The $sigid must be the unique signal handler ID returned by a previous &quot;connect_to_signal&quot; method call.</dd>
</dl> <h2>AUTHOR</h2>
<p>Daniel Berrange &lt;dan@berrange.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copright (C) 2004-2011, Daniel Berrange.</p> <h2>SEE ALSO</h2>
<p>Net::DBus::RemoteService, Net::DBus::Object, Net::DBus::Annotation</p>
