---
title: "org.bluez.MediaTransport(5)"
name: "org-bluez-mediatransport"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-mediatransport/"
description: "org.bluez.MediaTransport – BlueZ D-Bus MediaTransport API documentation"
---

<p>org.bluez.MediaTransport - BlueZ D-Bus MediaTransport API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.MediaTransport1</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,hci1,...}/dev_{BDADDR}/fd#</dd> 
<dt><b>Used by</b></dt> 
<dd><b><a href="/docs/linux/man/1-bluetoothctl-transport/">bluetoothctl-transport</a>(1)</b></dd>
</dl><h3>Methods</h3> <h3>fd, uint16, uint16 Acquire()</h3>
<p>Acquire transport file descriptor and the MTU for read and write respectively.</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.NotAuthorized</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; transport.acquire &lt;transport&gt; [transport1...]</dd>
</dl><h3>fd, uint16, uint16 TryAcquire()</h3>
<p>Acquire transport file descriptor only if the transport is in &quot;pending&quot; state at the time the message is received by BlueZ. Otherwise no request will be sent to the remote device and the function will just fail with <b>org.bluez.Error.NotAvailable</b>.</p>
<p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.NotAuthorized</b></dt> 
 
<dt><b>org.bluez.Error.Failed</b></dt> 
 
<dt><b>org.bluez.Error.NotAvailable</b></dt> 

</dl><h3>void Release()</h3>
<p>Releases file descriptor.</p>
<p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; transport.release &lt;transport&gt; [transport1...]</dd>
</dl><h3>void Select()</h3>
<p>Applicable only for transports created by a broadcast sink. This moves the transport from &quot;idle&quot; to &quot;broadcasting&quot;.</p>
<p>This allows callers to select which BISes he wishes to sync to via a 2 step process:</p> <dl> 
<dt>1.</dt> 
<dd>the user calls the method, changing the transport's state to broadcasting</dd> 
<dt>2.</dt> 
<dd>the audio server detects that the transport is in the 'broadcasting' state and automatically acquires it</dd>
</dl><p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.NotAuthorized</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; transport.select &lt;transport&gt; [transport1...]</dd>
</dl><h3>void Unselect()</h3>
<p>Applicable only for transports created by a broadcast sink. This moves the transport from &quot;broadcasting&quot; or &quot;active&quot; to &quot;idle&quot;.</p>
<p>This allows callers to terminate the sync to a BIS to via a 2 step process:</p> <dl> 
<dt>1.</dt> 
<dd>the user calls this method, changing the transport's state to idle</dd> 
<dt>2.</dt> 
<dd>the audio server detects this event and releases the transport</dd>
</dl><p>Possible Errors:</p> <dl> 
<dt><b>org.bluez.Error.NotAuthorized</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; transport.unselect &lt;transport&gt; [transport1...]</dd>
</dl><h3>Properties</h3> <h3>object Device [readonly]</h3>
<p>Device object which the transport is connected to.</p> <h3>string UUID [readonly]</h3>
<p>UUID of the profile which the transport is for.</p> <h3>byte Codec [readonly]</h3>
<p>Assigned number of codec that the transport support.</p>
<p>The values should match the profile specification which is indicated by the UUID.</p> <h3>array{byte} Configuration [readonly]</h3>
<p>Configuration blob, it is used as it is so the size and byte order must match.</p> <h3>string State [readonly]</h3>
<p>Indicates the state of the transport. Possible values are:</p> <dl> 
<dt><b>&quot;idle&quot;</b></dt> 
<dd>not streaming</dd> 
<dt><b>&quot;pending&quot;</b></dt> 
<dd>streaming but not acquired</dd> 
<dt><b>&quot;broadcasting&quot;</b></dt> 
<dd>streaming but not acquired, applicable only for transports created by a broadcast sink</dd> 
<dt><b>&quot;active&quot;</b></dt> 
<dd>streaming and acquired</dd>
</dl><h3>uint16 Delay [readwrite, optional]</h3>
<p>Transport delay in 1/10 of millisecond, this property is only writeable when the transport corresponds to a sink endpoint and it was acquired by the sender.</p> <h3>uint16 Volume [readwrite, optional]</h3>
<p>Indicates volume level of the transport, this property is only writeable when the transport was acquired by the sender.</p>
<p>Possible Values:</p> <dl> 
<dt><b>0-127 (A2DP)</b></dt> 
 
<dt><b>0-255 (BAP)</b></dt> 

