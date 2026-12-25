---
title: "Net::DBus(3)"
name: "net-dbus"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus/"
description: "Net::DBus – Perl extension for the DBus message system"
---

<p>Net::DBus – Perl extension for the DBus message system</p> <h2>SYNOPSIS</h2>
<pre><code>  ####### Attaching to the bus ###########
  use Net::DBus;
  # Find the most appropriate bus
  my $bus = Net::DBus-&gt;find;
  # ... or explicitly go for the session bus
  my $bus = Net::DBus-&gt;session;
  # .... or explicitly go for the system bus
  my $bus = Net::DBus-&gt;system
  ######## Accessing remote services #########
  # Get a handle to the HAL service
  my $hal = $bus-&gt;get_service("org.freedesktop.Hal");
  # Get the device manager
  my $manager = $hal-&gt;get_object("/org/freedesktop/Hal/Manager",
                                 "org.freedesktop.Hal.Manager");
  # List devices
  foreach my $dev (@{$manager-&gt;GetAllDevices}) {
      print $dev, "\n";
  }
  ######### Providing services ##############
  # Register a service known as 'org.example.Jukebox'
  my $service = $bus-&gt;export_service("org.example.Jukebox");</code></pre><h2>DESCRIPTION</h2>
<p>Net::DBus provides a Perl API for the DBus message system. The DBus Perl interface is currently operating against the 0.32 development version of DBus, but should work with later versions too, providing the API changes have not been too drastic.</p>
<p>Users of this package are either typically, service providers in which case the Net::DBus::Service and Net::DBus::Object modules are of most relevance, or are client consumers, in which case Net::DBus::RemoteService and Net::DBus::RemoteObject are of most relevance.</p> <h2>METHODS</h2>
<dl> 
<dt>my $bus = Net::DBus-&gt;find(%params);</dt> 
<dd>Search for the most appropriate bus to connect to and return a connection to it. The heuristic used for the search is  <pre>  - If DBUS_STARTER_BUS_TYPE is set to 'session' attach
    to the session bus
  - Else If DBUS_STARTER_BUS_TYPE is set to 'system' attach
    to the system bus
  - Else If DBUS_SESSION_BUS_ADDRESS is set attach to the
    session bus
  - Else attach to the system bus
    </pre> <p>The optional &quot;params&quot; hash can contain be used to specify connection options. The only support option at this time is &quot;nomainloop&quot; which prevents the bus from being automatically attached to the main Net::DBus::Reactor event loop.</p> </dd> 
