---
title: "org.bluez.DeviceSet(5)"
name: "org-bluez-deviceset"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-deviceset/"
description: "org.bluez.DeviceSet – BlueZ D-Bus DeviceSet API documentation"
---

<p>org.bluez.DeviceSet - BlueZ D-Bus DeviceSet API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.DeviceSet1</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}/set_{sirk}</dd>
</dl><h3>Methods</h3> <h3>void Connect() [experimental]</h3>
<p>Connects all <b>devices</b> members of the set, each member is connected in sequence as they were added/loaded following the same procedure as described in <b>Device1.Connect</b>.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.NotReady</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 
 
<dt><b>org.bluez.Error.InProgress</b></dt> 
 
<dt><b>org.bluez.Error.AlreadyConnected</b></dt> 

</dl><h3>void Disconnect() [experimental]</h3>
<p>Disconnects all <b>devices</b> members of the set, each member is disconnected in sequence as they were connected following the same procedure as described in <b>Device1.Disconnect</b>.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.NotConnected</b></dt> 

</dl><h3>Properties</h3> <h3>object Adapter [readonly, experimental]</h3>
<p>The object path of the adapter the set belongs to.</p> <h3>bool AutoConnect [read-write, experimental]</h3>
<p>Indicates if the <b>devices</b> members of the set shall be automatically connected once any of its members is connected.</p> <h3>array(object) Devices [ready-only, experimental]</h3>
<p>List of devices objects that are members of the set.</p> <h3>byte Size [read-only, experimental]</h3>
<p>Set members size.</p>
