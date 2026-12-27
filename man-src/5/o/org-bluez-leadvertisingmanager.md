---
title: "org.bluez.LEAdvertisingManager(5)"
name: "org-bluez-leadvertisingmanager"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-leadvertisingmanager/"
description: "org.bluez.LEAdvertisingManager – BlueZ D-Bus LEAvertisingManager API documentation"
---

<p>org.bluez.LEAdvertisingManager - BlueZ D-Bus LEAvertisingManager API documentation</p> <h2>Interface</h2>
<p>The Advertising Manager allows external applications to register Advertisement Data which should be broadcast to devices. Advertisement Data elements must follow the API for LE Advertisement Data described above.</p> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.LEAdvertisingManager1</dd> 
<dt><b>Object path</b></dt> 
<dd>/org/bluez/{hci0,hci1,...}</dd> 
<dt><b>Used by</b></dt> 
<dd><b><a href="/docs/linux/man/1-bluetoothctl/">bluetoothctl</a>(1)</b></dd>
</dl><h3>Methods</h3> <h3>void RegisterAdvertisement(object advertisement, dict options)</h3>
<p>Registers an advertisement object to be sent over the LE Advertising channel.</p>
<p>The service must implement <b>org.bluez.LEAdvertisement(5)</b> interface.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
<dd>Indicates that the object has invalid or conflicting properties.</dd> 
<dt><b>org.bluez.Error.AlreadyExists</b></dt> 
<dd>Indicates the object is already registered.</dd> 
<dt><b>org.bluez.Error.InvalidLength</b></dt> 
<dd>Indicates that the data provided generates a data packet which is too long.</dd> 
<dt><b>org.bluez.Error.NotPermitted</b></dt> 
<dd>Indicates the maximum number of advertisement instances has been reached.</dd>
</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; advertise &lt;on/off/type&gt;</dd>
</dl><h3>void UnregisterAdvertisement(object advertisement)</h3>
<p>Unregisters an advertisement that has been previously registered using <b>RegisterAdvertisement()</b>.</p>
<p>The object path parameter must match the same value that has been used on registration.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.DoesNotExist</b></dt> 

</dl><h3>Properties</h3> <h3>byte ActiveInstances [readonly]</h3>
<p>Number of active advertising instances.</p> <h3>byte SupportedInstances [readonly]</h3>
<p>Number of available advertising instances.</p> <h3>array{string} SupportedIncludes [readonly]</h3>
<p>List of supported system includes.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;tx-power&quot;</b></dt> 
 
<dt><b>&quot;appearance&quot;</b></dt> 
 
<dt><b>&quot;local-name&quot;</b></dt> 
 
<dt><b>&quot;rsi&quot;</b></dt> 

</dl><h3>array{string} SupportedSecondaryChannels [readonly]</h3>
<p>List of supported Secondary channels. Secondary channels can be used to advertise with the corresponding PHY.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;1M&quot;</b></dt> 
 
<dt><b>&quot;2M&quot;</b></dt> 
 
<dt><b>&quot;Coded&quot;</b></dt> 

</dl><h3>dict SupportedCapabilities [readonly]</h3>
<p>Enumerates Advertising-related controller capabilities useful to the client.</p>
<p>Possible Values:</p> <dl> 
<dt><b>byte MaxAdvLen</b></dt> 
<dd>Max advertising data length</dd> 
<dt><b>byte MaxScnRspLen</b></dt> 
<dd>Max advertising scan response length</dd> 
<dt><b>int16 MinTxPower</b></dt> 
<dd>Min advertising tx power (dBm)</dd> 
<dt><b>int16 MaxTxPower</b></dt> 
<dd>Max advertising tx power (dBm)</dd>
</dl><h3>array{string} SupportedFeatures [readonly,optional]</h3>
<p>List of supported platform features. If no features are available on the platform, the SupportedFeatures array will be empty.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;CanSetTxPower&quot;</b></dt> 
<dd>Indicates whether platform can specify tx power on each advertising instance.</dd> 
<dt><b>&quot;HardwareOffload&quot;</b></dt> 
<dd>Indicates whether multiple advertising will be offloaded to the controller.</dd>
</dl>
