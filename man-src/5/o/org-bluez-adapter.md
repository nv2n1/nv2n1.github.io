---
title: "org.bluez.Adapter(5)"
name: "org-bluez-adapter"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-adapter/"
description: "org.bluez.Adapter – BlueZ D-Bus Adapter API documentation"
---

<p>org.bluez.Adapter - BlueZ D-Bus Adapter API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.Adapter1</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}</dd> 
<dt><b>Used by</b></dt> 
<dd><b><a href="/docs/linux/man/1-bluetoothctl/">bluetoothctl</a>(1)</b>, <b>bluetoothctl-scan(1)</b></dd>
</dl><h3>Methods</h3> <h3>void StartDiscovery()</h3>
<p>Starts device discovery session which may include starting an inquiry and/or scanning procedures and remote device name resolving.</p>
<p>Use <b>StopDiscovery</b> to release the sessions acquired.</p>
<p>This process will start creating Device objects as new devices are discovered.</p>
<p>During discovery RSSI delta-threshold is imposed.</p>
<p>Each client can request a single device discovery session per adapter.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.NotReady</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 
 
<dt><b>org.bluez.Error.InProgress</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; scan &lt;on/off/bredr/le&gt;</dd>
</dl><h3>void StopDiscovery()</h3>
<p>Stops device discovery session started by <b>StartDiscovery</b>.</p>
<p>Note that a discovery procedure is shared between all discovery sessions thus calling StopDiscovery will only release a single session and discovery will stop when all sessions from all clients have finished.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.NotReady</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 
 
<dt><b>org.bluez.Error.NotAuthorized</b></dt> 

</dl><h3>void RemoveDevice(object device)</h3>
<p>Removes the remote device object at the given path including cached information such as bonding information.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; remove &lt;dev&gt;</dd>
</dl><h3>void SetDiscoveryFilter(dict filter)</h3>
<p>Sets the device discovery filter for the caller. When this method is called with no filter parameter, filter is removed.</p>
<p>Possible filter values:</p> <dl> 
<dt><b>array{string} UUIDs</b></dt> 
<dd>Filter by service UUIDs, empty means match <i>any</i> UUID. <p>When a remote device is found that advertises any UUID from UUIDs, it will be reported if:</p> </dd>
</dl> <ul> <li><b>Pathloss</b> and <b>RSSI</b> are both empty.</li> <li>only <b>Pathloss</b> param is set, device advertise TX power, and computed pathloss is less than Pathloss param.</li> <li>only <b>RSSI</b> param is set, and received RSSI is higher than RSSI param.</li>
</ul>
<dl> 
<dt><b>int16 RSSI</b></dt> 
<dd>RSSI threshold value. <p>PropertiesChanged signals will be emitted for already existing Device objects, with updated RSSI value. If one or more discovery filters have been set, the RSSI delta-threshold, that is imposed by StartDiscovery by default, will not be applied.</p> </dd> 
<dt><b>uint16 Pathloss</b></dt> 
<dd>Pathloss threshold value. <p>PropertiesChanged signals will be emitted for already existing Device objects, with updated Pathloss value.</p> </dd> 
<dt><b>string Transport (Default &quot;auto&quot;)</b></dt> 
<dd>Transport parameter determines the type of scan. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>&quot;auto&quot;</b></dt> 
<dd>Interleaved scan, use LE, BREDR, or both, depending on what's currently enabled.</dd> 
<dt><b>&quot;bredr&quot;</b></dt> 
<dd>BR/EDR inquiry only.</dd> 
<dt><b>&quot;le&quot;</b></dt> 
<dd>LE scan only.</dd>
</dl>
<dl> 
<dt><b>bool DuplicateData (Default false)</b></dt> 
<dd>Disables duplicate detection of advertisement data. <p>When enabled PropertiesChanged signals will be generated for either ManufacturerData and ServiceData every time they are discovered.</p> </dd> 
<dt><b>bool Discoverable (Default false)</b></dt> 
<dd>Make adapter discoverable while discovering, if the adapter is already discoverable setting this filter won't do anything.</dd> 
<dt><b>string Pattern (Default none)</b></dt> 
<dd>Discover devices where the pattern matches either the prefix of the address or device name which is convenient way to limited the number of device objects created during a discovery. <p>When set disregards device discoverable flags.</p> <p>Note: The pattern matching is ignored if there are other client that don't set any pattern as it work as a logical OR, also setting empty string &quot;&quot; pattern will match any device found.</p> </dd> 
<dt><b>bool AutoConnect (Default false)</b></dt> 
<dd>Connect to discovered devices automatically if a Pattern has been set and it matches the device address or name and it is connectable.</dd>
</dl><p>When discovery filter is set, Device objects will be created as new devices with matching criteria are discovered regardless of they are connectable or discoverable which enables listening to non-connectable and non-discoverable devices.</p>
<p>When multiple clients call SetDiscoveryFilter, their filters are internally merged, and notifications about new devices are sent to all clients. Therefore, each client must check that device updates actually match its filter.</p>
<p>When SetDiscoveryFilter is called multiple times by the same client, last filter passed will be active for given client.</p>
<p>SetDiscoveryFilter can be called before StartDiscovery. It is useful when client will create first discovery session, to ensure that proper scan will be started right after call to StartDiscovery.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.NotReady</b></dt> 
 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>[scan] &gt; uuids [all/uuid1 uuid2 ...]</dd> 
