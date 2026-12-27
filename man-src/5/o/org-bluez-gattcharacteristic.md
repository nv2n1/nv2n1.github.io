---
title: "org.bluez.GattCharacteristic(5)"
name: "org-bluez-gattcharacteristic"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-gattcharacteristic/"
description: "org.bluez.GattCharacteristic – BlueZ D-Bus GattCharacteristic API documentation"
---

<p>org.bluez.GattCharacteristic - BlueZ D-Bus GattCharacteristic API documentation</p> <h2>Description</h2>
<p>GATT local/server and remote/client characteristic attribute representation share the same high-level D-Bus API.</p>
<p>Local/Server refers to GATT based characteristics exported by a plugin or an external application.</p>
<p>Remote/Client refers to GATT characteristics exported by the peer.</p> <h2>Interface</h2> <h3>Client</h3> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.GattCharacteristic1</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}/dev_{BDADDR}/service#/char#</dd> 
<dt><b>Used by</b></dt> 
<dd><b>bluetoothctl-gatt(1)</b></dd>
</dl><h3>Server</h3> <dl> 
<dt><b>Service</b></dt> 
<dd>unique name</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.GattCharacteristic1</dd> 
<dt><b>Object path</b></dt> 
<dd>freely definable</dd>
</dl><h3>Methods</h3> <h3>array{byte} ReadValue(dict options)</h3>
<p>Issues a request to read the value of the characteristic and returns the value if the operation was successful.</p>
<p>Possible options:</p> <dl> 
<dt><b>uint16 offset</b></dt> 
<dd>Read start offset in bytes.</dd> 
<dt><b>uint16 mtu (server only)</b></dt> 
<dd>Exchange MTU in bytes.</dd> 
<dt><b>object device (server only)</b></dt> 
<dd>Device object.</dd> 
<dt><b>string link (server only)</b></dt> 
<dd>Link type. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>&quot;BR/EDR&quot;</b></dt> 
 
<dt><b>&quot;LE&quot;</b></dt> 

</dl>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.Failed</b></dt> 
<dd>Possible values: string 0x80 - 0x9f</dd> 
<dt><b>org.bluez.Error.InProgress</b></dt> 
 
<dt><b>org.bluez.Error.NotPermitted</b></dt> 
 
<dt><b>org.bluez.Error.NotAuthorized</b></dt> 
 
<dt><b>org.bluez.Error.InvalidOffset</b></dt> 
 
<dt><b>org.bluez.Error.NotSupported</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; gatt.read [offset]</dd>
</dl><h3>void WriteValue(array{byte} value, dict options)</h3>
<p>Issues a request to write the value of the characteristic.</p>
<p>Possible options:</p> <dl> 
<dt><b>uint16 offset</b></dt> 
<dd>Write start offset in bytes.</dd> 
<dt><b>string type</b></dt> 
<dd>Possible values:</dd>
</dl> <dl> 
<dt><b>&quot;command&quot;</b></dt> 
<dd>Use Write without response procedure.</dd> 
<dt><b>&quot;request&quot;</b></dt> 
<dd>Use Write with response procedure.</dd> 
<dt><b>&quot;reliable&quot;</b></dt> 
<dd>Use Reliable Write procedure.</dd>
</dl>
<dl> 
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
<dd>Possible values: string 0x80 - 0x9f</dd> 
<dt><b>org.bluez.Error.InProgress</b></dt> 
 
<dt><b>org.bluez.Error.NotPermitted</b></dt> 
 
<dt><b>org.bluez.Error.InvalidValueLength</b></dt> 
 
<dt><b>org.bluez.Error.NotAuthorized</b></dt> 
 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.ImproperlyConfigured</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; gatt.write &lt;data=xx xx ...&gt; [offset] [type]</dd>
