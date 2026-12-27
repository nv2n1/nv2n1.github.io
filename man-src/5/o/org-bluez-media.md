---
title: "org.bluez.Media(5)"
name: "org-bluez-media"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-media/"
description: "org.bluez.Media – BlueZ D-Bus Media API documentation"
---

<p>org.bluez.Media - BlueZ D-Bus Media API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.Media1</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}</dd> 
<dt><b>Used by</b></dt> 
<dd><b>bluetoothctl-endpoint(1)</b></dd>
</dl><h3>Methods</h3> <h3>void RegisterEndpoint(object endpoint, dict properties)</h3>
<p>Register a local end point to sender, the sender can register as many end points as it likes.</p>
<p>Note: If the sender disconnects the end points are automatically unregistered.</p>
<p>possible properties:</p> <dl> 
<dt><b>string UUID</b></dt> 
<dd>UUID of the profile which the endpoint is for. <p>UUID must be in the list of SupportedUUIDS.</p> </dd> 
<dt><b>byte Codec</b></dt> 
<dd>Assigned number of codec that the endpoint implements. The values should match the profile specification which is indicated by the UUID.</dd> 
<dt><b>uint32_t Vendor [Optional]</b></dt> 
<dd>Vendor-specific Company ID, Codec ID tuple that the endpoint implements. <p>It shall be set to appropriate value when Vendor Specific Codec (0xff) is used.</p> </dd> 
<dt><b>array{byte} Capabilities</b></dt> 
<dd>Capabilities blob, it is used as it is so the size and byte order must match.</dd> 
<dt><b>array{byte} Metadata [Optional]</b></dt> 
<dd>Metadata blob, it is used as it is so the size and byte order must match.</dd>
</dl><p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
<dd>emitted when interface for the end-point is disabled</dd>
</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; endpoint.register &lt;UUID&gt; &lt;codec[:company]&gt; [capabilities...]</dd>
</dl><h3>void UnregisterEndpoint(object endpoint)</h3>
<p>Unregister sender end point.</p>
<p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; endpoint.unregister &lt;UUID/object&gt;</dd>
</dl><h3>void RegisterPlayer(object player, dict properties)</h3>
<p>Register a media player object to sender, the sender can register as many objects as it likes.</p>
<p>Object must implement at least <b>org.mpris.MediaPlayer2.Player</b> as defined in MPRIS 2.2 spec:</p>
<p>&lt;http://specifications.freedesktop.org/mpris-spec/latest/&gt;</p>
<p>Note: If the sender disconnects its objects are automatically unregistered.</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.NotSupported</b></dt> 

</dl><h3>void UnregisterPlayer(object player)</h3>
<p>Unregister sender media player.</p> <h3>void RegisterApplication(object root, dict options)</h3>
<p>Register endpoints an player objects within root object which must implement <b>org.freedesktop.DBus.ObjectManager</b>.</p>
<p>The application object path together with the D-Bus system bus connection ID define the identification of the application.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.AlreadyExists</b></dt> 

</dl><h3>void UnregisterApplication(object application)</h3>
<p>This unregisters the services that has been previously registered.</p>
<p>The object path parameter must match the same value that has been used on registration.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.DoesNotExist</b></dt> 

</dl><h3>Properties</h3> <h3>array{string} SupportedUUIDs [readonly]</h3>
<p>List of 128-bit UUIDs that represents the supported Endpoint registration.</p> <h3>array{string} SupportedFeatures [readonly]</h3>
<p>List of strings that represent supported special features.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;tx-timestamping&quot;</b></dt> 
<dd>Bluetooth TX timestamping in media stream sockets is supported by BlueZ and kernel. Applications may check kernel support for specific timestamp types via SIOCETHTOOL.</dd>
</dl>
