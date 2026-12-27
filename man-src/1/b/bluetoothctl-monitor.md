---
title: "bluetoothctl-monitor(1)"
name: "bluetoothctl-monitor"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bluetoothctl-monitor/"
description: "bluetoothctl-monitor – Monitor Submenu"
---

<p>bluetoothctl-monitor - Monitor Submenu</p> <h2>SYNOPSIS</h2>
<p>bluetoothctl [--options] [monitor.commands]</p><p>This submenu configures advertisement monitors using the org.bluez.AdvertisementMonitor(5) and org.bluez.AdvertisementMonitorManager(5) interfaces.</p><h2>Monitor Commands</h2> <h3>set-rssi-threshold</h3>
<p>Set RSSI threshold parameter</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; set-rssi-threshold &lt;low_threshold&gt; &lt;high_threshold&gt;</b></dd> 
<dt><b>&lt;low_threshold&gt;</b></dt> 
<dd>Lower RSSI threshold value in dBm for monitoring</dd> 
<dt><b>&lt;high_threshold&gt;</b></dt> 
<dd>Higher RSSI threshold value in dBm for monitoring</dd> 
<dt><b>Example Set low threshold to -80 dBm and high threshold to -40 dBm</b></dt> 
<dd> <pre><b>&gt; set-rssi-threshold -80 -40</b></pre>  </dd> 
<dt><b>Example Set low threshold to -70 dBm and high threshold to -30 dBm</b></dt> 
<dd> <pre><b>&gt; set-rssi-threshold -70 -30</b></pre>  </dd> 
<dt><b>Example Set very sensitive low threshold and moderate high threshold</b></dt> 
<dd> <pre><b>&gt; set-rssi-threshold -90 -50</b></pre>  </dd> 
<dt><b>Example Set less sensitive thresholds for close range monitoring</b></dt> 
<dd> <pre><b>&gt; set-rssi-threshold -60 -20</b></pre>  </dd>
</dl><h3>set-rssi-timeout</h3>
<p>Set RSSI timeout parameter</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; set-rssi-timeout &lt;low_timeout&gt; &lt;high_timeout&gt;</b></dd> 
<dt><b>&lt;low_timeout&gt;</b></dt> 
<dd>Timeout value in seconds for low RSSI threshold</dd> 
<dt><b>&lt;high_timeout&gt;</b></dt> 
<dd>Timeout value in seconds for high RSSI threshold</dd> 
<dt><b>Example Set low timeout to 5 seconds, high timeout to 10 seconds</b></dt> 
<dd> <pre><b>&gt; set-rssi-timeout 5 10</b></pre>  </dd> 
<dt><b>Example Set quick timeout response for both thresholds</b></dt> 
<dd> <pre><b>&gt; set-rssi-timeout 1 5</b></pre>  </dd> 
<dt><b>Example Set longer timeout periods for stable monitoring</b></dt> 
<dd> <pre><b>&gt; set-rssi-timeout 10 30</b></pre>  </dd> 
<dt><b>Example Set asymmetric timeout values</b></dt> 
<dd> <pre><b>&gt; set-rssi-timeout 3 15</b></pre>  </dd>
</dl><h3>set-rssi-sampling-period</h3>
<p>Set RSSI sampling period parameter</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; set-rssi-sampling-period &lt;sampling_period&gt;</b></dd> 
<dt><b>&lt;sampling_period&gt;</b></dt> 
<dd>Sampling period in 100ms units (0-255, where 0 means report all, 255 means report only first)</dd> 
<dt><b>Example Set sampling period to 100ms (1 unit)</b></dt> 
<dd> <pre><b>&gt; set-rssi-sampling-period 1</b></pre>  </dd> 
<dt><b>Example Set sampling period to 500ms (5 units)</b></dt> 
<dd> <pre><b>&gt; set-rssi-sampling-period 5</b></pre>  </dd> 
<dt><b>Example Set sampling period to 1 second (10 units)</b></dt> 
<dd> <pre><b>&gt; set-rssi-sampling-period 10</b></pre>  </dd> 
<dt><b>Example Report all advertisements (no sampling)</b></dt> 
<dd> <pre><b>&gt; set-rssi-sampling-period 0</b></pre>  </dd> 
<dt><b>Example Report only first advertisement</b></dt> 
<dd> <pre><b>&gt; set-rssi-sampling-period 255</b></pre>  </dd>
</dl><h3>add-or-pattern</h3>
<p>Register 'or pattern' type monitor with the specified RSSI parameters</p>
<p>Each pattern requires 3 arguments: &lt;start_position&gt; &lt;ad_data_type&gt; &lt;content_of_pattern&gt; Multiple patterns can be specified to create an OR condition.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; add-or-pattern &lt;start_pos&gt; &lt;ad_type&gt; &lt;content&gt; [start_pos ad_type content ...]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.AdvertisementMonitorManager(5)</b> method <b>RegisterMonitor</b></dd> 
<dt><b>&lt;start_pos&gt;</b></dt> 
<dd>Byte position in advertisement data where pattern matching starts (0-based)</dd> 
<dt><b>&lt;ad_type&gt;</b></dt> 
<dd>Advertisement data type (e.g., 9 for Complete Local Name, 1 for Flags)</dd> 
<dt><b>&lt;content&gt;</b></dt> 
<dd>Hexadecimal pattern content to match</dd> 
<dt><b>Example Monitor for &quot;Samsung&quot; in Complete Local Name (type 9)</b></dt> 
<dd> <pre><b>&gt; add-or-pattern 0 9 53616d73756e67</b></pre>  </dd> 
<dt><b>Example Monitor for devices with Flags type (type 1) containing 0x06</b></dt> 
<dd> <pre><b>&gt; add-or-pattern 0 1 06</b></pre>  </dd> 
<dt><b>Example Monitor for two different patterns (OR condition)</b></dt> 
<dd> <pre><b>&gt; add-or-pattern 0 9 53616d73756e67 0 9 4170706c65</b></pre>  </dd> 
<dt><b>Example Monitor for specific manufacturer data (type 255)</b></dt> 
<dd> <pre><b>&gt; add-or-pattern 0 255 4c000215</b></pre>  </dd>
</dl><h3>get-pattern</h3>
<p>Get advertisement monitor</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; get-pattern &lt;monitor-id/all&gt;</b></dd> 
<dt><b>&lt;monitor-id/all&gt;</b></dt> 
<dd>Monitor ID number to retrieve details for, or &quot;all&quot; for all active monitors</dd> 
<dt><b>Example Get details of monitor ID 0</b></dt> 
<dd> <pre><b>&gt; get-pattern 0</b></pre>  </dd> 
<dt><b>Example Get details of monitor ID 1</b></dt> 
<dd> <pre><b>&gt; get-pattern 1</b></pre>  </dd> 
<dt><b>Example Get details of monitor ID 5</b></dt> 
<dd> <pre><b>&gt; get-pattern 5</b></pre>  </dd> 
<dt><b>Example Get details of all active monitors</b></dt> 
<dd> <pre><b>&gt; get-pattern all</b></pre>  </dd>
</dl><h3>remove-pattern</h3>
<p>Remove advertisement monitor</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; remove-pattern &lt;monitor-id/all&gt;</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.AdvertisementMonitorManager(5)</b> method <b>UnregisterMonitor</b></dd> 
<dt><b>&lt;monitor-id/all&gt;</b></dt> 
<dd>Monitor ID number to remove, or &quot;all&quot; to remove all active monitors</dd> 
<dt><b>Example Remove monitor with ID 0</b></dt> 
<dd> <pre><b>&gt; remove-pattern 0</b></pre>  </dd> 
<dt><b>Example Remove monitor with ID 1</b></dt> 
<dd> <pre><b>&gt; remove-pattern 1</b></pre>  </dd> 
<dt><b>Example Remove monitor with ID 3</b></dt> 
<dd> <pre><b>&gt; remove-pattern 3</b></pre>  </dd> 
<dt><b>Example Remove all active advertisement monitors</b></dt> 
<dd> <pre><b>&gt; remove-pattern all</b></pre>  </dd>
</dl><h3>get-supported-info</h3>
<p>Get advertisement manager supported features and supported monitor types</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; get-supported-info</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.AdvertisementMonitorManager(5)</b> properties</dd> 
<dt><b>Example Display supported monitor features and types</b></dt> 
<dd> <pre><b>&gt; get-supported-info</b></pre>  </dd>
</dl><h3>print-usage</h3>
<p>Print the command usage</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; print-usage &lt;add-or-pattern&gt;</b></dd> 
<dt><b>&lt;add-or-pattern&gt;</b></dt> 
<dd>Command name to display detailed usage information for</dd> 
<dt><b>Example Show detailed usage for add-or-pattern command</b></dt> 
<dd> <pre><b>&gt; print-usage add-or-pattern</b></pre>  </dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
