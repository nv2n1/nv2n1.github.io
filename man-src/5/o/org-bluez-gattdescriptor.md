---
title: "org.bluez.GattDescriptor(5)"
name: "org-bluez-gattdescriptor"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-gattdescriptor/"
description: "org.bluez.GattDescriptor – BlueZ D-Bus GattDescriptor API documentation"
---

<p>org.bluez.GattDescriptor - BlueZ D-Bus GattDescriptor API documentation</p> <h2>Description</h2>
<p>GATT local/server and remote/client descriptor attribute representation share the same high-level D-Bus API.</p>
<p>Local/Server refers to GATT based descriptors exported by a plugin or an external application.</p>
<p>Remote/Client refers to GATT descriptors exported by the peer.</p> <h2>Interface</h2> <h3>Client</h3> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.GattDescriptor1</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}/dev_{BDADDR}/service#/char#/descriptor#</dd> 
<dt><b>Used by</b></dt> 
<dd><b>bluetoothctl-gatt(1)</b></dd>
</dl><h3>Server</h3> <dl> 
<dt><b>Service</b></dt> 
<dd>unique name</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.GattDescriptor1</dd> 
<dt><b>Object path</b></dt> 
<dd>freely definable</dd>
</dl><h3>Methods</h3> <h3>array{byte} ReadValue(dict flags)</h3>
<p>Issues a request to read the value of the descriptor and returns the value if the operation was successful.</p>
<p>Possible options:</p> <dl> 
<dt><b>uint16 offset</b></dt> 
<dd>Read start offset in bytes.</dd> 
<dt><b>object device (server only)</b></dt> 
<dd>Device object.</dd> 
<dt><b>string link</b></dt> 
<dd>Link type (Server only). <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>&quot;BR/EDR&quot;</b></dt> 
 
<dt><b>&quot;LE&quot;</b></dt> 

</dl>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.Failed</b></dt> 
 
<dt><b>org.bluez.Error.InProgress</b></dt> 
 
<dt><b>org.bluez.Error.NotPermitted</b></dt> 
 
<dt><b>org.bluez.Error.NotAuthorized</b></dt> 
 
<dt><b>org.bluez.Error.NotSupported</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>[gatt] &gt; read [offset]</dd>
</dl><h3>void WriteValue(array{byte} value, dict flags)</h3>
<p>Issues a request to write the value of the descriptor.</p>
<p>Possible flags:</p> <dl> 
<dt><b>uint16 offset</b></dt> 
<dd>Write start offset in bytes.</dd> 
<dt><b>uint16 mtu</b></dt> 
<dd>Exchanged MTU (Server only).</dd> 
<dt><b>object device</b></dt> 
<dd>Device path (Server only).</dd> 
<dt><b>string link</b></dt> 
<dd>Link type (Server only). <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>&quot;BR/EDR&quot;</b></dt> 
 
<dt><b>&quot;LE&quot;</b></dt> 

</dl>
<dl> 
<dt><b>boolean prepare-authorize</b></dt> 
<dd>True if prepare authorization request.</dd>
</dl><p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.Failed</b></dt> 
 
<dt><b>org.bluez.Error.InProgress</b></dt> 
 
<dt><b>org.bluez.Error.NotPermitted</b></dt> 
 
<dt><b>org.bluez.Error.InvalidValueLength</b></dt> 
 
<dt><b>org.bluez.Error.NotAuthorized</b></dt> 
 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.ImproperlyConfigured</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>[gatt] &gt; write &lt;data=xx ...&gt; [offset] [type]</dd>
</dl><h3>Properties</h3> <h3>string UUID [read-only]</h3>
<p>128-bit descriptor UUID.</p> <h3>object Characteristic [read-only]</h3>
<p>Object path of the GATT characteristic the descriptor belongs to.</p> <h3>array{byte} Value [read-only, optional]</h3>
<p>The cached value of the descriptor. This property gets updated only after a successful read request, upon which a PropertiesChanged signal will be emitted.</p> <h3>array{string} Flags [read-only]</h3>
<p>Defines how the descriptor value can be used.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;read&quot;</b></dt> 
 
<dt><b>&quot;write&quot;</b></dt> 
 
<dt><b>&quot;encrypt-read&quot;</b></dt> 
 
<dt><b>&quot;encrypt-write&quot;</b></dt> 
 
<dt><b>&quot;encrypt-authenticated-read&quot;</b></dt> 
 
<dt><b>&quot;encrypt-authenticated-write&quot;</b></dt> 
 
<dt><b>&quot;secure-read&quot; (Server Only)</b></dt> 
 
<dt><b>&quot;secure-write&quot; (Server Only)</b></dt> 
 
<dt><b>&quot;authorize&quot;</b></dt> 

</dl><h3>uint16 Handle [read-only] (Client Only)</h3>
<p>Descriptor handle.</p> <h3>uint16 Handle [read-write, optional] (Server Only)</h3>
<p>Descriptor handle. When available in the server it would attempt to use to allocate into the database which may fail, to auto allocate the value 0x0000 shall be used which will cause the allocated handle to be set once registered.</p>
