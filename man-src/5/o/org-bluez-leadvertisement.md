---
title: "org.bluez.LEAdvertisement(5)"
name: "org-bluez-leadvertisement"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-leadvertisement/"
description: "org.bluez.LEAdvertisement – BlueZ D-Bus LEAdvertisement API documentation"
---

<p>org.bluez.LEAdvertisement - BlueZ D-Bus LEAdvertisement API documentation</p> <h2>Description</h2>
<p>Advertising packets are structured data which is broadcast on the LE Advertising channels and available for all devices in range. Because of the limited space available in LE Advertising packets, each packet's contents must be carefully controlled.</p>
<p><b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b> acts as a store for the Advertisement Data which is meant to be sent. It constructs the correct Advertisement Data from the structured data and configured the kernel to send the correct advertisement.</p> <h2>Interface</h2>
<p>Specifies the Advertisement Data to be broadcast and some advertising parameters. Properties which are not present will not be included in the data. Required advertisement data types will always be included. All UUIDs are 128-bit versions in the API, and 16 or 32-bit versions of the same UUID will be used in the advertising data as appropriate.</p> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.LEAdvertisement1</dd> 
<dt><b>Object path</b></dt> 
<dd>freely definable</dd> 
<dt><b>Used by</b></dt> 
<dd><b>bluetoothctl-advertise(1)</b></dd>
</dl><h3>Methods</h3> <h3>void Release() [noreply]</h3>
<p>This method gets called when the <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b> removes the Advertisement.</p>
<p>A client can use it to do cleanup tasks. There is no need to call <b>UnregisterAdvertisement()</b> because when this method gets called it has already been unregistered.</p> <h3>Properties</h3> <h3>string Type [readonly]</h3>
<p>Determines the type of advertising packet requested.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;broadcast&quot;</b></dt> 
 
<dt><b>&quot;peripheral&quot;</b></dt> 

</dl><h3>array{string} ServiceUUIDs [readonly, optional]</h3>
<p>List of UUIDs to include in the &quot;Service UUID&quot; field of the Advertising Data.</p> <h3>dict ManufacturerData [readonly, optional]</h3>
<p>Manufacturer Data fields to include in the Advertising Data.</p>
<p>Keys are the Manufacturer ID to associate with the data.</p> <h3>array{string} SolicitUUIDs [readonly, optional]</h3>
<p>List of UUIDs to include in the &quot;Service Solicitation&quot; field of the Advertising Data.</p> <h3>dict ServiceData [readonly, optional]</h3>
<p>Service Data elements to include in the Advertising Data.</p>
<p>The keys are the UUID to associate with the data.</p> <h3>dict Data [readonly, optional]</h3>
<p>Advertising Data to include.</p>
<p>Key is the advertising type and value is the data as byte array.</p>
<p>Note: Types already handled by other properties shall not be used.</p>
<p>Possible values:</p> <dl> 
<dt><b>&lt;type&gt;</b></dt> 
<dd>&lt;byte array&gt;</dd>
</dl><dl> 
<dt><b>Example:</b></dt> 
<dd>&lt;Transport Discovery&gt; &lt;Organization Flags...&gt; 0x26 0x01 0x01...</dd>
</dl><h3>array{string} ScanResponseServiceUUIDs [readonly, optional, experimental]</h3>
<p>List of UUIDs to include in the &quot;Service UUID&quot; field of the Scan Response Data.</p> <h3>dict ScanResponseManufacturerData [readonly, optional, experimental]</h3>
<p>Manufacturer Data fields to include in the Scan Response Data.</p>
<p>Keys are the Manufacturer ID to associate with the data.</p> <h3>array{string} ScanResponseSolicitUUIDs [readonly, optional, experimental]</h3>
<p>List of UUIDs to include in the &quot;Service Solicitation&quot; field of the Scan Response Data.</p> <h3>dict ScanResponseServiceData [readonly, optional, experimental]</h3>
<p>Service Data elements to include in the Scan Response Data.</p>
<p>The keys are the UUID to associate with the data.</p> <h3>dict ScanResponseData [readonly, optional, experimental]</h3>
<p>Scan Response Data to include.</p>
<p>Key is the advertising type and value is the data as byte array.</p> <h3>bool Discoverable [readonly, optional]</h3>
<p>Advertise as general discoverable. When present this will override adapter Discoverable property.</p>
<p>Note: This property shall not be set when <b>Type</b> is set to &quot;broadcast&quot;.</p> <h3>uint16 DiscoverableTimeout [readonly, optional]</h3>
<p>The discoverable timeout in seconds. A value of zero means that the timeout is disabled and it will stay in discoverable/limited mode forever.</p>
<p>Note: This property shall not be set when <b>Type</b> is set to &quot;broadcast&quot;.</p> <h3>array{string} Includes [readonly, optional]</h3>
<p>List of features to be included in the advertising packet.</p>
<p>Possible values:</p>
<p>See <b>org.bluez.LEAdvertisingManager(5)</b> <b>SupportedIncludes</b> property.</p> <h3>string LocalName [readonly, optional]</h3>
<p>Local name to be used in the advertising report. If the string is too big to fit into the packet it will be truncated.</p>
<p>If this property is available 'local-name' cannot be present in the <b>Includes</b>.</p> <h3>uint16 Appearance [readonly, optional]</h3>
<p>Appearance to be used in the advertising report.</p>
<p>Possible values: as found on GAP Service.</p> <h3>uint16 Duration [readonly, optional]</h3>
<p>Rotation duration of the advertisement in seconds.</p>
<p>If there are other applications advertising no duration is set the default is 2 seconds.</p> <h3>uint16 Timeout [readonly, optional]</h3>
<p>Timeout of the advertisement in seconds. This defines the lifetime of the advertisement.</p> <h3>string SecondaryChannel [readonly, optional]</h3>
<p>Secondary channel to be used.</p>
<p>Primary channel is always set to &quot;1M&quot; except when &quot;Coded&quot; is set.</p>
<p>Possible value:</p> <dl> 
<dt><b>&quot;1M&quot; (default)</b></dt> 
 
<dt><b>&quot;2M&quot;</b></dt> 
 
<dt><b>&quot;Coded&quot;</b></dt> 

</dl><h3>uint32 MinInterval [readonly, optional]</h3>
<p>Minimum advertising interval to be used by the advertising set, in milliseconds.</p>
<p>Acceptable values are in the range [20ms, 10,485s].</p>
<p>If the provided MinInterval is larger than the provided MaxInterval, the registration will return failure.</p> <h3>uint32 MaxInterval [readonly, optional]</h3>
<p>Maximum advertising interval to be used by the advertising set, in milliseconds.</p>
<p>Acceptable values are in the range [20ms, 10,485s].</p>
<p>If the provided MinInterval is larger than the provided MaxInterval, the registration will return failure.</p> <h3>int16 TxPower [readonly, optional]</h3>
<p>Requested transmission power of this advertising set.</p>
<p>The provided value is used only if the &quot;CanSetTxPower&quot; feature is enabled on the <b>org.bluez.LEAdvertisingManager(5)</b>.</p>
<p>Values must be in range [-127 to +20], where units are in dBm.</p> <h3>byte Instance [read-write, optional]</h3>
<p>Instance of the advertisement. Set by bluetoothd after advertisement is registered with <b>org.bluez.LEAdvertisingManager(5)</b>.</p>