<dt><b>bluetoothctl</b></dt> 
<dd>[scan] &gt; rssi [rssi]</dd> 
<dt><b>bluetoothctl</b></dt> 
<dd>[scan] &gt; pathloss [pathloss]</dd> 
<dt><b>bluetoothctl</b></dt> 
<dd>[scan] &gt; transport [auto/bredr/le]</dd> 
<dt><b>bluetoothctl</b></dt> 
<dd>[scan] &gt; duplicate-data [on/off]</dd> 
<dt><b>bluetoothctl</b></dt> 
<dd>[scan] &gt; discoverable [on/off]</dd> 
<dt><b>bluetoothctl</b></dt> 
<dd>[scan] &gt; pattern [value]</dd> 
<dt><b>bluetoothctl</b></dt> 
<dd>[scan] &gt; clear [filter]</dd>
</dl><h3>array{string} GetDiscoveryFilters()</h3>
<p>Returns available filters that can be given to <b>SetDiscoveryFilter</b>.</p>
<p>Possible errors: None</p> <h3>object ConnectDevice(dict properties) [experimental]</h3>
<p>Connects to device without need of performing General Discovery.</p>
<p>Connection mechanism is similar to Connect method on <b>org.bluez.Device1(5)</b> interface with exception that this method returns success when physical connection is established and you can specify bearer to connect with parameter.</p>
<p>After this method returns, services discovery will continue and any supported profile will be connected. There is no need for calling Connect on Device1 after this call. If connection was successful this method returns object path to created device object or device that already exist.</p>
<p>Possible properties values:</p> <dl> 
<dt><b>string Address (Mandatory)</b></dt> 
<dd>The Bluetooth device address of the remote device.</dd> 
<dt><b>string AddressType (Default &quot;BR/EDR&quot;)</b></dt> 
<dd>The Bluetooth device Address Type. This is address type that should be used for initial connection. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>&quot;public&quot;</b></dt> 
<dd>Public address</dd> 
<dt><b>&quot;random&quot;</b></dt> 
<dd>Random address</dd>
</dl>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.AlreadyExists</b></dt> 
 
<dt><b>org.bluez.Error.NotSupported</b></dt> 
 
