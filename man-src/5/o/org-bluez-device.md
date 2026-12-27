---
title: "org.bluez.Device(5)"
name: "org-bluez-device"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-device/"
description: "org.bluez.Device – BlueZ D-Bus Device API documentation"
---

<p>org.bluez.Device - BlueZ D-Bus Device API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.Device1</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}/dev_{BDADDR}</dd> 
<dt><b>Used by</b></dt> 
<dd><b><a href="/docs/linux/man/1-bluetoothctl/">bluetoothctl</a>(1)</b></dd>
</dl><h3>Methods</h3> <h3>void Connect()</h3>
<p>Connects all profiles the remote device supports that can be connected to and have been flagged as auto-connectable. If only subset of profiles is already connected it will try to connect currently disconnected ones.</p>
<p>If at least one profile was connected successfully this method will indicate success.</p>
<p>For dual-mode devices only one bearer is connected at time, the conditions are in the following order:</p> <dl> 
<dt>1.</dt> 
<dd>Connect the disconnected bearer if already connected.</dd> 
<dt>2.</dt> 
<dd>Connect first the bonded bearer. If no bearers are bonded or both are skip and check latest seen bearer.</dd> 
<dt>3.</dt> 
<dd>Connect last used bearer, in case the timestamps are the same BR/EDR takes precedence, or in case <b>PreferredBearer</b> has been set to a specific bearer then that is used instead.</dd>
</dl><p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.NotReady</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 
 
<dt><b>org.bluez.Error.InProgress</b></dt> 
 
<dt><b>org.bluez.Error.AlreadyConnected</b></dt> 
 
<dt><b>org.bluez.Error.BREDR.ProfileUnavailable</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; connect &lt;dev&gt; [uuid]</dd>
</dl><h3>void Disconnect()</h3>
<p>Disconnects all connected profiles and then terminates low-level ACL connection.</p>
<p>ACL connection will be terminated even if some profiles were not disconnected properly e.g. due to misbehaving device.</p>
<p>This method can be also used to cancel a preceding Connect call before a reply to it has been received.</p>
<p>For non-trusted devices connected over LE bearer calling this method will disable incoming connections until Connect method is called again.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.NotConnected</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; disconnect [dev] [uuid]</dd>
</dl><h3>void ConnectProfile(string uuid)</h3>
<p>Connects a specific profile of this device. The UUID provided is the remote service UUID for the profile.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.Failed</b></dt> 
 
<dt><b>org.bluez.Error.InProgress</b></dt> 
 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.NotAvailable</b></dt> 
 
<dt><b>org.bluez.Error.NotReady</b></dt> 

</dl><h3>void DisconnectProfile(string uuid)</h3>
<p>Disconnects a specific profile of this device. The profile needs to be registered client profile.</p>
<p>There is no connection tracking for a profile, so as long as the profile is registered this will always succeed.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.Failed</b></dt> 
 
<dt><b>org.bluez.Error.InProgress</b></dt> 
 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.NotSupported</b></dt> 

</dl><h3>void Pair()</h3>
<p>Connects to the remote device and initiate pairing procedure then proceed with service discovery.</p>
<p>If the application has registered its own agent, then that specific agent will be used. Otherwise it will use the default agent.</p>
<p>Only for applications like a pairing wizard it would make sense to have its own agent. In almost all other cases the default agent will handle this just fine.</p>
<p>In case there is no application agent and also no default agent present, this method will fail.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 
 
<dt><b>org.bluez.Error.AlreadyExists</b></dt> 
 
<dt><b>org.bluez.Error.AuthenticationCanceled</b></dt> 
 
<dt><b>org.bluez.Error.AuthenticationFailed</b></dt> 
 
<dt><b>org.bluez.Error.AuthenticationRejected</b></dt> 
 
<dt><b>org.bluez.Error.AuthenticationTimeout</b></dt> 
 
<dt><b>org.bluez.Error.ConnectionAttemptFailed</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; pair [dev]</dd>
</dl><h3>void CancelPairing()</h3>
<p>Cancels a pairing operation initiated by the <b>Pair</b> method.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.DoesNotExist</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; cancel-pairing [dev]</dd>
</dl><h3>array{array{byte}} GetServiceRecords() [experimental]</h3>
<p>Returns all currently known BR/EDR service records for the device. Each individual byte array represents a raw SDP record, as defined by the Bluetooth Service Discovery Protocol specification.</p>
<p>This method is intended to be only used by compatibility layers like Wine, that need to provide access to raw SDP records to support foreign Bluetooth APIs.</p>
<p>General applications should instead use the Profile API for services-related functionality.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.Error.Failed</b></dt> 
 