<dt>my $bus = Net::DBus-&gt;system(%params);</dt> 
<dd>Return a handle for the system message bus. Note that the system message bus is locked down by default, so unless appropriate access control rules are added in /etc/dbus/system.d/, an application may access services, but won't be able to export services. <p>The optional &quot;params&quot; hash can be used to specify the following options:</p> </dd>
</dl> <dl> 
<dt>nomainloop</dt> 
<dd>If true, prevents the bus from being automatically attached to the main Net::DBus::Reactor event loop.</dd> 
<dt>private</dt> 
<dd>If true, the socket opened is private; any existing socket will be ignored and any future attempts to open the same bus will return a different existing socket or open a fresh one.</dd>
</dl> 
<dl> 
<dt>my $bus = Net::DBus-&gt;session(%params);</dt> 
<dd>Return a handle for the session message bus. <p>The optional &quot;params&quot; hash can be used to specify the following options:</p> </dd>
</dl> <dl> 
<dt>nomainloop</dt> 
<dd>If true, prevents the bus from being automatically attached to the main Net::DBus::Reactor event loop.</dd> 
<dt>private</dt> 
<dd>If true, the socket opened is private; any existing socket will be ignored and any future attempts to open the same bus will return a different existing socket or open a fresh one.</dd>
</dl> 
<dl> 
<dt>my $bus = Net::DBus-&gt;test(%params);</dt> 
<dd>Returns a handle for a virtual bus for use in unit tests. This bus does not make any network connections, but rather has an in-memory message pipeline. Consult Net::DBus::Test::MockConnection for further details of how to use this special bus.</dd> 
<dt>my $bus = Net::DBus-&gt;new($address, %params);</dt> 
<dd>Return a connection to a specific message bus. The $address parameter must contain the address of the message bus to connect to. An example address for a session bus might look like &quot;unix:abstract=/tmp/dbus-PBFyyuUiVb,guid=191e0a43c3efc222e0818be556d67500&quot;, while one for a system bus would look like &quot;unix:/var/run/dbus/system_bus_socket&quot;. The optional &quot;params&quot; hash can contain be used to specify connection options. The only support option at this time is &quot;nomainloop&quot; which prevents the bus from being automatically attached to the main Net::DBus::Reactor event loop.</dd> 
<dt>my $connection = $bus-&gt;get_connection;</dt> 
<dd>Return a handle to the underlying, low level connection object associated with this bus. The returned object will be an instance of the Net::DBus::Binding::Bus class. This method is not intended for use by (most!) application developers, so if you don't understand what this is for, then you don't need to be calling it!</dd> 
<dt>my $service = $bus-&gt;get_service($name);</dt> 
<dd>Retrieves a handle for the remote service identified by the service name $name. The returned object will be an instance of the Net::DBus::RemoteService class.</dd> 
<dt>my $service = $bus-&gt;export_service($name);</dt> 
<dd>Registers a service with the bus, returning a handle to the service. The returned object is an instance of the Net::DBus::Service class. <p>When $name is not specified or is &quot;undef&quot; then returned handle to the service is identified only by the unique name of client's connection to the bus.</p> </dd> 
<dt>my $object = $bus-&gt;get_bus_object;</dt> 
<dd>Retrieves a handle to the bus object, &quot;/org/freedesktop/DBus&quot;, provided by the service &quot;org.freedesktop.DBus&quot;. The returned object is an instance of Net::DBus::RemoteObject</dd> 
<dt>my $name = $bus-&gt;get_unique_name;</dt> 
<dd>Retrieves the unique name of this client's connection to the bus.</dd> 
<dt>my $name = $bus-&gt;get_service_owner($service);</dt> 
<dd>Retrieves the unique name of the client on the bus owning the service named by the $service parameter.</dd> 
<dt>my $timeout = $bus-&gt;timeout(60 * 1000);</dt> 
<dd>Sets or retrieves the timeout value which will be used for DBus requests belongs to this bus connection. The timeout should be specified in milliseconds, with the default value being 60 seconds.</dd>
</dl> <h2>DATA TYPING METHODS</h2>
<p>These methods are not usually used, since most services provide introspection data to inform clients of their data typing requirements. If introspection data is incomplete, however, it may be necessary for a client to mark values with specific data types. In such a case, the following methods can be used. They are not, however, exported by default so must be requested at import time by specifying 'use Net::DBus qw(:typing)'</p>
<dl> 
<dt>$typed_value = dbus_int16($value);</dt> 
<dd>Mark a value as being a signed, 16-bit integer.</dd> 
<dt>$typed_value = dbus_uint16($value);</dt> 
<dd>Mark a value as being an unsigned, 16-bit integer.</dd> 
<dt>$typed_value = dbus_int32($value);</dt> 
<dd>Mark a value as being a signed, 32-bit integer.</dd> 
<dt>$typed_value = dbus_uint32($value);</dt> 
<dd>Mark a value as being an unsigned, 32-bit integer.</dd> 
<dt>$typed_value = dbus_int64($value);</dt> 
<dd>Mark a value as being an unsigned, 64-bit integer.</dd> 
<dt>$typed_value = dbus_uint64($value);</dt> 
<dd>Mark a value as being an unsigned, 64-bit integer.</dd> 
<dt>$typed_value = dbus_double($value);</dt> 
<dd>Mark a value as being a double precision IEEE floating point.</dd> 
<dt>$typed_value = dbus_byte($value);</dt> 
<dd>Mark a value as being an unsigned, byte.</dd> 
<dt>$typed_value = dbus_string($value);</dt> 
<dd>Mark a value as being a UTF-8 string. This is not usually required since 'string' is the default data type for any Perl scalar value.</dd> 
<dt>$typed_value = dbus_signature($value);</dt> 
<dd>Mark a value as being a UTF-8 string, whose contents is a valid type signature</dd> 
<dt>$typed_value = dbus_object_path($value);</dt> 
<dd>Mark a value as being a UTF-8 string, whose contents is a valid object path.</dd> 
<dt>$typed_value = dbus_boolean($value);</dt> 
<dd>Mark a value as being an boolean</dd> 
<dt>$typed_value = dbus_array($value);</dt> 
<dd>Mark a value as being an array</dd> 
<dt>$typed_value = dbus_struct($value);</dt> 
<dd>Mark a value as being a structure</dd> 
<dt>$typed_value = dbus_dict($value);</dt> 
<dd>Mark a value as being a dictionary</dd> 
<dt>$typed_value = dbus_variant($value);</dt> 
<dd>Mark a value as being a variant</dd> 
<dt>$typed_value = dbus_unix_fd($value);</dt> 
<dd>Mark a value as being a unix file descriptor</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::DBus, Net::DBus::RemoteService, Net::DBus::Service, Net::DBus::RemoteObject, Net::DBus::Object, Net::DBus::Exporter, Net::DBus::Dumper, Net::DBus::Reactor, &quot;<a href="/docs/linux/man/1-dbus-monitor/">dbus-monitor</a>(1)&quot;, &quot;dbus-daemon-1(1)&quot;, &quot;<a href="/docs/linux/man/1-dbus-send/">dbus-send</a>(1)&quot;, &lt;http://dbus.freedesktop.org&gt;,</p> <h2>AUTHOR</h2>
<p>Daniel Berrange &lt;dan@berrange.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2011 by Daniel Berrange</p>