<dt><b>org.bluez.Error.NotReady</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><h3>Properties</h3> <h3>string Address [readonly]</h3>
<p>The Bluetooth device address.</p> <h3>string AddressType [readonly]</h3>
<p>The Bluetooth Address Type. For dual-mode and BR/EDR only adapter this defaults to &quot;public&quot;. Single mode LE adapters may have either value. With privacy enabled this contains type of Identity Address and not type of address used for connection.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;public&quot;</b></dt> 
<dd>Public address.</dd> 
<dt><b>&quot;random&quot;</b></dt> 
<dd>Random address.</dd>
</dl><h3>string Name [readonly]</h3>
<p>The Bluetooth system name (pretty hostname).</p>
<p>This property is either a static system default or controlled by an external daemon providing access to the pretty hostname configuration.</p> <h3>string Alias [readwrite]</h3>
<p>The Bluetooth friendly name. This value can be changed.</p>
<p>In case no alias is set, it will return the system provided name. Setting an empty string as alias will convert it back to the system provided name.</p>
<p>When resetting the alias with an empty string, the property will default back to system name.</p>
<p>On a well configured system, this property never needs to be changed since it defaults to the system name and provides the pretty hostname.</p>
<p>Only if the local name needs to be different from the pretty hostname, this property should be used as last resort.</p>
<p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; system-alias &lt;name&gt;</dd> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; reset-alias</dd>
</dl><h3>uint32 Class [readonly]</h3>
<p>The Bluetooth class of device.</p>
<p>This property represents the value that is either automatically configured by DMI/ACPI information or provided as static configuration.</p> <h3>boolean Connectable [readwrite]</h3>
<p>Set an adapter to connectable or non-connectable. This is a global setting and should only be used by the settings application.</p>
<p>Setting this property to false will set the Discoverable property of the adapter to false as well, which will not be reverted if Connectable is set back to true.</p>
<p>If required, the application will need to manually set Discoverable to true.</p>
<p>Note that this property only affects incoming connections.</p> <h3>boolean Powered [readwrite]</h3>
<p>Switch an adapter on or off. This will also set the appropriate connectable state of the controller.</p>
<p>The value of this property is not persistent. After restart or unplugging of the adapter it will reset back to false.</p>
<p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; power &lt;on/off&gt;</dd>
</dl><h3>string PowerState [readonly, experimental]</h3>
<p>The power state of an adapter.</p>
<p>The power state will show whether the adapter is turning off, or turning on, as well as being on or off.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;on&quot;</b></dt> 
<dd>Powered on.</dd> 
<dt><b>&quot;off&quot;</b></dt> 
<dd>Powered off</dd> 
<dt><b>&quot;off-enabling&quot;</b></dt> 
<dd>Transitioning from &quot;off&quot; to &quot;on&quot;.</dd> 
<dt><b>&quot;on-disabling&quot;</b></dt> 
<dd>Transitioning from &quot;on&quot; to &quot;off&quot;.</dd> 
<dt><b>&quot;off-blocked&quot;</b></dt> 
<dd>Blocked by rfkill.</dd>
</dl><h3>boolean Discoverable [readwrite] (Default: false)</h3>
<p>Switch an adapter to discoverable or non-discoverable to either make it visible or hide it. This is a global setting and should only be used by the settings application.</p>
<p>If the DiscoverableTimeout is set to a non-zero value then the system will set this value back to false after the timer expired.</p>
<p>In case the adapter is switched off, setting this value will fail.</p>
<p>When changing the Powered property the new state of this property will be updated via a PropertiesChanged signal.</p>
<p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; discoverable &lt;on/off&gt;</dd>
</dl><h3>boolean Pairable [readwrite] (Default: true)</h3>
<p>Switch an adapter to pairable or non-pairable. This is a global setting and should only be used by the settings application.</p>
<p>Note that this property only affects incoming pairing requests.</p>
<p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; pairable &lt;on/off&gt;</dd>
</dl><h3>uint32 PairableTimeout [readwrite] (Default: 0)</h3>
<p>The pairable timeout in seconds. A value of zero means that the timeout is disabled and it will stay in pairable mode forever.</p> <h3>uint32 DiscoverableTimeout [readwrite] (Default: 180)</h3>
<p>The discoverable timeout in seconds. A value of zero means that the timeout is disabled and it will stay in discoverable/limited mode forever.</p>
<p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; discoverable-timeout [value]</dd>
</dl><h3>boolean Discovering [readonly]</h3>
<p>Indicates that a device discovery procedure is active.</p> <h3>array{string} UUIDs [readonly]</h3>
<p>List of 128-bit UUIDs that represents the available local services.</p> <h3>string Modalias [readonly, optional]</h3>
<p>Local Device ID information in modalias format used by the kernel and udev.</p> <h3>array{string} Roles [readonly]</h3>
<p>List of supported roles.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;central&quot;</b></dt> 
<dd>Supports the central role.</dd> 
<dt><b>&quot;peripheral&quot;</b></dt> 
<dd>Supports the peripheral role.</dd> 
<dt><b>&quot;central-peripheral&quot;</b></dt> 
<dd>Supports both roles concurrently.</dd>
</dl><h3>array{string} ExperimentalFeatures [readonly, optional]</h3>
<p>List of 128-bit UUIDs that represents the experimental features currently enabled.</p> <h3>uint16 Manufacturer [readonly]</h3>
<p>The manufacturer of the device, as a uint16 company identifier defined by the Core Bluetooth Specification.</p> <h3>byte Version [readonly]</h3>
<p>The Bluetooth version supported by the device, as a core version code defined by the Core Bluetooth Specification.</p>
