---
title: "org.bluez.GattManager(5)"
name: "org-bluez-gattmanager"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-gattmanager/"
description: "org.bluez.GattManager – BlueZ D-Bus GattManager API documentation"
---

<p>org.bluez.GattManager - BlueZ D-Bus GattManager API documentation</p> <h2>Description</h2>
<p>GATT Manager allows external applications to register GATT services and profiles.</p>
<p>Registering a profile allows applications to subscribe to <i>remote/client</i> services.</p>
<p>Registering a service allows applications to publish a <i>local/server</i> GATT service, which then becomes available to remote devices. A GATT service is represented by a D-Bus object hierarchy where the root node corresponds to a service and the child nodes represent characteristics and descriptors that belong to that service. Each node must implement one of <b>org.bluez.GattService(5)</b>, <b>org.bluez.GattCharacteristic(5)</b> or <b>org.bluez.GattDescriptor(5)</b> interfaces, based on the attribute it represents. Each node must also implement the standard D-Bus Properties interface to expose their properties. These objects collectively represent a GATT service definition.</p>
<p>To make service registration simple, <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b> requires that all objects that belong to a GATT service be grouped under a D-Bus Object Manager that solely manages the objects of that service. Hence, the standard DBus.ObjectManager interface must be available on the root service path. An example application hierarchy containing two separate GATT services may look like this:</p> 
<pre>-&gt; /com/example
  |   - org.freedesktop.DBus.ObjectManager
  |
  -&gt; /com/example/service0
  | |   - org.freedesktop.DBus.Properties
  | |   - org.bluez.GattService1
  | |
  | -&gt; /com/example/service0/char0
  | |     - org.freedesktop.DBus.Properties
  | |     - org.bluez.GattCharacteristic1
  | |
  | -&gt; /com/example/service0/char1
  |   |   - org.freedesktop.DBus.Properties
  |   |   - org.bluez.GattCharacteristic1
  |   |
  |   -&gt; /com/example/service0/char1/desc0
  |       - org.freedesktop.DBus.Properties
  |       - org.bluez.GattDescriptor1
  |
  -&gt; /com/example/service1
    |   - org.freedesktop.DBus.Properties
    |   - org.bluez.GattService1
    |
   -&gt; /com/example/service1/char0
        - org.freedesktop.DBus.Properties
        - org.bluez.GattCharacteristic1
</pre>
<p>When a service is registered, <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b> will automatically obtain information about all objects using the service's Object Manager. Once a service has been registered, the objects of a service should not be removed. If <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b> receives an InterfacesRemoved signal from a service's Object Manager, it will immediately unregister the service. Similarly, if the application disconnects from the bus, all of its registered services will be automatically unregistered. InterfacesAdded signals will be ignored.</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.GattManager1</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}</dd> 
<dt><b>Used by</b></dt> 
<dd><b>bluetoothctl-gatt(1)</b></dd>
</dl><h3>Methods</h3> <h3>void RegisterApplication(object application, dict options)</h3>
<p>Registers a local GATT services hierarchy as described above (GATT Server) and/or GATT profiles (GATT Client).</p>
<p>The application object path together with the D-Bus system bus connection ID define the identification of the application registering a GATT based service (<b>org.bluez.GattService(5)</b>) and/or profile (<b>org.bluez.GattProfile(5)</b>).</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.AlreadyExists</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; gatt.register-application [UUID ...]</dd>
</dl><h3>void UnregisterApplication(object application)</h3>
<p>This unregisters the services and/or profiles that has been previously registered using <b>RegisterApplication()</b>. The object path parameter must match the same value that has been used on registration.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.DoesNotExist</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; gatt.unregister-application</dd>
</dl>