</dl><p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; transport.volume &lt;transport&gt; [value]</dd>
</dl><h3>object Endpoint [readonly, optional, experimental]</h3>
<p>Endpoint object which the transport is associated with.</p> <h3>uint32 Location [readonly, ISO only, experimental]</h3>
<p>Indicates transport Audio Location.</p> <h3>array{byte} Metadata [readwrite, ISO Only, experimental]</h3>
<p>Indicates transport Metadata.</p> <h3>array{object} Links [readonly, optional, CIS only, experimental]</h3>
<p>Linked transport objects which the transport is associated with.</p> <h3>array{object} Links [readwrite, BIS only, experimental]</h3>
<p>For a Broadcast Sink, the BIG sync procedure requires all desired streams to be enumerated from the start and it cannot be later reconfigured by adding or removing BISes.</p>
<p>To avoid terminating and recreating the BIG sync every time a new transport is selected for acquire, all transports selected via <b>Select</b> need to be linked together.</p>
<p>When the first transport is acquired via Transport.Acquire, all links are included in the BIG sync command.</p>
<p>An acquired transport will create and set fds for all its links. Then, each link needs to be acquired separately, to get the fd and start receiving audio.</p> <h3>dict QoS [readwrite, optional, ISO only, experimental]</h3>
<p>Only present when QoS is configured.</p>
<p>Possible values for Unicast:</p> <dl> 
<dt><b>byte CIG</b></dt> 
<dd>Indicates configured CIG. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>0x00 - 0xef</b></dt> 
<dd>Valid ID range.</dd> 
<dt><b>0xff</b></dt> 
<dd>Auto allocate.</dd>
</dl>
<dl> 
<dt><b>byte CIS</b></dt> 
<dd>Indicates configured CIS. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>0x00 - 0xef</b></dt> 

</dl>
<p>Valid ID range.</p> <dl> 
<dt><b>0xff</b></dt> 
<dd>Auto allocate.</dd>
</dl>
<dl> 
<dt><b>byte Framing</b></dt> 
<dd>Indicates configured framing. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>0x00</b></dt> 
<dd>Unframed.</dd> 
<dt><b>0x01</b></dt> 
<dd>Framed.</dd>
</dl>
<dl> 
<dt><b>uint32 PresentationDelay</b></dt> 
<dd>Indicates configured transport presentation delay (us).</dd> 
<dt><b>byte TargetLatency</b></dt> 
<dd>Indicates the requested target latency. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>0x01</b></dt> 
<dd>Low Latency.</dd> 
<dt><b>0x02</b></dt> 
<dd>Balanced Latency/Reliability.</dd> 
<dt><b>0x03</b></dt> 
<dd>High Reliability.</dd>
</dl>
<p>Possible values for Broadcast:</p> <dl> 
<dt><b>byte BIG</b></dt> 
<dd>Indicates configured QoS BIG.</dd> 
<dt><b>byte BIS</b></dt> 
<dd>Indicates configured BIS.</dd> 
<dt><b>byte SyncFactor</b></dt> 
<dd>Indicates configured broadcast sync factor.</dd> 
<dt><b>byte Packing</b></dt> 
<dd>Indicates configured packing.</dd> 
<dt><b>byte Framing</b></dt> 
<dd>Indicates configured framing.</dd> 
<dt><b>array{byte} BCode</b></dt> 
<dd>Indicates the string used for encryption/decryption.</dd> 
<dt><b>byte encryption</b></dt> 
<dd>Indicates if the stream is encrypted.</dd> 
<dt><b>byte Options</b></dt> 
<dd>Indicates configured broadcast options.</dd> 
<dt><b>uint16 Skip</b></dt> 
<dd>Indicates configured broadcast skip.</dd> 
<dt><b>byte SyncTimeout</b></dt> 
<dd>Indicates configured broadcast sync timeout.</dd> 
<dt><b>byte SyncType</b></dt> 
<dd>Indicates configured broadcast sync CTE type.</dd> 
<dt><b>byte MSE</b></dt> 
<dd>Indicates configured broadcast MSE.</dd> 
<dt><b>uint16 Timeout</b></dt> 
<dd>Indicates configured broadcast timeout.</dd>
</dl><p>Possible values for both Unicast and Broadcast:</p> <dl> 
<dt><b>uint32 Interval</b></dt> 
<dd>Indicates configured ISO interval (us).</dd> 
<dt><b>uint16 Latency</b></dt> 
<dd>Indicates configured transport latency (ms).</dd> 
<dt><b>uint16 SDU</b></dt> 
<dd>Indicates configured maximum SDU.</dd> 
<dt><b>byte PHY</b></dt> 
<dd>Indicates configured PHY. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>bit 0</b></dt> 
<dd>LE 1M</dd> 
<dt><b>bit 1</b></dt> 
<dd>LE 2M</dd> 
<dt><b>bit 2</b></dt> 
<dd>LE Coded</dd>
</dl>
<dl> 
<dt><b>byte Retransmissions</b></dt> 
<dd>Indicates configured retransmissions.</dd>
</dl><h3>boolean Desynchronized [readwrite, optional, CIS only, testing, experimental]</h3>
<p>Available only when D-Bus testing interfaces are enabled and the transport has the <b>Links</b> property.</p>
<p>Controls whether linked transports are acquired together.</p>
<p>When set to False (default), acquiring one linked transport automatically acquires all links.</p>
<p>When set to True, links are not acquired automatically and each link must be acquired separately.</p>