</dl><h3>fd, uint16 AcquireWrite(dict options) [optional]</h3>
<p>Acquire file descriptor and MTU for writing. Only sockets are supported. Usage of WriteValue will be locked causing it to return NotPermitted error.</p>
<p>For server the MTU returned shall be equal or smaller than the negotiated MTU.</p>
<p>For client it only works with characteristic that has <b>WriteAcquired</b> property which relies on write-without-response <b>Flag</b>.</p>
<p>To release the lock the client shall close the file descriptor, a HUP is generated in case the device is disconnected.</p>
<p>Note: the MTU can only be negotiated once and is symmetric therefore this method may be delayed in order to have the exchange MTU completed, because of that the file descriptor is closed during reconnections as the MTU has to be renegotiated.</p>
<p>Possible options:</p> <dl> 
<dt><b>object device</b></dt> 
<dd>Object Device (Server only).</dd> 
<dt><b>uint16 mtu</b></dt> 
<dd>Exchanged MTU (Server only).</dd> 
<dt><b>string link</b></dt> 
<dd>Link type (Server only). <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>&quot;BR/EDR&quot;</b></dt> 
 
<dt><b>&quot;LE&quot;</b></dt> 

</dl>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.Failed</b></dt> 
 
<dt><b>org.bluez.Error.NotSupported</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; gatt.acquire-write</dd>
</dl><h3>fd, uint16 AcquireNotify(dict options) [optional]</h3>
<p>Acquire file descriptor and MTU for notify. Only sockets are support.</p>
<p>Usage of StartNotify will be locked causing it to return <b>org.bluez.Error.NotPermitted</b>.</p>
<p>For server the MTU returned shall be equal or smaller than the negotiated MTU.</p>
<p>Only works with characteristic that has <b>NotifyAcquired</b> property which relies on presence of <b>&quot;notify&quot; or &quot;indicate&quot;</b> <b>Flag</b> and no other client have called <b>StartNotify()</b>.</p>
<p>Notification are enabled during this procedure so <b>StartNotify()</b> shall not be called, any notification will be dispatched via file descriptor therefore the Value property is not affected during the time where notify has been acquired.</p>
<p>To release the lock the client shall close the file descriptor, a HUP is generated in case the device is disconnected.</p>
<p>As a client if indication procedure is used the confirmation is generated automatically once received, for a server if the file descriptor is writable (POLLOUT) then upon receiving a confirmation from the client one byte (0x01) is written to the file descriptor.</p>
<p>Note: the MTU can only be negotiated once and is symmetric therefore this method may be delayed in order to have the exchange MTU completed, because of that the file descriptor is closed during reconnections as the MTU has to be renegotiated.</p>
<p>Possible options:</p> <dl> 
<dt><b>object device</b></dt> 
<dd>Object Device (Server only).</dd> 
<dt><b>uint16 mtu</b></dt> 
<dd>Exchanged MTU (Server only).</dd> 
<dt><b>string link</b></dt> 
<dd>Link type (Server only). <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>&quot;BR/EDR&quot;</b></dt> 
 
<dt><b>&quot;LE&quot;</b></dt> 

</dl>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.Failed</b></dt> 
 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.NotPermitted</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; gatt.acquire-notify</dd>
</dl><h3>void StartNotify()</h3>
<p>Starts a notification session from this characteristic if it supports value notifications or indications.</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.Failed</b></dt> 
 
<dt><b>org.bluez.Error.NotPermitted</b></dt> 
 
<dt><b>org.bluez.Error.InProgress</b></dt> 
 
<dt><b>org.bluez.Error.NotConnected</b></dt> 
 
