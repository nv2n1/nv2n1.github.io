---
title: "org.bluez.Network(5)"
name: "org-bluez-network"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-network/"
description: "org.bluez.Network – BlueZ D-Bus Network API documentation"
---

<p>org.bluez.Network - BlueZ D-Bus Network API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.Network1</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}/dev_{BDADDR}</dd>
</dl><h3>Methods</h3> <h3>string Connect(string uuid)</h3>
<p>Connects to the network device and return the network interface name.</p>
<p>Possible uuid values:</p> <dl> 
<dt><b>&quot;panu&quot;, &quot;00001115-0000-1000-8000-00805f9b34fb&quot;</b></dt> 
<dd>Personal Network User role.</dd> 
<dt><b>&quot;nap&quot;, &quot;00001116-0000-1000-8000-00805f9b34fb&quot;</b></dt> 
<dd>Network Access Point role.</dd> 
<dt><b>&quot;gn&quot;, &quot;00001117-0000-1000-8000-00805f9b34fb&quot;</b></dt> 
<dd>Group Network role.</dd>
</dl><p>The connection will be closed and network device released either upon calling <b>Disconnect()</b> or when the client disappears from the message bus.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.InProgress</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><h3>void Disconnect()</h3>
<p>Disconnects from the network device.</p>
<p>To abort a connection attempt in case of errors or timeouts in the client it is fine to call this method.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.Failed</b></dt> 
 
<dt><b>org.bluez.Error.NotConnected</b></dt> 

</dl><h3>Properties</h3> <h3>boolean Connected [readonly]</h3>
<p>Indicates if the device is connected.</p> <h3>string Interface [readonly, optional]</h3>
<p>Indicates the network interface name when available.</p> <h3>string UUID [readonly, optional]</h3>
<p>Indicates the connection role when available.</p>
