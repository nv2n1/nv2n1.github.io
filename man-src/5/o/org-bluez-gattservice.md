---
title: "org.bluez.GattService(5)"
name: "org-bluez-gattservice"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-gattservice/"
description: "org.bluez.GattService – BlueZ D-Bus GattService API documentation"
---

<p>org.bluez.GattService - BlueZ D-Bus GattService API documentation</p> <h2>Description</h2>
<p>GATT local/server and remote/client services share the same high-level D-Bus API.</p>
<p>Local/Server refers to GATT based service exported by a plugin or an external application.</p>
<p>Remote/Client refers to GATT services exported by the peer.</p> <h2>Interface</h2> <h3>Client</h3> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.GattService1</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}/dev_{BDADDR}/service#</dd> 
<dt><b>Used by</b></dt> 
<dd><b>bluetoothctl-gatt(1)</b></dd>
</dl><h3>Server</h3> <dl> 
<dt><b>Service</b></dt> 
<dd>unique name</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.GattService1</dd> 
<dt><b>Object path</b></dt> 
<dd>freely definable</dd>
</dl><h3>Properties</h3> <h3>string UUID [read-only]</h3>
<p>128-bit service UUID.</p> <h3>boolean Primary [read-only]</h3>
<p>Indicates whether or not this GATT service is a primary service. If false, the service is secondary.</p> <h3>object Device [read-only, optional]</h3>
<p>Object path of the Bluetooth device the service belongs to. Only present on services from remote devices.</p> <h3>array{object} Includes [read-only, optional]</h3>
<p>Array of object paths representing the included services of this service.</p> <h3>uint16 Handle [read-only] (client only)</h3>
<p>Service handle.</p> <h3>uint16 Handle [read-write, optional] (Server Only)</h3>
<p>Service handle. When available in the server it would attempt to use to allocate into the database which may fail, to auto allocate the value 0x0000 shall be used which will cause the allocated handle to be set once registered.</p>
