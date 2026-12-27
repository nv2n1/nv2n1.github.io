---
title: "bluetoothctl-scan(1)"
name: "bluetoothctl-scan"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bluetoothctl-scan/"
description: "bluetoothctl-scan – Scan Submenu"
---

<p>bluetoothctl-scan - Scan Submenu</p> <h2>SYNOPSIS</h2>
<p>bluetoothctl [--options] [scan.commands]</p><p>This submenu configures discovery filters using org.bluez.Adapter(5) method SetDiscoveryFilter.</p><h2>Scan Commands</h2> <h3>uuids</h3>
<p>Set/Get UUIDs filter.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; uuids [all/uuid1 uuid2 ...]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Adapter(5)</b> method <b>SetDiscoveryFilter</b> property <b>UUIDs</b></dd> 
<dt><b>[all/uuid1 uuid2 ...]</b></dt> 
<dd>List of UUIDs to filter for during scanning (default: none, use &quot;all&quot; to scan for any UUID)</dd> 
<dt><b>Example Show current UUID filter settings</b></dt> 
<dd> <pre><b>&gt; uuids</b></pre>  </dd> 
<dt><b>Example Filter for Generic Access service only</b></dt> 
<dd> <pre><b>&gt; uuids 0x1800</b></pre>  </dd> 
<dt><b>Example Filter for Battery service only</b></dt> 
<dd> <pre><b>&gt; uuids 0x180F</b></pre>  </dd> 
<dt><b>Example Filter for Generic Access and Battery services</b></dt> 
<dd> <pre><b>&gt; uuids 0x1800 0x180F</b></pre>  </dd> 
<dt><b>Example Filter for Device Info, Battery, and Environmental Sensing</b></dt> 
<dd> <pre><b>&gt; uuids 0x180A 0x180F 0x181A</b></pre>  </dd> 
<dt><b>Example Filter for Generic Access using full UUID</b></dt> 
<dd> <pre><b>&gt; uuids 00001800-0000-1000-8000-00805f9b34fb</b></pre>  </dd> 
<dt><b>Example Filter using mixed short and long forms</b></dt> 
<dd> <pre><b>&gt; uuids 00001800-0000-1000-8000-00805f9b34fb 0000180f-0000-1000-8000-00805f9b34fb</b></pre>  </dd> 
<dt><b>Example Remove UUID filtering (scan for all devices)</b></dt> 
<dd> <pre><b>&gt; uuids all</b></pre>  </dd>
</dl><h3>rssi</h3>
<p>Set/Get RSSI filter, and clears pathloss.</p>
<p>This sets the minimum rssi value for reporting device advertisements.</p>
<p>The value is in dBm.</p>
<p>If one or more discovery filters have been set, the RSSI delta-threshold imposed by starting discovery by default will not be applied.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; rssi [rssi]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Adapter(5)</b> method <b>SetDiscoveryFilter</b> property <b>RSSI</b></dd> 
<dt><b>[rssi]</b></dt> 
<dd>Minimum RSSI threshold value in dBm (optional, shows current if omitted)</dd> 
<dt><b>Example Show current RSSI filter setting</b></dt> 
<dd> <pre><b>&gt; rssi</b></pre>  </dd> 
<dt><b>Example Only report devices with RSSI ≥ -60 dBm (close range)</b></dt> 
<dd> <pre><b>&gt; rssi -60</b></pre>  </dd> 
<dt><b>Example Report devices with RSSI ≥ -80 dBm (medium range)</b></dt> 
<dd> <pre><b>&gt; rssi -80</b></pre>  </dd> 
<dt><b>Example Report devices with RSSI ≥ -90 dBm (extended range)</b></dt> 
<dd> <pre><b>&gt; rssi -90</b></pre>  </dd> 
<dt><b>Example Report only very close devices (RSSI ≥ -40 dBm)</b></dt> 
<dd> <pre><b>&gt; rssi -40</b></pre>  </dd> 
<dt><b>Example Report devices with very weak signals (maximum sensitivity)</b></dt> 
<dd> <pre><b>&gt; rssi -100</b></pre>  </dd>
</dl><h3>pathloss</h3>
<p>Set/Get Pathloss filter, and clears RSSI.</p>
<p>This sets the maximum pathloss value for reporting device advertisements.</p>
<p>The value is in dB.</p>
<p>If one or more discovery filters have been set, the RSSI delta-threshold imposed by starting discovery by default will not be applied.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; pathloss [pathloss]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Adapter(5)</b> method <b>SetDiscoveryFilter</b> property <b>Pathloss</b></dd> 
<dt><b>[pathloss]</b></dt> 
<dd>Maximum pathloss threshold value in dB (optional, shows current if omitted)</dd> 
<dt><b>Example Show current pathloss filter setting</b></dt> 
<dd> <pre><b>&gt; pathloss</b></pre>  </dd> 
<dt><b>Example Report devices with maximum 4 dB pathloss (very close)</b></dt> 
<dd> <pre><b>&gt; pathloss 4</b></pre>  </dd> 
<dt><b>Example Report devices with maximum 10 dB pathloss (close range)</b></dt> 
<dd> <pre><b>&gt; pathloss 10</b></pre>  </dd> 
<dt><b>Example Report devices with maximum 20 dB pathloss (medium range)</b></dt> 
<dd> <pre><b>&gt; pathloss 20</b></pre>  </dd> 
<dt><b>Example Report devices with maximum 30 dB pathloss (extended range)</b></dt> 
<dd> <pre><b>&gt; pathloss 30</b></pre>  </dd> 
<dt><b>Example Report devices with maximum 50 dB pathloss (maximum range)</b></dt> 
<dd> <pre><b>&gt; pathloss 50</b></pre>  </dd>
</dl><h3>transport</h3>
<p>Set/Get transport filter.</p>
<p>Transport parameter determines the type of scan.</p>
<p>The default is auto.</p>
<p>Possible values:</p> <ul> <li>&quot;auto&quot;: interleaved scan</li> <li>&quot;bredr&quot;: BR/EDR inquiry</li> <li>&quot;le&quot;: LE scan only</li>
</ul><p>If &quot;le&quot; or &quot;bredr&quot; Transport is requested and the controller doesn't support it, an org.bluez.Error.Failed error will be returned.</p>
<p>If &quot;auto&quot; transport is requested, the scan will use LE, BREDR, or both, depending on what's currently enabled on the controller.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; transport [auto/bredr/le]</b></dd> 
<dt><b>[auto/bredr/le]</b></dt> 
<dd>Transport type for scanning (optional, shows current if omitted)</dd> 
<dt><b>Example Show current transport filter setting</b></dt> 
<dd> <pre><b>&gt; transport</b></pre>  </dd> 
<dt><b>Example Use automatic transport selection (LE + BR/EDR)</b></dt> 
<dd> <pre><b>&gt; transport auto</b></pre>  </dd> 
<dt><b>Example Scan only Low Energy devices</b></dt> 
<dd> <pre><b>&gt; transport le</b></pre>  </dd> 
<dt><b>Example Scan only BR/EDR (Classic Bluetooth) devices</b></dt> 
<dd> <pre><b>&gt; transport bredr</b></pre>  </dd>
</dl><h3>duplicate-data</h3>
<p>Set/Get duplicate data filter.</p>
<p>Disables duplicate detection of advertisement data.</p>
<p>When enabled, PropertiesChanged signals will be generated for ManufacturerData and ServiceData every time they are discovered.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; duplicate-data [on/off]</b></dd> 
<dt><b>[on/off]</b></dt> 
<dd>Enable or disable duplicate advertisement data reporting (optional, shows current if omitted)</dd> 
<dt><b>Example Show current duplicate data filter setting</b></dt> 
<dd> <pre><b>&gt; duplicate-data</b></pre>  </dd> 
<dt><b>Example Enable reporting of duplicate advertisement data</b></dt> 
<dd> <pre><b>&gt; duplicate-data on</b></pre>  </dd> 
<dt><b>Example Disable duplicate data reporting (filter duplicates)</b></dt> 
<dd> <pre><b>&gt; duplicate-data off</b></pre>  </dd>
</dl><h3>discoverable</h3>
<p>Set/Get discoverable filter.</p>
<p>Makes the adapter discoverable while discovering.</p>
<p>If the adapter is already discoverable, setting this filter won't have any effect.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; discoverable [on/off]</b></dd> 
<dt><b>[on/off]</b></dt> 
<dd>Make adapter discoverable during scanning (optional, shows current if omitted)</dd> 
<dt><b>Example Show current discoverable filter setting</b></dt> 
<dd> <pre><b>&gt; discoverable</b></pre>  </dd> 
<dt><b>Example Make adapter discoverable during scanning</b></dt> 
<dd> <pre><b>&gt; discoverable on</b></pre>  </dd> 
<dt><b>Example Keep adapter non-discoverable during scanning</b></dt> 
<dd> <pre><b>&gt; discoverable off</b></pre>  </dd>
</dl><h3>pattern</h3>
<p>Set/Get pattern filter.</p>
<p>Discover devices where the pattern matches either the prefix of the address or the device name, which is a convenient way to limit the number of device objects created during a discovery.</p>
<p>When set, it disregards device discoverable flags.</p> <dl> 
<dt><b>Note</b></dt> 
<dd>The pattern matching is ignored if there are other clients that don't set any pattern, as it works as a logical OR. Also, setting an empty string &quot;&quot; pattern will match any device found.</dd> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; pattern [value]</b></dd> 
<dt><b>[value]</b></dt> 
<dd>Pattern to match device address prefix or name (optional, shows current if omitted)</dd> 
<dt><b>Example Show current pattern filter setting</b></dt> 
<dd> <pre><b>&gt; pattern</b></pre>  </dd> 
<dt><b>Example Discover devices with &quot;Samsung&quot; in the name</b></dt> 
<dd> <pre><b>&gt; pattern Samsung</b></pre>  </dd> 
<dt><b>Example Discover devices with &quot;iPhone&quot; in the name</b></dt> 
<dd> <pre><b>&gt; pattern iPhone</b></pre>  </dd> 
<dt><b>Example Discover devices with &quot;Headphones&quot; in the name</b></dt> 
<dd> <pre><b>&gt; pattern Headphones</b></pre>  </dd> 
<dt><b>Example Discover devices with addresses starting with 00:11:22</b></dt> 
<dd> <pre><b>&gt; pattern 00:11:22</b></pre>  </dd> 
<dt><b>Example Discover devices with addresses starting with AA:BB:CC</b></dt> 
<dd> <pre><b>&gt; pattern AA:BB:CC</b></pre>  </dd> 
<dt><b>Example Clear pattern filter (match any device)</b></dt> 
<dd> <pre><b>&gt; pattern &quot;&quot;</b></pre>  </dd>
</dl><h3>auto-connect</h3>
<p>Set/Get auto-connect filter.</p>
<p>Connect to discovered devices automatically if pattern filter has been set and it matches the device address or name and the device is connectable.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; auto-connect [on/off]</b></dd> 
<dt><b>[on/off]</b></dt> 
<dd>Automatically connect to discovered devices matching pattern filter (optional, shows current if omitted)</dd> 
<dt><b>Example Show current auto-connect filter setting</b></dt> 
<dd> <pre><b>&gt; auto-connect</b></pre>  </dd> 
<dt><b>Example Enable automatic connection to matching devices</b></dt> 
<dd> <pre><b>&gt; auto-connect on</b></pre>  </dd> 
<dt><b>Example Disable automatic connection (manual connection required)</b></dt> 
<dd> <pre><b>&gt; auto-connect off</b></pre>  </dd>
</dl><h3>clear</h3>
<p>Clears discovery filter.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; clear [uuids/rssi/pathloss/transport/duplicate-data/discoverable/pattern/auto-connect]</b></dd> 
<dt><b>[uuids/rssi/pathloss/transport/duplicate-data/discoverable/pattern/auto-connect]</b></dt> 
<dd>Specific filter(s) to clear (optional, clears all if omitted)</dd> 
<dt><b>Example Clear all discovery filters</b></dt> 
<dd> <pre><b>&gt; clear</b></pre>  </dd> 
<dt><b>Example Clear only UUID filter</b></dt> 
<dd> <pre><b>&gt; clear uuids</b></pre>  </dd> 
<dt><b>Example Clear only RSSI filter</b></dt> 
<dd> <pre><b>&gt; clear rssi</b></pre>  </dd> 
<dt><b>Example Clear only pathloss filter</b></dt> 
<dd> <pre><b>&gt; clear pathloss</b></pre>  </dd> 
<dt><b>Example Clear only transport filter</b></dt> 
<dd> <pre><b>&gt; clear transport</b></pre>  </dd> 
<dt><b>Example Clear only duplicate data filter</b></dt> 
<dd> <pre><b>&gt; clear duplicate-data</b></pre>  </dd> 
<dt><b>Example Clear only discoverable filter</b></dt> 
<dd> <pre><b>&gt; clear discoverable</b></pre>  </dd> 
<dt><b>Example Clear only pattern filter</b></dt> 
<dd> <pre><b>&gt; clear pattern</b></pre>  </dd> 
<dt><b>Example Clear only auto-connect filter</b></dt> 
<dd> <pre><b>&gt; clear auto-connect</b></pre>  </dd> 
<dt><b>Example Clear UUID and RSSI filters</b></dt> 
<dd> <pre><b>&gt; clear uuids rssi</b></pre>  </dd> 
<dt><b>Example Clear transport and pattern filters</b></dt> 
<dd> <pre><b>&gt; clear transport pattern</b></pre>  </dd> 
<dt><b>Example Clear pattern and auto-connect filters</b></dt> 
<dd> <pre><b>&gt; clear pattern auto-connect</b></pre>  </dd> 
<dt><b>Example Clear RSSI, pathloss, and discoverable filters</b></dt> 
<dd> <pre><b>&gt; clear rssi pathloss discoverable</b></pre>  </dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
