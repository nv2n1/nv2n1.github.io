---
title: "org.bluez.MediaEndpoint(5)"
name: "org-bluez-mediaendpoint"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-mediaendpoint/"
description: "org.bluez.MediaEndpoint – BlueZ D-Bus MediaEndpoint API documentation"
---

<p>org.bluez.MediaEndpoint - BlueZ D-Bus MediaEndpoint API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>unique name (Server role) org.bluez (Client role)</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.MediaEndpoint1</dd> 
<dt><b>Object path</b></dt> 
<dd>freely definable (Server role) [variable prefix]/{hci0,hci1,...}/dev_{BDADDR}/sep# (Client role)</dd> 
<dt><b>Used by</b></dt> 
<dd><b>bluetoothctl-endpoint(1)</b></dd>
</dl><h3>Methods</h3> <h3>void SetConfiguration(object transport, dict properties)</h3>
<p>Set configuration for the transport.</p> <dl> 
<dt><b>object transport</b></dt> 
<dd>Configured transport object.</dd> 
<dt><b>dict properties</b></dt> 
<dd>Configured <b>org.bluez.MediaTransport(5)</b> properties.</dd>
</dl><p>For client role transport must be set with a server endpoint object which will be configured and the properties must contain the following properties:</p> <dl> 
<dt><b>array{byte} Capabilities [Mandatory]</b></dt> 
<dd>See Capabilities property.</dd> 
<dt><b>array{byte} Metadata [ISO only]</b></dt> 
<dd>See Metadata property.</dd> 
<dt><b>dict QoS [ISO only]</b></dt> 
<dd>See <b>org.bluez.MediaTransport(5)</b> QoS property.</dd>
</dl><dl> 
<dt><b>Possible errors for A2DP endpoints:</b></dt> 

</dl> <dl> 
<dt><b>org.bluez.Error.A2DP.InvalidCodecType</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.NotSupportedCodecType</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.InvalidSamplingFrequency</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.NotSupportedSamplingFrequency</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.InvalidChannelMode</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.NotSupportedChannelMode</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.InvalidSubbands</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.NotSupportedSubbands</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.InvalidAllocationMethod</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.NotSupportedAllocationMethod</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.InvalidMinimumBitpoolValue</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.NotSupportedMinimumBitpoolValue</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.InvalidMaximumBitpoolValue</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.NotSupportedMaximumBitpoolValue</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.InvalidLayer</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.NotSupportedLayer</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.NotSupportedCRC</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.NotSupportedMPF</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.NotSupportedVBR</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.InvalidBitRate</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.NotSupportedBitRate</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.InvalidObjectType</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.NotSupportedObjectType</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.InvalidChannels</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.NotSupportedChannels</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.InvalidVersion</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.NotSupportedVersion</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.NotSupportedMaximumSUL</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.InvalidBlockLength</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.InvalidCPType</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.InvalidCPFormat</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.InvalidCodecParameter</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.NotSupportedCodecParameter</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.InvalidDRC</b></dt> 
 
<dt><b>org.bluez.Error.A2DP.NotSupportedDRC</b></dt> 

</dl>
<p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; endpoint.config &lt;endpoint&gt; &lt;local endpoint&gt; [preset]</dd>
</dl><h3>array{byte} SelectConfiguration(array{byte} capabilities)</h3>
<p>Select preferable configuration from the supported capabilities.</p>
<p>Returns a configuration which can be used to setup a transport, see <b>org.bluez.MediaTransport(5)</b> for possible values.</p>
<p>Note: There is no need to cache the selected configuration since on success the configuration is send back as parameter of SetConfiguration.</p> <h3>dict SelectProperties(dict capabilities)</h3>
<p>Select BAP unicast configuration from the supported capabilities:</p> <dl> 
<dt><b>object Endpoint</b></dt> 
 
<dt><b>array{byte} Capabilities</b></dt> 
 
<dt><b>array{byte} Metadata</b></dt> 
 
<dt><b>uint32 Locations</b></dt> 
 
<dt><b>uint32_t ChannelAllocation</b></dt> 
 
<dt><b>dict QoS</b></dt> 

</dl> <dl> 
<dt><b>byte Framing</b></dt> 
 
<dt><b>byte PHY</b></dt> 
 
<dt><b>uint16 MaximumLatency</b></dt> 
 
