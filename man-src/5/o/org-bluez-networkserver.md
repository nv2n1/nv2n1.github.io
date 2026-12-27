---
title: "org.bluez.NetworkServer(5)"
name: "org-bluez-networkserver"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-networkserver/"
description: "org.bluez.NetworkServer – BlueZ D-Bus NetworkServer API documentation"
---

<p>org.bluez.NetworkServer - BlueZ D-Bus NetworkServer API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.NetworkServer1</dd> 
<dt><b>Object path</b></dt> 
<dd>/org/bluez/{hci0,hci1,...}</dd>
</dl><h3>Methods</h3> <h3>void Register(string uuid, string bridge)</h3>
<p>Registers server for the provided UUID.</p>
<p>Every new connection to this server will be added the bridge interface.</p>
<p>Possible uuid values:</p> <dl> 
<dt><b>&quot;panu&quot;, &quot;00001115-0000-1000-8000-00805f9b34fb&quot;</b></dt> 
<dd>Personal Network User role.</dd> 
<dt><b>&quot;nap&quot;, &quot;00001116-0000-1000-8000-00805f9b34fb&quot;</b></dt> 
<dd>Network Access Point role.</dd> 
<dt><b>&quot;gn&quot;, &quot;00001117-0000-1000-8000-00805f9b34fb&quot;</b></dt> 
<dd>Group Network role.</dd>
</dl><p>Initially no network server SDP is provided. Only after this method a SDP record will be available and the BNEP server will be ready for incoming connections.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.AlreadyExists</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><h3>void Unregister(string uuid)</h3>
<p>Unregisters the server for provided UUID which was previously registered with <b>Register()</b> method.</p>
<p>All servers will be automatically unregistered when the calling application terminates.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl>
