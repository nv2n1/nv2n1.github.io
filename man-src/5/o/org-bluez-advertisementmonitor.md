---
title: "org.bluez.AdvertisementMonitor(5)"
name: "org-bluez-advertisementmonitor"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-advertisementmonitor/"
description: "org.bluez.AdvertisementMonitor – BlueZ D-Bus AdvertisementMonitor API documentation"
---

<p>org.bluez.AdvertisementMonitor - BlueZ D-Bus AdvertisementMonitor API documentation</p> <h2>Description</h2>
<p>This API allows an client to specify a job of monitoring advertisements by registering the root of hierarchy and then exposing advertisement monitors under the root with filtering conditions, thresholds of RSSI and timers of RSSI thresholds.</p>
<p>Once a monitoring job is activated by <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b>, the client can expect to get notified on the targeted advertisements no matter if there is an ongoing discovery session (see <b>StartDiscovery()</b> in <b>org.bluez.Adapter(5)</b>).</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.AdvertisementMonitor1 [experimental]</dd> 
<dt><b>Object path</b></dt> 
<dd>freely definable</dd> 
<dt><b>Used by</b></dt> 
<dd><b>bluetoothctl-monitor(1)</b></dd>
</dl><h3>Methods</h3> <h3>void Release() [noreply]</h3>
<p>This gets called as a signal for a client to perform clean-up when:</p> <ul> <li>Monitor cannot be activated after it was exposed</li> <li>Monitor has been deactivated.</li>
</ul><h3>void Activate() [noreply]</h3>
<p>After a monitor was exposed, this gets called as a signal for client to get acknowledged when a monitor has been activated, so the client can expect to receive calls on <b>DeviceFound()</b> or <b>DeviceLost()</b>.</p> <h3>void DeviceFound(object device) [noreply]</h3>
<p>This gets called to notify the client of finding the targeted device.</p>
<p>Once receiving the call, the client should start to monitor the corresponding device to retrieve the changes on RSSI and advertisement content.</p> <h3>void DeviceLost(object device) [noreply]</h3>
<p>This gets called to notify the client of losing the targeted device.</p>
<p>Once receiving this call, the client should stop monitoring the corresponding device.</p> <h3>Properties</h3> <h3>string Type [read-only]</h3>
<p>The type of the monitor. See <b>SupportedMonitorTypes</b> in <b>org.bluez.AdvertisementMonitorManager(5)</b> for the available options.</p> <h3>int16 RSSILowThreshold [read-only, optional]</h3>
<p>Used in conjunction with <b>RSSILowTimeout</b> to determine whether a device becomes out-of-range.</p>
<p>Valid range is -127 to 20 (dBm), while 127 indicates unset.</p> <h3>int16 RSSIHighThreshold [read-only, optional]</h3>
<p>Used in conjunction with RSSIHighTimeout to determine whether a device becomes in-range.</p>
<p>Valid range is -127 to 20 (dBm), while 127 indicates unset.</p> <h3>uint16 RSSILowTimeout [read-only, optional]</h3>
<p>The time it takes to consider a device as out-of-range. If this many seconds elapses without receiving any signal at least as strong as <b>RSSILowThreshold</b>, a currently in-range device will be considered as out-of-range (lost). Valid range is 1 to 300 (seconds), while 0 indicates unset.</p> <h3>uint16 RSSIHighTimeout [read-only, optional]</h3>
<p>The time it takes to consider a device as in-range. If this many seconds elapses while we continuously receive signals at least as strong as <b>RSSIHighThreshold</b>, a currently out-of-range device will be considered as in-range (found).</p>
<p>Valid range is 1 to 300 (seconds), while 0 indicates unset.</p> <h3>uint16 RSSISamplingPeriod [read-only, optional]</h3>
<p>Grouping rules on how to propagate the received advertisement packets to the client.</p>
<p>Possible values:</p> <dl> 
<dt><b>0</b></dt> 
<dd>All advertisement packets from in-range devices would be propagated.</dd> 
<dt><b>255</b></dt> 
<dd>Only the first advertisement packet of in-range devices would be propagated. If the device becomes lost, then the first packet when it is found again will also be propagated.</dd> 
<dt><b>1 to 254</b></dt> 
<dd>Advertisement packets would be grouped into 100ms * N time period. Packets in the same group will only be reported once, with the RSSI value being averaged out. <p>Currently this is unimplemented in user space, so the value is only used to be forwarded to the kernel.</p> </dd>
</dl><h3>array{(uint8, uint8, array{byte})} Patterns [read-only, optional]</h3>
<p>If the <b>Type</b> property is set to <b>&quot;or_patterns&quot;</b>, then this property must exist and have at least one entry in the array.</p>
<p>The structure of a pattern contains the following:</p> <dl> 
<dt><b>uint8 start_position</b></dt> 
<dd>The index in an AD data field where the search should start. The beginning of an AD data field is index 0.</dd> 
<dt><b>uint8 AD_data_type</b></dt> 
<dd>See &lt;https://www.bluetooth.com/specifications/assigned-numbers/&gt; generic-access-profile/ for the possible allowed value.</dd> 
<dt><b>array{byte} content_of_pattern</b></dt> 
<dd>This is the value of the pattern. The maximum length of the bytes is 31.</dd>
</dl>