<dt><b>uint32 MinimumDelay</b></dt> 
 
<dt><b>uint32 MaximumDelay</b></dt> 
 
<dt><b>uint32 PreferredMinimumDelay</b></dt> 
 
<dt><b>uint32 PreferredMaximumDelay</b></dt> 

</dl>
<p>See MediaEndpoint Properties for their possible values.</p>
<p>Returns a configuration which can be used to setup a transport:</p> <dl> 
<dt><b>array{byte} Capabilities</b></dt> 
 
<dt><b>array{byte} Metadata [optional]</b></dt> 
 
<dt><b>dict QoS</b></dt> 

</dl><p>See SetConfiguration for their possible values.</p>
<p>Note: There is no need to cache the selected properties since on success the configuration is send back as parameter of SetConfiguration.</p> <h3>void ClearConfiguration(object transport)</h3>
<p>Clear transport configuration.</p>
<p><b>Server role:</b> [ISO only]</p>
<p>Close the stream associated with the given transport. If the path given is the path of this endpoint, all its streams are closed.</p> <h3>void Reconfigure(dict properties)</h3>
<p>[ISO only]</p>
<p>Reconfigure a BAP unicast endpoint. This closes all existing streams of the endpoint, and restarts the configuration selection flow which e.g. triggers calls to <i>SelectProperties</i> allowing the sound server to modify the configuration.</p>
<p>The following arguments are taken in <i>properties</i>:</p> <dl> 
<dt><b>boolean Defer [optional]</b></dt> 
<dd>If True, mark endpoint for reconfiguration, but postpone it until a non-deferred <i>Reconfigure()</i> operation is made on an endpoint of the same device. <p>This is necessary to use when reconfiguring source and sink streams with the intention that they be combined into the same CIG, possibly forming bidirectional CIS.</p> </dd>
</dl><h3>void Release()</h3>
<p>This method gets called when <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b> unregisters the endpoint.</p>
<p>An endpoint can use it to do cleanup tasks. There is no need to unregister the endpoint, because when this method gets called it has already been unregistered.</p> <h3>MediaEndpoint Properties</h3> <h3>string UUID [readonly, optional]</h3>
<p>UUID of the profile which the endpoint is for.</p> <h3>byte Codec [readonly, optional]</h3>
<p>Assigned number of codec that the endpoint implements.</p>
<p>The values should match the profile specification which is indicated by the UUID.</p> <h3>uint32_t Vendor [readonly, Optional]</h3>
<p>Vendor-specific Company ID, Codec ID tuple that the endpoint implements.</p>
<p>It shall be set to appropriate value when Vendor Specific Codec (0xff) is used.</p> <h3>array{byte} Capabilities [readonly, optional]</h3>
<p>Capabilities blob, it is used as it is so the size and byte order must match.</p> <h3>array{byte} Metadata [readonly, Optional]</h3>
<p>Metadata blob, it is used as it is so the size and byte order must match.</p> <h3>object Device [readonly, optional]</h3>
<p>Device object which the endpoint is belongs to.</p> <h3>bool DelayReporting [readonly, optional]</h3>
<p>Indicates if endpoint supports Delay Reporting.</p> <h3>uint32 Locations [readonly, optional, ISO only, experimental]</h3>
<p>Indicates endpoint supported locations.</p> <h3>uint16 SupportedContext [readonly, optional, ISO only, experimental]</h3>
<p>Indicates endpoint supported audio context.</p> <h3>uint16 Context [readonly, optional, ISO only, experimental]</h3>
<p>Indicates endpoint available audio context.</p> <h3>dict QoS [readonly, optional, ISO only, experimental]</h3>
<p>Indicates QoS capabilities.</p> <dl> 
<dt><b>byte Framing</b></dt> 
<dd>Indicates endpoint support framing. <p>Possible Values:</p> </dd>
</dl> <dl> 
<dt><b>0x00</b></dt> 
<dd>Unframed PDUs supported.</dd> 
<dt><b>0x01</b></dt> 
<dd>Unframed PDUs not supported.</dd>
</dl>
<dl> 
<dt><b>byte PHY</b></dt> 
<dd>Indicates endpoint preferred PHY. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>bit 0</b></dt> 
<dd>LE 1M preferred.</dd> 
<dt><b>bit 1</b></dt> 
<dd>LE 2M preferred.</dd> 
<dt><b>bit 2</b></dt> 
<dd>LE Coded preferred.</dd>
</dl>
<dl> 
<dt><b>byte Retransmissions</b></dt> 
<dd>Indicates endpoint preferred number of retransmissions.</dd> 
<dt><b>uint16 MaximumLatency</b></dt> 
<dd>Indicates endpoint maximum latency.</dd> 
<dt><b>uint32 MinimumDelay</b></dt> 
<dd>Indicates endpoint minimum presentation delay.</dd> 
<dt><b>uint32 MaximumDelay</b></dt> 
<dd>Indicates endpoint maximum presentation delay.</dd> 
<dt><b>uint32 PreferredMinimumDelay</b></dt> 
<dd>Indicates endpoint preferred minimum presentation delay.</dd> 
<dt><b>uint32 PreferredMaximumDelay</b></dt> 
<dd>Indicates endpoint preferred maximum presentation delay.</dd>
</dl><h3>dict SupportedFeatures [readonly, ISO only, experimental]</h3>
<p>Dictionary representing supported features for different services. Keys are service UUIDs, values arrays of strings.</p>
<p>Services:</p> <dl> 
<dt><b>array{string} 00001855-0000-1000-8000-00805f9b34fb</b></dt> 
<dd>TMAP Features. Possible items:</dd>
</dl> <dl> 
<dt><b>&quot;cg&quot;</b></dt> 
<dd>Call Gateway</dd> 
<dt><b>&quot;ct&quot;</b></dt> 
<dd>Call Terminal</dd> 
<dt><b>&quot;ums&quot;</b></dt> 
<dd>Unicast Media Sender</dd> 
<dt><b>&quot;umr&quot;</b></dt> 
<dd>Unicast Media Receiver</dd> 
<dt><b>&quot;bms&quot;</b></dt> 
<dd>Broadcast Media Sender</dd> 
<dt><b>&quot;bmr&quot;</b></dt> 
<dd>Broadcast Media Receiver</dd>
</dl>
<dl> 
<dt><b>array{string} 00001858-0000-1000-8000-00805f9b34fb</b></dt> 
<dd>GMAP Features. Possible items:</dd>
</dl> <dl> 
<dt><b>&quot;ugg&quot;</b></dt> 
<dd>Unicast Game Gateway</dd> 
<dt><b>&quot;ugt&quot;</b></dt> 
<dd>Unicast Game Terminal</dd> 
<dt><b>&quot;bgs&quot;</b></dt> 
<dd>Broadcast Game Sender</dd> 
<dt><b>&quot;bgr&quot;</b></dt> 
<dd>Broadcast Game Receiver</dd> 
<dt><b>&quot;ugg-multiplex&quot;</b></dt> 
<dd>UGG Multiplex feature support</dd> 
<dt><b>&quot;ugg-96kbps-source&quot;</b></dt> 
<dd>UGG 96 kbps Source feature support</dd> 
<dt><b>&quot;ugg-multisink&quot;</b></dt> 
<dd>UGG Multisink feature support</dd> 
<dt><b>&quot;ugt-source&quot;</b></dt> 
<dd>UGT Source feature support</dd> 
<dt><b>&quot;ugt-80kbps-source&quot;</b></dt> 
<dd>UGT 80 kbps Source feature support</dd> 
<dt><b>&quot;ugt-sink&quot;</b></dt> 
<dd>UGT Sink feature support</dd> 
<dt><b>&quot;ugt-64kbps-sink&quot;</b></dt> 
<dd>UGT 64 kbps Sink feature support</dd> 
<dt><b>&quot;ugt-multiplex&quot;</b></dt> 
<dd>UGT Multiplex feature support</dd> 
<dt><b>&quot;ugt-multisink&quot;</b></dt> 
<dd>UGT Multisink feature support</dd> 
<dt><b>&quot;ugt-multisource&quot;</b></dt> 
<dd>UGT Multisource feature support</dd> 
<dt><b>&quot;bgs-96kbps&quot;</b></dt> 
<dd>BGS 96 kbps feature support</dd> 
<dt><b>&quot;bgr-multisink&quot;</b></dt> 
<dd>BGR Multisink feature support</dd> 
<dt><b>&quot;bgr-multiplex&quot;</b></dt> 
<dd>BGR Multiplex feature support</dd>
</dl>
