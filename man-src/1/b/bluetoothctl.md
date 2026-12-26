---

title: "bluetoothctl(1)"
name: "bluetoothctl"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bluetoothctl/"
description: "bluetoothctl – Bluetooth Control Command Line Tool"
---

<p>bluetoothctl - Bluetooth Control Command Line Tool</p> <h2>SYNOPSIS</h2>
<pre><code>bluetoothctl [-a capability] [-e]
    [-m] [-t seconds] [-v] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-bluetoothctl/">bluetoothctl</a>(1)</b> interactive bluetooth control tool. The tool works with Bluetooth Classic (BR/EDR) and Bluetooth Low Energy (LE) controllers.</p>
<p>The tool is menu driven but can be automated from the command line. Examples are given in the automation section.</p>
<p>This tool communicates with the BlueZ daemon via D-Bus, primarily using the <b>org.bluez.Adapter(5)</b> and <b>org.bluez.Device(5)</b> interfaces. Each command documents which D-Bus interface and method/property it uses.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-a</b><i> capability,<b></b></i><b><b> --agent</b></b><i><b> capability</b></i></dt> 
<dd>Register agent handler: &lt;capability&gt;</dd> 
<dt><b>-e<b>,</b><b> --endpoints</b></b></dt> 
<dd>Register Media endpoints</dd> 
<dt><b>-m<b>,</b><b> --monitor</b></b></dt> 
<dd>Enable monitor output</dd> 
<dt><b>-t</b><i> seconds,<b></b></i><b><b> --timeout</b></b><i><b> seconds</b></i></dt> 
<dd>Timeout in seconds for non-interactive mode</dd> 
<dt><b>-v<b>,</b><b> --version</b></b></dt> 
<dd>Display version</dd> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Display help</dd>
</dl><h2>Commands</h2> <h3>list</h3>
<p>List available controllers.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; list</b></dd> 
<dt><b>Example Display all Bluetooth controllers available on the system</b></dt> 
<dd> <pre><b>&gt; list</b></pre>  </dd>
</dl><h3>show</h3>
<p>Controller information.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; show [ctrl]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Adapter(5)</b> properties</dd> 
<dt><b>[ctrl]</b></dt> 
<dd>Bluetooth controller address</dd> 
<dt><b>Example Display information for currently selected controller</b></dt> 
<dd> <pre><b>&gt; show</b></pre>  </dd> 
<dt><b>Example Show information for controller 00:11:22:33:44:55</b></dt> 
<dd> <pre><b>&gt; show 00:11:22:33:44:55</b></pre>  </dd>
</dl><h3>select</h3>
<p>Select default controller.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; select &lt;ctrl&gt;</b></dd> 
<dt><b>&lt;ctrl&gt;</b></dt> 
<dd>Bluetooth controller address</dd> 
<dt><b>Example Select controller 00:11:22:33:44:55</b></dt> 
<dd> <pre><b>&gt; select 00:11:22:33:44:55</b></pre>  </dd>
</dl><h3>devices</h3>
<p>List available devices, with an optional property as the filter.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; devices [Paired/Bonded/Trusted/Connected]</b></dd> 
<dt><b>[Paired/Bonded/Trusted/Connected]</b></dt> 
<dd>Filter to show only devices with specific property (optional)</dd> 
<dt><b>Example List all discovered devices</b></dt> 
<dd> <pre><b>&gt; devices</b></pre>  </dd> 
<dt><b>Example List only paired devices</b></dt> 
<dd> <pre><b>&gt; devices Paired</b></pre>  </dd> 
<dt><b>Example List only bonded devices</b></dt> 
<dd> <pre><b>&gt; devices Bonded</b></pre>  </dd> 
<dt><b>Example List only trusted devices</b></dt> 
<dd> <pre><b>&gt; devices Trusted</b></pre>  </dd> 
<dt><b>Example List only currently connected devices</b></dt> 
<dd> <pre><b>&gt; devices Connected</b></pre>  </dd>
</dl><h3>system-alias</h3>
<p>Set controller alias.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; system-alias &lt;name&gt;</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Adapter(5)</b> property <b>Alias</b></dd> 
<dt><b>&lt;name&gt;</b></dt> 
<dd>New alias name for the Bluetooth controller (required)</dd> 
<dt><b>Example Set controller alias with spaces (note quotes)</b></dt> 
<dd> <pre><b>&gt; system-alias &quot;My Desktop Bluetooth&quot;</b></pre>  </dd> 
<dt><b>Example Set controller alias without spaces</b></dt> 
<dd> <pre><b>&gt; system-alias MyLaptop</b></pre>  </dd> 
<dt><b>Example Set controller alias with hyphens</b></dt> 
<dd> <pre><b>&gt; system-alias &quot;Home-Office-PC&quot;</b></pre>  </dd>
</dl><h3>reset-alias</h3>
<p>Reset controller alias.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; reset-alias</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Adapter(5)</b> property <b>Alias</b></dd> 
<dt><b>Example Reset controller alias to default (usually the hostname)</b></dt> 
<dd> <pre><b>&gt; reset-alias</b></pre>  </dd>
</dl><h3>power</h3>
<p>Set controller power.</p>
<p>When the controller is powered off, the USB port the controller is attached to is put into a suspend state.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; power &lt;on/off&gt;</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Adapter(5)</b> property <b>Powered</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Power state - &quot;on&quot; to enable or &quot;off&quot; to disable the controller (required)</dd> 
<dt><b>Example Turn on the Bluetooth controller</b></dt> 
<dd> <pre><b>&gt; power on</b></pre>  </dd> 
<dt><b>Example Turn off the Bluetooth controller</b></dt> 
<dd> <pre><b>&gt; power off</b></pre>  </dd>
</dl><h3>advertise</h3>
<p>Enable/disable advertising with given type.</p>
<p>When the controller advertises an LE device (peripheral) it will generate a random address for its own privacy if the controller is capable of it, it will use its public address if it does not support the feature (address of the device).</p>
<p>A device can advertise if it initiated the connection to another advertising device.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; advertise &lt;on/off/type&gt;</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.LEAdvertisingManager(5)</b> method <b>RegisterAdvertisement</b></dd> 
<dt><b>&lt;on/off/type&gt;</b></dt> 
<dd>Advertising mode - &quot;on&quot;, &quot;off&quot;, &quot;peripheral&quot;, or &quot;broadcast&quot; (required)</dd> 
<dt><b>Example Enable basic LE advertising</b></dt> 
<dd> <pre><b>&gt; advertise on</b></pre>  </dd> 
<dt><b>Example Disable LE advertising</b></dt> 
<dd> <pre><b>&gt; advertise off</b></pre>  </dd> 
<dt><b>Example Advertise as peripheral device</b></dt> 
<dd> <pre><b>&gt; advertise peripheral</b></pre>  </dd> 
<dt><b>Example Advertise as broadcast source</b></dt> 
<dd> <pre><b>&gt; advertise broadcast</b></pre>  </dd>
</dl><h3>set-alias</h3>
<p>Set device alias.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; set-alias &lt;alias&gt;</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Device(5)</b> property <b>Alias</b></dd> 
<dt><b>&lt;alias&gt;</b></dt> 
<dd>New alias name for the device (required)</dd> 
<dt><b>Example Set device alias with spaces (note quotes)</b></dt> 
<dd> <pre><b>&gt; set-alias &quot;My Headphones&quot;</b></pre>  </dd> 
<dt><b>Example Set device alias without spaces</b></dt> 
<dd> <pre><b>&gt; set-alias MyMouse</b></pre>  </dd> 
<dt><b>Example Set device alias with hyphens</b></dt> 
<dd> <pre><b>&gt; set-alias &quot;Kitchen-Speaker&quot;</b></pre>  </dd>
</dl><h3>scan</h3>
<p>Scan for devices.</p>
<p>For LE, scanning is an important requirement before connecting or pairing.</p>
<p>The purpose of scanning is to find devices that are advertising with their discoverable flag set (either limited or general). Once you have found the address then you can connect or pair.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; scan &lt;on/off/bredr/le&gt;</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Adapter(5)</b> methods <b>StartDiscovery</b>, <b>StopDiscovery</b></dd> 
<dt><b>&lt;on/off/bredr/le&gt;</b></dt> 
<dd>Scan mode - &quot;on&quot;, &quot;off&quot;, &quot;bredr&quot; for Classic, or &quot;le&quot; for Low Energy (required)</dd> 
<dt><b>Example Start scanning for all device types (LE + Classic)</b></dt> 
<dd> <pre><b>&gt; scan on</b></pre>  </dd> 
<dt><b>Example Stop scanning</b></dt> 
<dd> <pre><b>&gt; scan off</b></pre>  </dd> 
<dt><b>Example Scan for Low Energy devices only</b></dt> 
<dd> <pre><b>&gt; scan le</b></pre>  </dd> 
<dt><b>Example Scan for BR/EDR (Classic) devices only</b></dt> 
<dd> <pre><b>&gt; scan bredr</b></pre>  </dd>
</dl><h3>pair</h3>
<p>Pair with device.</p>
<p>This will pair with a device and then trust and connect to it. If the device is already paired this will first remove the pairing.</p>
<p>The command can either be used while the controller is in the connected or not connected state.</p>
<p>If the controller is already connected then the pair command can be used without an arguments. If the controller is not connected, the pair command can be given the address of a device with an active scan report and it will initiate the connection before pairing.</p>
<p>Before pairing the agent must be selected to choose the authentication mechanism.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; pair [dev]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Device(5)</b> method <b>Pair</b></dd> 
<dt><b>[dev]</b></dt> 
<dd>Device MAC address (XX:XX:XX:XX:XX:XX) (optional, uses current device if omitted)</dd> 
<dt><b>Example Pair with device using MAC address</b></dt> 
<dd> <pre><b>&gt; pair 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Pair with another device</b></dt> 
<dd> <pre><b>&gt; pair AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Pair using device object path</b></dt> 
<dd> <pre><b>&gt; pair /org/bluez/hci0/dev_00_11_22_33_44_55</b></pre>  </dd>
</dl><h3>pairable</h3>
<p>Set controller pairable mode.</p>
<p>This enables/disables pairing. If pairing is disabled then the controller will not accept any pairing requests.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; pairable &lt;on/off&gt;</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Adapter(5)</b> property <b>Pairable</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Pairable mode - &quot;on&quot; to accept or &quot;off&quot; to reject pairing requests (required)</dd> 
<dt><b>Example Enable pairing (accept pairing requests)</b></dt> 
<dd> <pre><b>&gt; pairable on</b></pre>  </dd> 
<dt><b>Example Disable pairing (reject pairing requests)</b></dt> 
<dd> <pre><b>&gt; pairable off</b></pre>  </dd>
</dl><h3>discoverable</h3>
<p>Set discoverable mode.</p>
<p>This enables/disables discoverable mode. If discoverable is disabled then the controller will not respond to any scan requests.</p>
<p>In LE if discoverable if off the controller will just passively scan and not make scan requests to advertising devices. If on it will make the advertising requests.</p>
<p>It will use a random address if supported by the controller. The length of time &quot;discoverable on&quot; is valid is determined by discoverable-timeout command.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; discoverable &lt;on/off&gt;</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Adapter(5)</b> property <b>Discoverable</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Discoverable mode - &quot;on&quot; to be discoverable or &quot;off&quot; to be non-discoverable (required)</dd> 
<dt><b>Example Make controller discoverable to other devices</b></dt> 
<dd> <pre><b>&gt; discoverable on</b></pre>  </dd> 
<dt><b>Example Make controller non-discoverable</b></dt> 
<dd> <pre><b>&gt; discoverable off</b></pre>  </dd>
</dl><h3>discoverable-timeout</h3>
<p>Set discoverable timeout.</p>
<p>The time in seconds that &quot;discoverable on&quot; is valid.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; discoverable-timeout [value]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Adapter(5)</b> property <b>DiscoverableTimeout</b></dd> 
<dt><b>[value]</b></dt> 
<dd>Timeout duration in seconds for discoverable mode (0 for unlimited, optional)</dd> 
<dt><b>Example Show current discoverable timeout value</b></dt> 
<dd> <pre><b>&gt; discoverable-timeout</b></pre>  </dd> 
<dt><b>Example Set discoverable timeout to 30 seconds</b></dt> 
<dd> <pre><b>&gt; discoverable-timeout 30</b></pre>  </dd> 
<dt><b>Example Set discoverable timeout to 2 minutes</b></dt> 
<dd> <pre><b>&gt; discoverable-timeout 120</b></pre>  </dd> 
<dt><b>Example Set discoverable timeout to 5 minutes</b></dt> 
<dd> <pre><b>&gt; discoverable-timeout 300</b></pre>  </dd> 
<dt><b>Example Set unlimited discoverable timeout</b></dt> 
<dd> <pre><b>&gt; discoverable-timeout 0</b></pre>  </dd>
</dl><h3>agent</h3>
<p>Enable/disable agent with given capability.</p>
<p>This chooses the local authentication mechanism of the controller. It is needed for pairing and allows you to choose the IO capabilities of the controller.</p>
<p>The valid agent capabilities are: DisplayOnly, DisplayYesNo, KeyboardDisplay, KeyboardOnly, NoInputNoOutput.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; agent &lt;on/off/auto/capability&gt;</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.AgentManager(5)</b> method <b>RegisterAgent</b></dd> 
<dt><b>&lt;on/off/auto/capability&gt;</b></dt> 
<dd>Agent mode - &quot;on&quot;, &quot;off&quot;, &quot;auto&quot;, or capability type (DisplayOnly, DisplayYesNo, KeyboardDisplay, KeyboardOnly, NoInputNoOutput) (required)</dd> 
<dt><b>Example Enable agent with default capability</b></dt> 
<dd> <pre><b>&gt; agent on</b></pre>  </dd> 
<dt><b>Example Disable agent</b></dt> 
<dd> <pre><b>&gt; agent off</b></pre>  </dd> 
<dt><b>Example Enable agent that can only display pairing codes</b></dt> 
<dd> <pre><b>&gt; agent DisplayOnly</b></pre>  </dd> 
<dt><b>Example Enable agent that can display codes and accept/reject</b></dt> 
<dd> <pre><b>&gt; agent DisplayYesNo</b></pre>  </dd> 
<dt><b>Example Enable agent that can display and input pairing codes</b></dt> 
<dd> <pre><b>&gt; agent KeyboardDisplay</b></pre>  </dd> 
<dt><b>Example Enable agent that can only input pairing codes</b></dt> 
<dd> <pre><b>&gt; agent KeyboardOnly</b></pre>  </dd> 
<dt><b>Example Enable agent with no input/output (JustWorks)</b></dt> 
<dd> <pre><b>&gt; agent NoInputNoOutput</b></pre>  </dd>
</dl><h3>default-agent</h3>
<p>Set current agent as the default one.</p>
<p>After selecting the agent this will make it the default agent.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; default-agent</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.AgentManager(5)</b> method <b>RequestDefaultAgent</b></dd> 
<dt><b>Example Set the current agent as default</b></dt> 
<dd> <pre><b>&gt; default-agent</b></pre>  </dd>
</dl><h3>trust</h3>
<p>Trust device.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; trust [dev]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Device(5)</b> property <b>Trusted</b></dd> 
<dt><b>[dev]</b></dt> 
<dd>Device MAC address (XX:XX:XX:XX:XX:XX) or object path (optional, uses current device if omitted)</dd> 
<dt><b>Example Trust device using MAC address</b></dt> 
<dd> <pre><b>&gt; trust 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Trust another device</b></dt> 
<dd> <pre><b>&gt; trust AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Trust device using object path</b></dt> 
<dd> <pre><b>&gt; trust /org/bluez/hci0/dev_00_11_22_33_44_55</b></pre>  </dd>
</dl><h3>untrust</h3>
<p>Untrust device.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; untrust [dev]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Device(5)</b> property <b>Trusted</b></dd> 
<dt><b>[dev]</b></dt> 
<dd>Device MAC address (XX:XX:XX:XX:XX:XX) or object path (optional, uses current device if omitted)</dd> 
<dt><b>Example Remove trust from device using MAC address</b></dt> 
<dd> <pre><b>&gt; untrust 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Remove trust from another device</b></dt> 
<dd> <pre><b>&gt; untrust AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Remove trust using object path</b></dt> 
<dd> <pre><b>&gt; untrust /org/bluez/hci0/dev_00_11_22_33_44_55</b></pre>  </dd>
</dl><h3>block</h3>
<p>Block device.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; block [dev]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Device(5)</b> property <b>Blocked</b></dd> 
<dt><b>[dev]</b></dt> 
<dd>Device MAC address (XX:XX:XX:XX:XX:XX) or object path (optional, uses current device if omitted)</dd> 
<dt><b>Example Block device using MAC address</b></dt> 
<dd> <pre><b>&gt; block 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Block another device</b></dt> 
<dd> <pre><b>&gt; block AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Block device using object path</b></dt> 
<dd> <pre><b>&gt; block /org/bluez/hci0/dev_00_11_22_33_44_55</b></pre>  </dd>
</dl><h3>unblock</h3>
<p>Unblock device</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; unblock [dev]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Device(5)</b> property <b>Blocked</b></dd> 
<dt><b>[dev]</b></dt> 
<dd>Device MAC address (XX:XX:XX:XX:XX:XX) or object path (optional, uses current device if omitted)</dd> 
<dt><b>Example Unblock device using MAC address</b></dt> 
<dd> <pre><b>&gt; unblock 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Unblock another device</b></dt> 
<dd> <pre><b>&gt; unblock AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Unblock device using object path</b></dt> 
<dd> <pre><b>&gt; unblock /org/bluez/hci0/dev_00_11_22_33_44_55</b></pre>  </dd>
</dl><h3>remove</h3>
<p>Remove device.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; remove &lt;dev&gt;</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Adapter(5)</b> method <b>RemoveDevice</b></dd> 
<dt><b>&lt;dev&gt;</b></dt> 
<dd>Device MAC address (XX:XX:XX:XX:XX:XX) or object path (required)</dd> 
<dt><b>Example Remove device using MAC address</b></dt> 
<dd> <pre><b>&gt; remove 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Remove another device</b></dt> 
<dd> <pre><b>&gt; remove AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Remove device using object path</b></dt> 
<dd> <pre><b>&gt; remove /org/bluez/hci0/dev_00_11_22_33_44_55</b></pre>  </dd>
</dl><h3>connect</h3>
<p>Connect device.</p>
<p>This will initiate a connection to a device.</p>
<p>By default this commands tries to connect all the profiles the remote device supports and have been flagged as auto-connectable. In case when the UUID of the remote service is given only that service will be connected. The UUID can be either a short form (16-bit UUID) or a long form (128-bit UUID). There are also some special values for well-known profiles like &quot;a2dp-sink&quot;, &quot;a2dp-source&quot;, &quot;hfp-hf&quot;, &quot;hfp-ag&quot;, &quot;ftp&quot; or &quot;spp&quot;.</p>
<p>To connect with an LE device the controller must have an active scan report of the device it wants to connect to.</p>
<p>If no advertising report is received before the timeout a le-connection-abort-by-local error will be issued. In that case either try again to connect assuming the device is advertising.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; connect &lt;dev&gt; [uuid]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Device(5)</b> methods <b>Connect</b>, <b>ConnectProfile</b></dd> 
<dt><b>&lt;dev&gt;</b></dt> 
<dd>Device MAC address (XX:XX:XX:XX:XX:XX) or object path (required)</dd> 
<dt><b>[uuid]</b></dt> 
<dd>Specific service UUID to connect to (16-bit, 128-bit UUID, or profile name like &quot;a2dp-sink&quot;, &quot;hfp-hf&quot;, etc.) (optional)</dd> 
<dt><b>Example Connect to device (all supported profiles)</b></dt> 
<dd> <pre><b>&gt; connect 1C:48:F9:9D:81:5C</b></pre>  </dd> 
<dt><b>Example Connect to HSP Headset profile</b></dt> 
<dd> <pre><b>&gt; connect 1C:48:F9:9D:81:5C hsp-hs</b></pre>  </dd> 
<dt><b>Example Connect to A2DP Sink profile</b></dt> 
<dd> <pre><b>&gt; connect 1C:48:F9:9D:81:5C a2dp-sink</b></pre>  </dd> 
<dt><b>Example Connect to A2DP Source profile</b></dt> 
<dd> <pre><b>&gt; connect 1C:48:F9:9D:81:5C a2dp-source</b></pre>  </dd> 
<dt><b>Example Connect to HFP Hands-Free profile</b></dt> 
<dd> <pre><b>&gt; connect 1C:48:F9:9D:81:5C hfp-hf</b></pre>  </dd> 
<dt><b>Example Connect to HFP Audio Gateway profile</b></dt> 
<dd> <pre><b>&gt; connect 1C:48:F9:9D:81:5C hfp-ag</b></pre>  </dd> 
<dt><b>Example Connect to File Transfer Profile</b></dt> 
<dd> <pre><b>&gt; connect 1C:48:F9:9D:81:5C ftp</b></pre>  </dd> 
<dt><b>Example Connect to Serial Port Profile</b></dt> 
<dd> <pre><b>&gt; connect 1C:48:F9:9D:81:5C spp</b></pre>  </dd> 
<dt><b>Example Connect using full 128-bit UUID (HSP)</b></dt> 
<dd> <pre><b>&gt; connect 1C:48:F9:9D:81:5C 00001108-0000-1000-8000-00805f9b34fb</b></pre>  </dd> 
<dt><b>Example Connect using short 16-bit UUID (HSP)</b></dt> 
<dd> <pre><b>&gt; connect 1C:48:F9:9D:81:5C 0x1108</b></pre>  </dd> 
<dt><b>Example Connect to A2DP profile using short UUID</b></dt> 
<dd> <pre><b>&gt; connect 1C:48:F9:9D:81:5C 0x110E</b></pre>  </dd>
</dl><h3>disconnect</h3>
<p>Disconnect device.</p>
<p>By default this commands disconnects all profiles and then terminates the connection. In case when the UUID of the remote service is given only that service will be disconnected.</p>
<p>For LE when disconnecting from an active connection the device address is not needed.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; disconnect [dev] [uuid]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Device(5)</b> methods <b>Disconnect</b>, <b>DisconnectProfile</b></dd> 
<dt><b>[dev]</b></dt> 
<dd>Device MAC address (XX:XX:XX:XX:XX:XX) or object path (optional, uses current device if omitted)</dd> 
<dt><b>[uuid]</b></dt> 
<dd>Specific service UUID to disconnect from (16-bit, 128-bit UUID, or profile name) (optional)</dd> 
<dt><b>Example Disconnect all profiles and terminate connection</b></dt> 
<dd> <pre><b>&gt; disconnect 1C:48:F9:9D:81:5C</b></pre>  </dd> 
<dt><b>Example Disconnect only A2DP Sink profile</b></dt> 
<dd> <pre><b>&gt; disconnect 1C:48:F9:9D:81:5C a2dp-sink</b></pre>  </dd> 
<dt><b>Example Disconnect only HFP Hands-Free profile</b></dt> 
<dd> <pre><b>&gt; disconnect 1C:48:F9:9D:81:5C hfp-hf</b></pre>  </dd> 
<dt><b>Example Disconnect only Serial Port Profile</b></dt> 
<dd> <pre><b>&gt; disconnect 1C:48:F9:9D:81:5C spp</b></pre>  </dd> 
<dt><b>Example Disconnect A2DP profile using short UUID</b></dt> 
<dd> <pre><b>&gt; disconnect 1C:48:F9:9D:81:5C 0x110E</b></pre>  </dd> 
<dt><b>Example Disconnect HSP profile using full UUID</b></dt> 
<dd> <pre><b>&gt; disconnect 1C:48:F9:9D:81:5C 00001108-0000-1000-8000-00805f9b34fb</b></pre>  </dd>
</dl><h3>info</h3>
<p>Device information.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; info [dev/set]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Device(5)</b> properties</dd> 
<dt><b>[dev/set]</b></dt> 
<dd>Device MAC address (XX:XX:XX:XX:XX:XX), object path, or DeviceSet (optional, uses current device if omitted)</dd> 
<dt><b>Example Show detailed information for device</b></dt> 
<dd> <pre><b>&gt; info 1C:48:F9:9D:81:5C</b></pre>  </dd> 
<dt><b>Example Show information for another device</b></dt> 
<dd> <pre><b>&gt; info 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Show device info using object path</b></dt> 
<dd> <pre><b>&gt; info /org/bluez/hci0/dev_1C_48_F9_9D_81_5C</b></pre>  </dd>
</dl><h3>bearer</h3>
<p>Get/Set preferred bearer.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; bearer &lt;dev&gt; [last-seen/bredr/le]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Device(5)</b> property <b>PreferredBearer</b></dd> 
<dt><b>&lt;dev&gt;</b></dt> 
<dd>Device MAC address (XX:XX:XX:XX:XX:XX) or object path (required)</dd> 
<dt><b>[last-seen/bredr/le]</b></dt> 
<dd>Preferred bearer type - &quot;last-seen&quot;, &quot;bredr&quot; for Classic, or &quot;le&quot; for Low Energy (optional)</dd> 
<dt><b>Example get preferred bearer</b></dt> 
<dd> <pre>&gt; bearer &lt;addr&gt;
PreferredBearer: last-seen
    </pre>  </dd> 