<dt><b>org.bluez.Error.NotReady</b></dt> 
 
<dt><b>org.bluez.Error.NotConnected</b></dt> 
 
<dt><b>org.bluez.Error.DoesNotExist</b></dt> 

</dl><h3>Signals</h3> <h3>void Disconnected(string reason, string message)</h3>
<p>This signal is launched when a device is disconnected, with the reason of the disconnection.</p>
<p>This could be used by client application, depending on internal policy, to try to reconnect to the device in case of timeout or unknown disconnection, or to try to connect to another device.</p>
<p>Possible reasons:</p> <dl> 
<dt><b>org.bluez.Reason.Unknown</b></dt> 
 
<dt><b>org.bluez.Reason.Timeout</b></dt> 
<dd>Connection timeout. <p>The link supervision timeout has expired for a connection or the synchronization timeout has expired for a broadcast.</p> </dd> 
<dt><b>org.bluez.Reason.Local</b></dt> 
<dd>Connection terminated by local host. <p>The local device terminated the connection, terminated synchronization with a broadcaster, or terminated broadcasting packets.</p> </dd> 
<dt><b>org.bluez.Reason.Remote</b></dt> 
<dd>Connection terminated by remote host. <p>This disconnection can be due to:</p> </dd>
</dl> <ul> <li>the user on the remote device either terminated the connection or stopped broadcasting packets,</li> <li>the remote device terminated the connection because of low resources,</li> <li>the remote device terminated the connection because the device is about to power off.</li>
</ul>
<dl> 
<dt><b>org.bluez.Reason.Authentication</b></dt> 
<dd>Connection terminated due to an authentication failure.</dd> 
<dt><b>org.bluez.Reason.Suspend</b></dt> 
<dd>Connection terminated by local host for suspend.</dd>
</dl><h3>Properties</h3> <h3>string Address [readonly]</h3>
<p>The Bluetooth device address of the remote device.</p> <h3>string AddressType [readonly]</h3>
<p>The Bluetooth device Address Type. For dual-mode and BR/EDR only devices this defaults to &quot;public&quot;. Single mode LE devices may have either value.</p>
<p>If remote device uses privacy than before pairing this represents address type used for connection and Identity Address after pairing.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;public&quot;</b></dt> 
<dd>Public address</dd> 
<dt><b>&quot;random&quot;</b></dt> 
<dd>Random address</dd>
</dl><h3>string Name [readonly, optional]</h3>
<p>The Bluetooth remote name.</p>
<p>This value is only present for completeness. It is better to always use the <b>Alias</b> property when displaying the devices name.</p>
<p>If the <b>Alias</b> property is unset, it will reflect this value which makes it more convenient.</p> <h3>string Icon [readonly, optional]</h3>
<p>Proposed icon name according to the freedesktop.org icon naming specification.</p> <h3>uint32 Class [readonly, optional]</h3>
<p>The Bluetooth class of device of the remote device.</p> <h3>uint16 Appearance [readonly, optional]</h3>
<p>External appearance of device, as found on GAP service.</p> <h3>array{string} UUIDs [readonly, optional]</h3>
<p>List of 128-bit UUIDs that represents the available remote services.</p> <h3>boolean Paired [readonly]</h3>
<p>Indicates if the remote device is paired. Paired means the pairing process where devices exchange the information to establish an encrypted connection has been completed.</p> <h3>boolean Bonded [readonly]</h3>
<p>Indicates if the remote device is bonded. Bonded means the information exchanged on pairing process has been stored and will be persisted.</p> <h3>boolean Connected [readonly]</h3>
<p>Indicates if the remote device is currently connected.</p>
<p>A PropertiesChanged signal indicate changes to this status.</p> <h3>boolean Trusted [readwrite]</h3>
<p>Indicates if the remote is seen as trusted.</p>
<p>This setting can be changed by the application.</p>
<p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; trust [dev]</dd> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; untrust [dev]</dd>
</dl><h3>boolean Blocked [readwrite]</h3>
<p>If set to true any incoming connections from the device will be immediately rejected.</p>
<p>Any device drivers will also be removed and no new ones will be probed as long as the device is blocked.</p>
<p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; block [dev]</dd> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; unblock [dev]</dd>
</dl><h3>boolean WakeAllowed [readwrite]</h3>
<p>If set to true this device will be allowed to wake the host from system suspend.</p>
<p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; wake [dev] [on/off]</dd>
</dl><h3>string Alias [readwrite]</h3>
<p>The name alias for the remote device. The alias can be used to have a different friendly name for the remote device.</p>
<p>In case no alias is set, it will return the remote device name. Setting an empty string as alias will convert it back to the remote device name.</p>
<p>When resetting the alias with an empty string, the property will default back to the remote name.</p>
<p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; set-alias &lt;alias&gt;</dd>
</dl><h3>object Adapter [readonly]</h3>
<p>The object path of the adapter the device belongs to.</p> <h3>boolean LegacyPairing [readonly]</h3>
<p>Set to true if the device only supports the pre-2.1 pairing mechanism.</p>
<p>This property is useful during device discovery to anticipate whether legacy or simple pairing will occur if pairing is initiated.</p>
<p>Note that this property can exhibit false-positives in the case of Bluetooth 2.1 (or newer) devices that have disabled Extended Inquiry Response support.</p> <h3>boolean CablePairing [readonly]</h3>
<p>Set to true if the device was cable paired and it doesn't support the canonical bonding with encryption, e.g. the Sixaxis gamepad.</p>
<p>If true, BlueZ will establish a connection without enforcing encryption.</p> <h3>string Modalias [readonly, optional]</h3>
<p>Remote Device ID information in modalias format used by the kernel and udev.</p> <h3>int16 RSSI [readonly, optional]</h3>
<p>Received Signal Strength Indicator of the remote device (inquiry or advertising).</p> <h3>int16 TxPower [readonly, optional]</h3>
<p>Advertised transmitted power level (inquiry or advertising).</p> <h3>dict ManufacturerData [readonly, optional]</h3>
<p>Manufacturer specific advertisement data. Keys are 16 bits Manufacturer ID followed by its byte array value.</p> <h3>dict ServiceData [readonly, optional]</h3>
<p>Service advertisement data. Keys are the UUIDs in string format followed by its byte array value.</p> <h3>bool ServicesResolved [readonly]</h3>
<p>Indicate whether or not service discovery has been resolved.</p> <h3>array{byte} AdvertisingFlags [readonly]</h3>
<p>The Advertising Data Flags of the remote device.</p> <h3>dict AdvertisingData [readonly]</h3>
<p>The Advertising Data of the remote device. Keys are 1 byte AD Type followed by data as byte array.</p>
<p>Note: Only types considered safe to be handled by application are exposed.</p>
<p>Possible values:</p> <dl> 
<dt><b>&lt;type&gt;</b></dt> 
<dd>&lt;byte array&gt;</dd>
</dl><p>Example:</p> <p>&lt;Transport Discovery&gt; &lt;Organization Flags...&gt; 0x26 0x01 0x01...</p><h3>array{object, dict} Sets [readonly, experimental]</h3>
<p>The object paths of the sets the device belongs to followed by a dictionary which can contain the following:</p> <dl> 
<dt><b>byte Rank</b></dt> 
<dd>Rank of the device in the Set.</dd>
</dl><h3>string PreferredBearer [readwrite, optional, experimental]</h3>
<p>Indicate the preferred bearer when initiating a connection, only available for dual-mode devices.</p>
<p>When changing from &quot;bredr&quot; to &quot;le&quot; the device will be removed from the 'auto-connect' list so it won't automatically be connected when advertising.</p>
<p>Note: Changes only take effect when the device is disconnected.</p>
<p>Possible values:</p> <dl> 
<dt><b>&quot;last-used&quot;</b></dt> 
<dd>Connect to last used bearer first. Default.</dd> 
<dt><b>&quot;bredr&quot;</b></dt> 
<dd>Connect to BR/EDR first.</dd> 
<dt><b>&quot;le&quot;</b></dt> 
<dd>Connect to LE first.</dd> 
<dt><b>&quot;last-seen&quot;</b></dt> 
<dd>Connect to last seen bearer first.</dd>
</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; bearer &lt;dev&gt; [last-seen/bredr/le]</dd>
</dl>