<dt><b>org.bluez.Error.NotSupported</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; gatt.notify &lt;on/off&gt;</dd>
</dl><h3>void StopNotify()</h3>
<p>Stops or cancel session previously created by <b>StartNotify()</b>.</p>
<p>Note that notifications from a characteristic are shared between sessions thus calling StopNotify will release a single session.</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><h3>void Confirm() [noreply, optional] (Server only)</h3>
<p>Confirms value was received.</p>
<p>Possible Errors:</p>
<p>org.bluez.Error.Failed</p> <h3>Properties</h3> <h3>string UUID [read-only]</h3>
<p>128-bit characteristic UUID.</p> <h3>object Service [read-only]</h3>
<p>Object path of the GATT service the characteristic belongs to.</p> <h3>array{byte} Value [read-only, optional]</h3>
<p>The cached value of the characteristic. This property gets updated only after a successful read request and when a notification or indication is received, upon which a PropertiesChanged signal will be emitted.</p> <h3>boolean WriteAcquired [read-only, optional]</h3>
<p>True, if this characteristic has been acquired by any client using AcquireWrite.</p>
<p>For client properties is omitted in case 'write-without-response' flag is not set.</p>
<p>For server the presence of this property indicates that AcquireWrite is supported.</p> <h3>boolean NotifyAcquired [read-only, optional]</h3>
<p>True, if this characteristic has been acquired by any client using AcquireNotify.</p>
<p>For client this properties is omitted in case 'notify' flag is not set.</p>
<p>For server the presence of this property indicates that AcquireNotify is supported.</p> <h3>boolean Notifying [read-only, optional]</h3>
<p>True, if notifications or indications on this characteristic are currently enabled.</p> <h3>array{string} Flags [read-only]</h3>
<p>Defines how the characteristic value can be used. See Core spec &quot;Table 3.5: Characteristic Properties bit field&quot;, and &quot;Table 3.8: Characteristic Extended Properties bit field&quot;.</p>
<p>The &quot;x-notify&quot; and &quot;x-indicate&quot; flags restrict access to notifications and indications by imposing write restrictions on a characteristic's client characteristic configuration descriptor.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;broadcast&quot;</b></dt> 
 
<dt><b>&quot;read&quot;</b></dt> 
 
<dt><b>&quot;write-without-response&quot;</b></dt> 
 
<dt><b>&quot;write&quot;</b></dt> 
 
<dt><b>&quot;notify&quot;</b></dt> 
 
<dt><b>&quot;indicate&quot;</b></dt> 
 
<dt><b>&quot;authenticated-signed-writes&quot;</b></dt> 
 
<dt><b>&quot;extended-properties&quot;</b></dt> 
 
<dt><b>&quot;reliable-write&quot;</b></dt> 
 
<dt><b>&quot;writable-auxiliaries&quot;</b></dt> 
 
<dt><b>&quot;encrypt-read&quot;</b></dt> 
 
<dt><b>&quot;encrypt-write&quot;</b></dt> 
 
<dt><b>&quot;encrypt-notify&quot; (Server only)</b></dt> 
 
<dt><b>&quot;encrypt-indicate&quot; (Server only)</b></dt> 
 
<dt><b>&quot;encrypt-authenticated-read&quot;</b></dt> 
 
<dt><b>&quot;encrypt-authenticated-write&quot;</b></dt> 
 
<dt><b>&quot;encrypt-authenticated-notify&quot; (Server only)</b></dt> 
 
<dt><b>&quot;encrypt-authenticated-indicate&quot; (Server only)</b></dt> 
 
<dt><b>&quot;secure-read&quot; (Server only)</b></dt> 
 
<dt><b>&quot;secure-write&quot; (Server only)</b></dt> 
 
<dt><b>&quot;secure-notify&quot; (Server only)</b></dt> 
 
<dt><b>&quot;secure-indicate&quot; (Server only)</b></dt> 
 
<dt><b>&quot;authorize&quot;</b></dt> 

</dl><h3>uint16 Handle [read-only] (Client Only)</h3>
<p>Characteristic handle.</p> <h3>uint16 Handle [read-write, optional] (Server Only)</h3>
<p>Characteristic handle. When available in the server it would attempt to use to allocate into the database which may fail, to auto allocate the value 0x0000 shall be used which will cause the allocated handle to be set once registered.</p> <h3>uint16 MTU [read-only]</h3>
<p>Characteristic MTU, this is valid both for <b>ReadValue()</b> and <b>WriteValue()</b> but either method can use long procedures when supported.</p>