<dt><b>Example set preferred bearer to LE</b></dt> 
<dd> <pre>&gt; bearer &lt;addr&gt; le
[CHG] Device &lt;addr&gt; PreferredBearer: le
Changing le succeeded</pre>  </dd> 
<dt><b>Example set preferred bearer to BREDR</b></dt> 
<dd> <pre>&gt; bearer &lt;addr&gt; bredr
[CHG] Device &lt;addr&gt; PreferredBearer: bredr
Changing bredr succeeded</pre>  </dd>
</dl><h2>Advertise Submenu</h2>
<p>See <b>bluetoothctl-advertise(1)</b>.</p> <h2>Monitor Submenu</h2>
<p>See <b>bluetoothctl-monitor(1)</b></p> <h2>Scan Submenu</h2>
<p>See <b>bluetoothctl-scan(1)</b></p> <h2>Gatt Submenu</h2>
<p>See <b>bluetoothctl-gatt(1)</b></p> <h2>Admin Submenu</h2>
<p>See <b>bluetoothctl-admin(1)</b></p> <h2>Player Submenu</h2>
<p>See <b>bluetoothctl-player(1)</b></p> <h2>Endpoint Submenu</h2>
<p>See <b>bluetoothctl-endpoint(1)</b></p> <h2>Transport Submenu</h2>
<p>See <b>bluetoothctl-transport(1)</b></p> <h2>Management Submenu</h2>
<p>See <b>bluetoothctl-mgmt(1)</b></p> <h2>Assistant Submenu</h2>
<p>See <b>bluetoothctl-assistant(1)</b></p> <h2>LE Submenu</h2>
<p>See <b>bluetoothctl-le(1)</b></p> <h2>BREDR Submenu</h2>
<p>See <b>bluetoothctl-bredr(1)</b></p> <h2>AUTOMATION</h2>
<p>Two common ways to automate the tool are to use Here Docs or the program expect. Using Here Docs to show information about the Bluetooth controller.</p> 
<pre>bluetoothctl &lt;&lt;EOF
list
show
EOF
</pre>
<h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
