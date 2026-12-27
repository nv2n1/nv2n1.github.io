---
title: "bluetoothctl-mgmt(1)"
name: "bluetoothctl-mgmt"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bluetoothctl-mgmt/"
description: "bluetoothctl-mgmt – Management Submenu"
---

<p>bluetoothctl-mgmt - Management Submenu</p> <h2>SYNOPSIS</h2>
<p>bluetoothctl [--options] [mgmt.commands]</p><p>Note:</p><p>This submenu communicates directly with the kernel via the Bluetooth Management socket (mgmt), bypassing the BlueZ D-Bus API. Commands use the Bluetooth Management API defined in the kernel documentation.</p><h2>Mgmt Commands</h2> <h3>select</h3>
<p>Select a different index</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; select &lt;index&gt;</b></dd> 
<dt><b>&lt;index&gt;</b></dt> 
<dd>Controller index number (0-based) to select</dd> 
<dt><b>Example Select controller index 0 (hci0)</b></dt> 
<dd> <pre><b>&gt; select 0</b></pre>  </dd> 
<dt><b>Example Select controller index 1 (hci1)</b></dt> 
<dd> <pre><b>&gt; select 1</b></pre>  </dd> 
<dt><b>Example Select controller index 2 (hci2)</b></dt> 
<dd> <pre><b>&gt; select 2</b></pre>  </dd>
</dl><h3>revision</h3>
<p>Get the MGMT Revision</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; revision</b></dd> 
<dt><b>Example Display MGMT API revision information</b></dt> 
<dd> <pre><b>&gt; revision</b></pre>  </dd>
</dl><h3>commands</h3>
<p>List supported commands</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; commands</b></dd> 
<dt><b>Example List all supported management commands</b></dt> 
<dd> <pre><b>&gt; commands</b></pre>  </dd>
</dl><h3>config</h3>
<p>Show configuration info</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; config</b></dd> 
<dt><b>Example Show current controller configuration</b></dt> 
<dd> <pre><b>&gt; config</b></pre>  </dd>
</dl><h3>info</h3>
<p>Show controller info</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; info</b></dd> 
<dt><b>Example Show detailed controller information</b></dt> 
<dd> <pre><b>&gt; info</b></pre>  </dd>
</dl><h3>extinfo</h3>
<p>Show extended controller info</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; extinfo</b></dd> 
<dt><b>Example Show extended controller information</b></dt> 
<dd> <pre><b>&gt; extinfo</b></pre>  </dd>
</dl><h3>auto-power</h3>
<p>Power all available features</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; auto-power</b></dd> 
<dt><b>Example Automatically power on all available controller features</b></dt> 
<dd> <pre><b>&gt; auto-power</b></pre>  </dd>
</dl><h3>power</h3>
<p>Toggle powered state</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; power &lt;on/off&gt;</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Power state - &quot;on&quot; to enable controller, &quot;off&quot; to disable</dd> 
<dt><b>Example Power on the controller</b></dt> 
<dd> <pre><b>&gt; power on</b></pre>  </dd> 
<dt><b>Example Power off the controller</b></dt> 
<dd> <pre><b>&gt; power off</b></pre>  </dd>
</dl><h3>discov</h3>
<p>Toggle discoverable state</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; discov &lt;yes/no/limited&gt; [timeout]</b></dd> 
<dt><b>&lt;yes/no/limited&gt;</b></dt> 
<dd>Discoverable mode - &quot;yes&quot; for general, &quot;no&quot; to disable, &quot;limited&quot; for limited discoverable</dd> 
<dt><b>[timeout]</b></dt> 
<dd>Optional timeout in seconds for discoverable mode duration</dd> 
<dt><b>Example Make controller discoverable indefinitely</b></dt> 
<dd> <pre><b>&gt; discov yes</b></pre>  </dd> 
<dt><b>Example Make controller non-discoverable</b></dt> 
<dd> <pre><b>&gt; discov no</b></pre>  </dd> 
<dt><b>Example Enable limited discoverable mode</b></dt> 
<dd> <pre><b>&gt; discov limited</b></pre>  </dd> 
<dt><b>Example Make discoverable for 30 seconds</b></dt> 
<dd> <pre><b>&gt; discov yes 30</b></pre>  </dd> 
<dt><b>Example Make discoverable for 2 minutes</b></dt> 
<dd> <pre><b>&gt; discov yes 120</b></pre>  </dd> 
<dt><b>Example Make discoverable for 5 minutes</b></dt> 
<dd> <pre><b>&gt; discov yes 300</b></pre>  </dd> 
<dt><b>Example Limited discoverable for 60 seconds</b></dt> 
<dd> <pre><b>&gt; discov limited 60</b></pre>  </dd>
</dl><h3>connectable</h3>
<p>Toggle connectable state</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; connectable &lt;on/off&gt;</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Connectable state - &quot;on&quot; to allow connections, &quot;off&quot; to reject</dd> 
<dt><b>Example Make controller connectable</b></dt> 
<dd> <pre><b>&gt; connectable on</b></pre>  </dd> 
<dt><b>Example Make controller non-connectable</b></dt> 
<dd> <pre><b>&gt; connectable off</b></pre>  </dd>
</dl><h3>fast-conn</h3>
<p>Toggle fast connectable state</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; fast-conn &lt;on/off&gt;</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Fast connectable state - &quot;on&quot; to enable fast connection mode, &quot;off&quot; to disable</dd> 
<dt><b>Example Enable fast connectable mode</b></dt> 
<dd> <pre><b>&gt; fast-conn on</b></pre>  </dd> 
<dt><b>Example Disable fast connectable mode</b></dt> 
<dd> <pre><b>&gt; fast-conn off</b></pre>  </dd>
</dl><h3>bondable</h3>
<p>Toggle bondable state</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; bondable &lt;on/off&gt;</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Bondable state - &quot;on&quot; to enable bonding capability, &quot;off&quot; to disable</dd> 
<dt><b>Example Enable bonding capability</b></dt> 
<dd> <pre><b>&gt; bondable on</b></pre>  </dd> 
<dt><b>Example Disable bonding capability</b></dt> 
<dd> <pre><b>&gt; bondable off</b></pre>  </dd>
</dl><h3>pairable</h3>
<p>Toggle bondable state</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; pairable &lt;on/off&gt;</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Pairable state - &quot;on&quot; to enable pairing capability, &quot;off&quot; to disable</dd> 
<dt><b>Example Enable pairing capability</b></dt> 
<dd> <pre><b>&gt; pairable on</b></pre>  </dd> 
<dt><b>Example Disable pairing capability</b></dt> 
<dd> <pre><b>&gt; pairable off</b></pre>  </dd>
</dl><h3>linksec</h3>
<p>Toggle link level security</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; linksec &lt;on/off&gt;</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Link level security - &quot;on&quot; to enable, &quot;off&quot; to disable</dd> 
<dt><b>Example Enable link level security</b></dt> 
<dd> <pre><b>&gt; linksec on</b></pre>  </dd> 
<dt><b>Example Disable link level security</b></dt> 
<dd> <pre><b>&gt; linksec off</b></pre>  </dd>
</dl><h3>ssp</h3>
<p>Toggle SSP mode</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; ssp &lt;on/off&gt;</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Secure Simple Pairing mode - &quot;on&quot; to enable SSP, &quot;off&quot; to disable</dd> 
<dt><b>Example Enable Secure Simple Pairing</b></dt> 
<dd> <pre><b>&gt; ssp on</b></pre>  </dd> 
<dt><b>Example Disable Secure Simple Pairing</b></dt> 
<dd> <pre><b>&gt; ssp off</b></pre>  </dd>
</dl><h3>sc</h3>
<p>Toggle SC support</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; sc &lt;on/off/only&gt;</b></dd> 
<dt><b>&lt;on/off/only&gt;</b></dt> 
<dd>Secure Connections support - &quot;on&quot; to enable, &quot;off&quot; to disable, &quot;only&quot; for exclusive use</dd> 
<dt><b>Example Enable Secure Connections support</b></dt> 
<dd> <pre><b>&gt; sc on</b></pre>  </dd> 
<dt><b>Example Disable Secure Connections support</b></dt> 
<dd> <pre><b>&gt; sc off</b></pre>  </dd> 
<dt><b>Example Use Secure Connections exclusively</b></dt> 
<dd> <pre><b>&gt; sc only</b></pre>  </dd>
</dl><h3>hs</h3>
<p>Toggle HS support</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; hs &lt;on/off&gt;</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>High Speed support - &quot;on&quot; to enable 802.11 High Speed, &quot;off&quot; to disable</dd> 
<dt><b>Example Enable High Speed support</b></dt> 
<dd> <pre><b>&gt; hs on</b></pre>  </dd> 
<dt><b>Example Disable High Speed support</b></dt> 
<dd> <pre><b>&gt; hs off</b></pre>  </dd>
</dl><h3>le</h3>
<p>Toggle LE support</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; le &lt;on/off&gt;</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Low Energy support - &quot;on&quot; to enable LE functionality, &quot;off&quot; to disable</dd> 
<dt><b>Example Enable Low Energy support</b></dt> 
<dd> <pre><b>&gt; le on</b></pre>  </dd> 
<dt><b>Example Disable Low Energy support</b></dt> 
<dd> <pre><b>&gt; le off</b></pre>  </dd>
</dl><h3>advertising</h3>
<p>Toggle LE advertising</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; advertising &lt;on/off&gt;</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>LE advertising state - &quot;on&quot; to enable advertising, &quot;off&quot; to disable</dd> 
<dt><b>Example Enable LE advertising</b></dt> 
<dd> <pre><b>&gt; advertising on</b></pre>  </dd> 
<dt><b>Example Disable LE advertising</b></dt> 
<dd> <pre><b>&gt; advertising off</b></pre>  </dd>
</dl><h3>bredr</h3>
<p>Toggle BR/EDR support</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; bredr &lt;on/off&gt;</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>BR/EDR support - &quot;on&quot; to enable Classic Bluetooth, &quot;off&quot; to disable</dd> 
<dt><b>Example Enable BR/EDR (Classic Bluetooth) support</b></dt> 
<dd> <pre><b>&gt; bredr on</b></pre>  </dd> 
<dt><b>Example Disable BR/EDR support</b></dt> 
<dd> <pre><b>&gt; bredr off</b></pre>  </dd>
</dl><h3>privacy</h3>
<p>Toggle privacy support</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; privacy &lt;on/off&gt; [irk]</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Privacy support - &quot;on&quot; to enable privacy features, &quot;off&quot; to disable</dd> 
<dt><b>[irk]</b></dt> 
<dd>Optional 32-character hexadecimal Identity Resolving Key</dd> 
<dt><b>Example Enable privacy with auto-generated IRK</b></dt> 
<dd> <pre><b>&gt; privacy on</b></pre>  </dd> 
<dt><b>Example Disable privacy</b></dt> 
<dd> <pre><b>&gt; privacy off</b></pre>  </dd> 
<dt><b>Example Enable privacy with specific IRK</b></dt> 
<dd> <pre><b>&gt; privacy on 0123456789abcdef0123456789abcdef</b></pre>  </dd> 
<dt><b>Example Enable privacy with different IRK</b></dt> 
<dd> <pre><b>&gt; privacy on 1234567890abcdef1234567890abcdef</b></pre>  </dd>
</dl><h3>class</h3>
<p>Set device major/minor class</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; class &lt;major&gt; &lt;minor&gt;</b></dd> 
<dt><b>&lt;major&gt;</b></dt> 
<dd>Major device class code (hexadecimal)</dd> 
<dt><b>&lt;minor&gt;</b></dt> 
<dd>Minor device class code (hexadecimal)</dd> 
<dt><b>Example Set class to Audio/Video - Wearable Headset</b></dt> 
<dd> <pre><b>&gt; class 0x04 0x01</b></pre>  </dd> 
<dt><b>Example Set class to Audio/Video - Hands-free</b></dt> 
<dd> <pre><b>&gt; class 0x04 0x02</b></pre>  </dd> 
<dt><b>Example Set class to Audio/Video - Headphones</b></dt> 
<dd> <pre><b>&gt; class 0x04 0x06</b></pre>  </dd> 
<dt><b>Example Set class to Audio/Video - VCR</b></dt> 
<dd> <pre><b>&gt; class 0x04 0x0B</b></pre>  </dd> 
<dt><b>Example Set class to Computer - Desktop workstation</b></dt> 
<dd> <pre><b>&gt; class 0x01 0x01</b></pre>  </dd> 
<dt><b>Example Set class to Computer - Server</b></dt> 
<dd> <pre><b>&gt; class 0x01 0x02</b></pre>  </dd> 
<dt><b>Example Set class to Computer - Laptop</b></dt> 
<dd> <pre><b>&gt; class 0x01 0x03</b></pre>  </dd> 
<dt><b>Example Set class to Computer - Handheld PC/PDA</b></dt> 
<dd> <pre><b>&gt; class 0x01 0x04</b></pre>  </dd> 
<dt><b>Example Set class to Phone - Cellular</b></dt> 
<dd> <pre><b>&gt; class 0x02 0x01</b></pre>  </dd> 
<dt><b>Example Set class to Phone - Cordless</b></dt> 
<dd> <pre><b>&gt; class 0x02 0x02</b></pre>  </dd> 
<dt><b>Example Set class to Phone - Smart phone</b></dt> 
<dd> <pre><b>&gt; class 0x02 0x03</b></pre>  </dd>
</dl><h3>disconnect</h3>
<p>Disconnect device</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; disconnect [-t type] &lt;remote address&gt;</b></dd> 
<dt><b>[-t type]</b></dt> 
<dd>Optional address type (public, random, le_public, le_random)</dd> 
<dt><b>&lt;remote address&gt;</b></dt> 
<dd>Bluetooth address of device to disconnect</dd> 
<dt><b>Example Disconnect device using public address</b></dt> 
<dd> <pre><b>&gt; disconnect 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Disconnect another device</b></dt> 
<dd> <pre><b>&gt; disconnect AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Disconnect device with public address type</b></dt> 
<dd> <pre><b>&gt; disconnect -t public 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Disconnect device with random address type</b></dt> 
<dd> <pre><b>&gt; disconnect -t random AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Disconnect LE device with public address</b></dt> 
<dd> <pre><b>&gt; disconnect -t le_public 11:22:33:44:55:66</b></pre>  </dd> 
<dt><b>Example Disconnect LE device with random address</b></dt> 
<dd> <pre><b>&gt; disconnect -t le_random CC:DD:EE:FF:00:11</b></pre>  </dd>
</dl><h3>con</h3>
<p>List connections</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; con</b></dd> 
<dt><b>Example List all active connections</b></dt> 
<dd> <pre><b>&gt; con</b></pre>  </dd>
</dl><h3>find</h3>
<p>Discover nearby devices</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; find [-l|-b] [-L]</b></dd> 
<dt><b>[-l|-b]</b></dt> 
<dd>Discovery type - &quot;-l&quot; for LE only, &quot;-b&quot; for BR/EDR only (default: both)</dd> 
<dt><b>[-L]</b></dt> 
<dd>Limited discovery mode flag</dd> 
<dt><b>Example Discover both LE and BR/EDR devices</b></dt> 
<dd> <pre><b>&gt; find</b></pre>  </dd> 
<dt><b>Example Discover LE devices only</b></dt> 
<dd> <pre><b>&gt; find -l</b></pre>  </dd> 
<dt><b>Example Discover BR/EDR devices only</b></dt> 
<dd> <pre><b>&gt; find -b</b></pre>  </dd> 
<dt><b>Example Discover devices in limited mode</b></dt> 
<dd> <pre><b>&gt; find -L</b></pre>  </dd> 
<dt><b>Example Discover LE devices in limited mode</b></dt> 
<dd> <pre><b>&gt; find -l -L</b></pre>  </dd> 
<dt><b>Example Discover BR/EDR devices in limited mode</b></dt> 
<dd> <pre><b>&gt; find -b -L</b></pre>  </dd>
</dl><h3>find-service</h3>
<p>Discover nearby service</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; find-service [-u UUID] [-r RSSI_Threshold] [-l|-b]</b></dd> 
<dt><b>[-u UUID]</b></dt> 
<dd>Service UUID to search for (16-bit, 32-bit, or 128-bit)</dd> 
<dt><b>[-r RSSI_Threshold]</b></dt> 
<dd>Minimum RSSI value in dBm for device filtering</dd> 
<dt><b>[-l|-b]</b></dt> 
<dd>Discovery type - &quot;-l&quot; for LE only, &quot;-b&quot; for BR/EDR only</dd> 
<dt><b>Example Find devices with Generic Access service</b></dt> 
<dd> <pre><b>&gt; find-service -u 0x1800</b></pre>  </dd> 
<dt><b>Example Find devices with Battery Service</b></dt> 
<dd> <pre><b>&gt; find-service -u 0x180F</b></pre>  </dd> 
<dt><b>Example Find devices with custom service</b></dt> 
<dd> <pre><b>&gt; find-service -u 12345678-1234-5678-9abc-123456789abc</b></pre>  </dd> 
<dt><b>Example Find devices with RSSI ≥ -60 dBm</b></dt> 
<dd> <pre><b>&gt; find-service -r -60</b></pre>  </dd> 
<dt><b>Example Find devices with RSSI ≥ -80 dBm</b></dt> 
<dd> <pre><b>&gt; find-service -r -80</b></pre>  </dd> 
<dt><b>Example Find Battery Service devices with RSSI ≥ -70 dBm</b></dt> 
<dd> <pre><b>&gt; find-service -u 0x180F -r -70</b></pre>  </dd> 
<dt><b>Example Find Generic Access on LE devices with strong signal</b></dt> 
<dd> <pre><b>&gt; find-service -u 0x1800 -r -50 -l</b></pre>  </dd> 
<dt><b>Example Find Serial Port Profile on BR/EDR devices</b></dt> 
<dd> <pre><b>&gt; find-service -u 0x1101 -b</b></pre>  </dd> 
<dt><b>Example Find Battery Service on LE devices</b></dt> 
<dd> <pre><b>&gt; find-service -u 0x180F -l</b></pre>  </dd>
</dl><h3>stop-find</h3>
<p>Stop discovery</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; stop-find [-l|-b]</b></dd> 
<dt><b>[-l|-b]</b></dt> 
<dd>Discovery type to stop - &quot;-l&quot; for LE only, &quot;-b&quot; for BR/EDR only (default: all)</dd> 
<dt><b>Example Stop all discovery</b></dt> 
<dd> <pre><b>&gt; stop-find</b></pre>  </dd> 
<dt><b>Example Stop LE discovery only</b></dt> 
<dd> <pre><b>&gt; stop-find -l</b></pre>  </dd> 
<dt><b>Example Stop BR/EDR discovery only</b></dt> 
<dd> <pre><b>&gt; stop-find -b</b></pre>  </dd>
</dl><h3>name</h3>
<p>Set local name</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; name &lt;name&gt; [shortname]</b></dd> 
<dt><b>&lt;name&gt;</b></dt> 
<dd>Complete local name for the controller</dd> 
<dt><b>[shortname]</b></dt> 
<dd>Optional shortened local name</dd> 
<dt><b>Example Set complete local name</b></dt> 
<dd> <pre><b>&gt; name &quot;My Bluetooth Device&quot;</b></pre>  </dd> 
<dt><b>Example Set name without spaces</b></dt> 
<dd> <pre><b>&gt; name MyComputer</b></pre>  </dd> 
<dt><b>Example Set name with hyphens</b></dt> 
<dd> <pre><b>&gt; name &quot;Home-Office-PC&quot;</b></pre>  </dd> 
<dt><b>Example Set both complete and shortened names</b></dt> 
<dd> <pre><b>&gt; name &quot;My Long Device Name&quot; MyDevice</b></pre>  </dd> 
<dt><b>Example Set descriptive and short names</b></dt> 
<dd> <pre><b>&gt; name &quot;Professional Workstation&quot; ProWork</b></pre>  </dd> 
<dt><b>Example Set audio device names</b></dt> 
<dd> <pre><b>&gt; name &quot;Bluetooth Audio Headset&quot; BT-Audio</b></pre>  </dd>
</dl><h3>pair</h3>
<p>Pair with a remote device</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; pair [-c cap] [-t type] &lt;remote address&gt;</b></dd> 
<dt><b>[-c cap]</b></dt> 
<dd>IO capability (DisplayOnly, DisplayYesNo, KeyboardOnly, NoInputNoOutput, KeyboardDisplay)</dd> 
<dt><b>[-t type]</b></dt> 
<dd>Address type (public, random, le_public, le_random)</dd> 
<dt><b>&lt;remote address&gt;</b></dt> 
<dd>Bluetooth address of device to pair with</dd> 
<dt><b>Example Pair with device using default settings</b></dt> 
<dd> <pre><b>&gt; pair 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Pair with another device</b></dt> 
<dd> <pre><b>&gt; pair AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Pair with display-only IO capability</b></dt> 
<dd> <pre><b>&gt; pair -c DisplayOnly 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Pair with display and yes/no capability</b></dt> 
<dd> <pre><b>&gt; pair -c DisplayYesNo AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Pair with keyboard-only capability</b></dt> 
<dd> <pre><b>&gt; pair -c KeyboardOnly 11:22:33:44:55:66</b></pre>  </dd> 
<dt><b>Example Pair with no I/O capability</b></dt> 
<dd> <pre><b>&gt; pair -c NoInputNoOutput CC:DD:EE:FF:00:11</b></pre>  </dd> 
<dt><b>Example Pair with keyboard and display capability</b></dt> 
<dd> <pre><b>&gt; pair -c KeyboardDisplay 22:33:44:55:66:77</b></pre>  </dd> 
<dt><b>Example Pair with public address device</b></dt> 
<dd> <pre><b>&gt; pair -t public 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Pair with random address device</b></dt> 
<dd> <pre><b>&gt; pair -t random AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Pair with LE public address device</b></dt> 
<dd> <pre><b>&gt; pair -t le_public 11:22:33:44:55:66</b></pre>  </dd> 
<dt><b>Example Pair with LE random address device</b></dt> 
<dd> <pre><b>&gt; pair -t le_random CC:DD:EE:FF:00:11</b></pre>  </dd> 
<dt><b>Example Pair LE device with keyboard/display capability</b></dt> 
<dd> <pre><b>&gt; pair -c KeyboardDisplay -t le_public 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Pair random address device with display/yes-no capability</b></dt> 
<dd> <pre><b>&gt; pair -c DisplayYesNo -t random AA:BB:CC:DD:EE:FF</b></pre>  </dd>
</dl><h3>cancelpair</h3>
<p>Cancel pairing</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; cancelpair [-t type] &lt;remote address&gt;</b></dd> 
<dt><b>[-t type]</b></dt> 
<dd>Address type (public, random, le_public, le_random)</dd> 
<dt><b>&lt;remote address&gt;</b></dt> 
<dd>Bluetooth address of device to cancel pairing with</dd> 
<dt><b>Example Cancel ongoing pairing with device</b></dt> 
<dd> <pre><b>&gt; cancelpair 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Cancel pairing with another device</b></dt> 
<dd> <pre><b>&gt; cancelpair AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Cancel pairing with public address device</b></dt> 
<dd> <pre><b>&gt; cancelpair -t public 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Cancel pairing with LE random address device</b></dt> 
<dd> <pre><b>&gt; cancelpair -t le_random AA:BB:CC:DD:EE:FF</b></pre>  </dd>
</dl><h3>unpair</h3>
<p>Unpair device</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; unpair [-t type] &lt;remote address&gt;</b></dd> 
<dt><b>[-t type]</b></dt> 
<dd>Address type (public, random, le_public, le_random)</dd> 
<dt><b>&lt;remote address&gt;</b></dt> 
<dd>Bluetooth address of device to unpair</dd> 
<dt><b>Example Remove pairing with device</b></dt> 
<dd> <pre><b>&gt; unpair 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Remove pairing with another device</b></dt> 
<dd> <pre><b>&gt; unpair AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Unpair public address device</b></dt> 
<dd> <pre><b>&gt; unpair -t public 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Unpair LE public address device</b></dt> 
<dd> <pre><b>&gt; unpair -t le_public 11:22:33:44:55:66</b></pre>  </dd> 
<dt><b>Example Unpair LE random address device</b></dt> 
<dd> <pre><b>&gt; unpair -t le_random CC:DD:EE:FF:00:11</b></pre>  </dd>
</dl><h3>keys</h3>
<p>Load Link Keys</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; keys</b></dd> 
<dt><b>Example Load stored link keys</b></dt> 
<dd> <pre><b>&gt; keys</b></pre>  </dd>
</dl><h3>ltks</h3>
<p>Load Long Term Keys</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; ltks</b></dd> 
<dt><b>Example Load stored LE long term keys</b></dt> 
<dd> <pre><b>&gt; ltks</b></pre>  </dd>
</dl><h3>irks</h3>
<p>Load Identity Resolving Keys</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; irks [--local index] [--file file path]</b></dd> 
<dt><b>[--local index]</b></dt> 
<dd>Local controller index to use</dd> 
<dt><b>[--file file path]</b></dt> 
<dd>Custom IRK configuration file path</dd> 
<dt><b>Example Load IRKs with default local index and file</b></dt> 
<dd> <pre><b>&gt; irks</b></pre>  </dd> 
<dt><b>Example Load IRKs for controller index 0</b></dt> 
<dd> <pre><b>&gt; irks --local 0</b></pre>  </dd> 
<dt><b>Example Load IRKs for controller index 1</b></dt> 
<dd> <pre><b>&gt; irks --local 1</b></pre>  </dd> 
<dt><b>Example Load IRKs from custom configuration file</b></dt> 
<dd> <pre><b>&gt; irks --file /etc/bluetooth/irks.conf</b></pre>  </dd> 
<dt><b>Example Load IRKs from user file</b></dt> 
<dd> <pre><b>&gt; irks --file /home/user/bluetooth_irks.txt</b></pre>  </dd> 
<dt><b>Example Load IRKs for hci0 from specific file</b></dt> 
<dd> <pre><b>&gt; irks --local 0 --file /etc/bluetooth/hci0_irks.conf</b></pre>  </dd>
</dl><h3>block</h3>
<p>Block Device</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; block [-t type] &lt;remote address&gt;</b></dd> 
<dt><b>[-t type]</b></dt> 
<dd>Address type (public, random, le_public, le_random)</dd> 
<dt><b>&lt;remote address&gt;</b></dt> 
<dd>Bluetooth address of device to block</dd> 
<dt><b>Example Block device using default address type</b></dt> 
<dd> <pre><b>&gt; block 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Block another device</b></dt> 
<dd> <pre><b>&gt; block AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Block device with public address</b></dt> 
<dd> <pre><b>&gt; block -t public 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Block device with random address</b></dt> 
<dd> <pre><b>&gt; block -t random AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Block LE device with public address</b></dt> 
<dd> <pre><b>&gt; block -t le_public 11:22:33:44:55:66</b></pre>  </dd> 
<dt><b>Example Block LE device with random address</b></dt> 
<dd> <pre><b>&gt; block -t le_random CC:DD:EE:FF:00:11</b></pre>  </dd>
</dl><h3>unblock</h3>
<p>Unblock Device</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; unblock [-t type] &lt;remote address&gt;</b></dd> 
<dt><b>[-t type]</b></dt> 
<dd>Address type (public, random, le_public, le_random)</dd> 
<dt><b>&lt;remote address&gt;</b></dt> 
<dd>Bluetooth address of device to unblock</dd> 
<dt><b>Example Unblock device using default address type</b></dt> 
<dd> <pre><b>&gt; unblock 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Unblock another device</b></dt> 
<dd> <pre><b>&gt; unblock AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Unblock device with public address</b></dt> 
<dd> <pre><b>&gt; unblock -t public 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Unblock device with random address</b></dt> 
<dd> <pre><b>&gt; unblock -t random AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Unblock LE device with public address</b></dt> 
<dd> <pre><b>&gt; unblock -t le_public 11:22:33:44:55:66</b></pre>  </dd> 
<dt><b>Example Unblock LE device with random address</b></dt> 
<dd> <pre><b>&gt; unblock -t le_random CC:DD:EE:FF:00:11</b></pre>  </dd>
</dl><h3>add-uuid</h3>
<p>Add UUID</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; add-uuid &lt;UUID&gt; &lt;service class hint&gt;</b></dd> 
<dt><b>&lt;UUID&gt;</b></dt> 
<dd>Service UUID (16-bit, 32-bit, or 128-bit format)</dd> 
<dt><b>&lt;service class hint&gt;</b></dt> 
<dd>Service class hint bitmask (hexadecimal)</dd> 
<dt><b>Example Add Serial Port Profile with object transfer hint</b></dt> 
<dd> <pre><b>&gt; add-uuid 0x1101 0x100000</b></pre>  </dd> 
<dt><b>Example Add A2DP with audio hint</b></dt> 
<dd> <pre><b>&gt; add-uuid 0x110E 0x200000</b></pre>  </dd> 
<dt><b>Example Add HFP with audio hint</b></dt> 
<dd> <pre><b>&gt; add-uuid 0x111E 0x200000</b></pre>  </dd> 
<dt><b>Example Add custom service UUID with no hint</b></dt> 
<dd> <pre><b>&gt; add-uuid 12345678-1234-5678-9abc-123456789abc 0x000000</b></pre>  </dd> 
<dt><b>Example Add custom UUID with object transfer hint</b></dt> 
<dd> <pre><b>&gt; add-uuid ABCD1234-ABCD-1234-ABCD-123456789ABC 0x100000</b></pre>  </dd> 
<dt><b>Example Add Generic Access with no specific hint</b></dt> 
<dd> <pre><b>&gt; add-uuid 0x1800 0x000000</b></pre>  </dd> 
<dt><b>Example Add Battery Service with no hint</b></dt> 
<dd> <pre><b>&gt; add-uuid 0x180F 0x000000</b></pre>  </dd>
</dl><h3>rm-uuid</h3>
<p>Remove UUID</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; rm-uuid &lt;UUID&gt;</b></dd> 
<dt><b>&lt;UUID&gt;</b></dt> 
<dd>Service UUID to remove (16-bit, 32-bit, or 128-bit format)</dd> 
<dt><b>Example Remove Serial Port Profile UUID</b></dt> 
<dd> <pre><b>&gt; rm-uuid 0x1101</b></pre>  </dd> 
<dt><b>Example Remove A2DP UUID</b></dt> 
<dd> <pre><b>&gt; rm-uuid 0x110E</b></pre>  </dd> 
<dt><b>Example Remove custom service UUID</b></dt> 
<dd> <pre><b>&gt; rm-uuid 12345678-1234-5678-9abc-123456789abc</b></pre>  </dd>
</dl><h3>clr-uuids</h3>
<p>Clear UUIDs</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; clr-uuids</b></dd> 
<dt><b>Example Clear all registered UUIDs</b></dt> 
<dd> <pre><b>&gt; clr-uuids</b></pre>  </dd>
</dl><h3>local-oob</h3>
<p>Local OOB data</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; local-oob</b></dd> 
<dt><b>Example Generate and display local OOB authentication data</b></dt> 
<dd> <pre><b>&gt; local-oob</b></pre>  </dd>
</dl><h3>remote-oob</h3>
<p>Remote OOB data</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; remote-oob [-t &lt;addr_type&gt;] [-r &lt;rand192&gt;] [-h &lt;hash192&gt;]</b> <b>[-R &lt;rand256&gt;] [-H &lt;hash256&gt;] &lt;addr&gt;</b></dd> 
<dt><b>[-t &lt;addr_type&gt;]</b></dt> 
<dd>Address type (public, random, le_public, le_random)</dd> 
<dt><b>[-r &lt;rand192&gt;]</b></dt> 
<dd>P-192 random value (32 hexadecimal characters)</dd> 
<dt><b>[-h &lt;hash192&gt;]</b></dt> 
<dd>P-192 hash value (32 hexadecimal characters)</dd> 
<dt><b>[-R &lt;rand256&gt;]</b></dt> 
<dd>P-256 random value (64 hexadecimal characters)</dd> 
<dt><b>[-H &lt;hash256&gt;]</b></dt> 
<dd>P-256 hash value (64 hexadecimal characters)</dd> 
<dt><b>&lt;addr&gt;</b></dt> 
<dd>Remote device Bluetooth address</dd> 
<dt><b>Example Set remote OOB data for device (minimal)</b></dt> 
<dd> <pre><b>&gt; remote-oob 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Set P-192 random and hash values</b></dt> 
<dd> <pre><b>&gt; remote-oob -r 0123456789abcdef0123456789abcdef -h fedcba9876543210fedcba9876543210 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Set P-256 random and hash values</b></dt> 
<dd> <pre><b>&gt; remote-oob -R 0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef -H fedcba9876543210fedcba9876543210fedcba9876543210fedcba9876543210 AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Set OOB data for LE public address device</b></dt> 
<dd> <pre><b>&gt; remote-oob -t le_public 11:22:33:44:55:66</b></pre>  </dd> 
<dt><b>Example Set OOB data for LE random address device</b></dt> 
<dd> <pre><b>&gt; remote-oob -t le_random CC:DD:EE:FF:00:11</b></pre>  </dd> 
<dt><b>Example Set complete OOB data with both P-192 and P-256 values</b></dt> 
<dd> <pre><b>&gt; remote-oob -t public -r 0123456789abcdef0123456789abcdef -h fedcba9876543210fedcba9876543210 -R 0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef -H fedcba9876543210fedcba9876543210fedcba9876543210fedcba9876543210 00:11:22:33:44:55</b></pre>  </dd>
</dl><h3>did</h3>
<p>Set Device ID</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; did &lt;source&gt;:&lt;vendor&gt;:&lt;product&gt;:&lt;version&gt;</b></dd> 
<dt><b>&lt;source&gt;:&lt;vendor&gt;:&lt;product&gt;:&lt;version&gt;</b></dt> 
<dd>Device ID in format source:vendor:product:version (all hexadecimal)</dd> 
<dt><b>Example Set USB source with Linux Foundation vendor ID</b></dt> 
<dd> <pre><b>&gt; did 0x0002:0x1D6B:0x0001:0x0100</b></pre>  </dd> 
<dt><b>Example Set USB device with Cypress vendor ID</b></dt> 
<dd> <pre><b>&gt; did 0x0002:0x04B4:0x1234:0x0200</b></pre>  </dd> 
<dt><b>Example Set Bluetooth SIG source with Broadcom vendor</b></dt> 
<dd> <pre><b>&gt; did 0x0001:0x000F:0x0001:0x0100</b></pre>  </dd> 
<dt><b>Example Set Bluetooth SIG source with Apple vendor</b></dt> 
<dd> <pre><b>&gt; did 0x0001:0x004C:0x0001:0x0100</b></pre>  </dd> 
<dt><b>Example Set custom USB device ID</b></dt> 
<dd> <pre><b>&gt; did 0x0002:0xFFFF:0x1234:0x5678</b></pre>  </dd> 
<dt><b>Example Set Qualcomm Bluetooth device</b></dt> 
<dd> <pre><b>&gt; did 0x0001:0x05F1:0xABCD:0x0001</b></pre>  </dd>
</dl><h3>static-addr</h3>
<p>Set static address</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; static-addr &lt;address&gt;</b></dd> 
<dt><b>&lt;address&gt;</b></dt> 
<dd>Static random Bluetooth address (must have bits 47-46 set to 11)</dd> 
<dt><b>Example Set static random address (bit 47=1, bit 46=1)</b></dt> 
<dd> <pre><b>&gt; static-addr C0:00:00:00:00:01</b></pre>  </dd> 
<dt><b>Example Set another static random address</b></dt> 
<dd> <pre><b>&gt; static-addr D0:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Set different static address</b></dt> 
<dd> <pre><b>&gt; static-addr E0:AA:BB:CC:DD:EE</b></pre>  </dd>
</dl><h3>public-addr</h3>
<p>Set public address</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; public-addr &lt;address&gt;</b></dd> 
<dt><b>&lt;address&gt;</b></dt> 
<dd>Public Bluetooth address to set for the controller</dd> 
<dt><b>Example Set public Bluetooth address</b></dt> 
<dd> <pre><b>&gt; public-addr 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Set different public address</b></dt> 
<dd> <pre><b>&gt; public-addr AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Set custom public address</b></dt> 
<dd> <pre><b>&gt; public-addr 12:34:56:78:9A:BC</b></pre>  </dd>
</dl><h3>ext-config</h3>
<p>External configuration</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; ext-config &lt;on/off&gt;</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>External configuration - &quot;on&quot; to enable external config, &quot;off&quot; to disable</dd> 
<dt><b>Example Enable external configuration</b></dt> 
<dd> <pre><b>&gt; ext-config on</b></pre>  </dd> 
<dt><b>Example Disable external configuration</b></dt> 
<dd> <pre><b>&gt; ext-config off</b></pre>  </dd>
</dl><h3>debug-keys</h3>
<p>Toggle debug keys</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; debug-keys &lt;on/off&gt;</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Debug keys support - &quot;on&quot; to enable debug keys, &quot;off&quot; to disable</dd> 
<dt><b>Example Enable debug key support</b></dt> 
<dd> <pre><b>&gt; debug-keys on</b></pre>  </dd> 
<dt><b>Example Disable debug key support</b></dt> 
<dd> <pre><b>&gt; debug-keys off</b></pre>  </dd>
</dl><h3>conn-info</h3>
<p>Get connection information</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; conn-info [-t type] &lt;remote address&gt;</b></dd> 
<dt><b>[-t type]</b></dt> 
<dd>Address type (public, random, le_public, le_random)</dd> 
<dt><b>&lt;remote address&gt;</b></dt> 
<dd>Bluetooth address of connected device</dd> 
<dt><b>Example Get connection information for device</b></dt> 
<dd> <pre><b>&gt; conn-info 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Get info for another device</b></dt> 
<dd> <pre><b>&gt; conn-info AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Get info for public address device</b></dt> 
<dd> <pre><b>&gt; conn-info -t public 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Get info for LE public address device</b></dt> 
<dd> <pre><b>&gt; conn-info -t le_public 11:22:33:44:55:66</b></pre>  </dd> 
<dt><b>Example Get info for LE random address device</b></dt> 
<dd> <pre><b>&gt; conn-info -t le_random CC:DD:EE:FF:00:11</b></pre>  </dd>
</dl><h3>io-cap</h3>
<p>Set IO Capability</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; io-cap &lt;cap&gt;</b></dd> 
<dt><b>&lt;cap&gt;</b></dt> 
<dd>IO capability (DisplayOnly, DisplayYesNo, KeyboardOnly, NoInputNoOutput, KeyboardDisplay)</dd> 
<dt><b>Example Set IO capability to display only</b></dt> 
<dd> <pre><b>&gt; io-cap DisplayOnly</b></pre>  </dd> 
<dt><b>Example Set IO capability to display with yes/no</b></dt> 
<dd> <pre><b>&gt; io-cap DisplayYesNo</b></pre>  </dd> 
<dt><b>Example Set IO capability to keyboard only</b></dt> 
<dd> <pre><b>&gt; io-cap KeyboardOnly</b></pre>  </dd> 
<dt><b>Example Set IO capability to no input/output</b></dt> 
<dd> <pre><b>&gt; io-cap NoInputNoOutput</b></pre>  </dd> 
<dt><b>Example Set IO capability to keyboard and display</b></dt> 
<dd> <pre><b>&gt; io-cap KeyboardDisplay</b></pre>  </dd>
</dl><h3>scan-params</h3>
<p>Set Scan Parameters</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; scan-params &lt;interval&gt; &lt;window&gt;</b></dd> 
<dt><b>&lt;interval&gt;</b></dt> 
<dd>Scan interval in hexadecimal (0x0004 to 0x4000, units of 0.625ms)</dd> 
<dt><b>&lt;window&gt;</b></dt> 
<dd>Scan window in hexadecimal (0x0004 to 0x4000, units of 0.625ms)</dd> 
<dt><b>Example Set fast scan (16ms interval, 16ms window)</b></dt> 
<dd> <pre><b>&gt; scan-params 0x0010 0x0010</b></pre>  </dd> 
<dt><b>Example Set moderate fast scan (32ms interval, 32ms window)</b></dt> 
<dd> <pre><b>&gt; scan-params 0x0020 0x0020</b></pre>  </dd> 
<dt><b>Example Set balanced scan (96ms interval, 48ms window)</b></dt> 
<dd> <pre><b>&gt; scan-params 0x0060 0x0030</b></pre>  </dd> 
<dt><b>Example Set slow scan (256ms interval, 80ms window)</b></dt> 
<dd> <pre><b>&gt; scan-params 0x0100 0x0050</b></pre>  </dd> 
<dt><b>Example Set background scan (2.56s interval, 18ms window)</b></dt> 
<dd> <pre><b>&gt; scan-params 0x0800 0x0012</b></pre>  </dd> 
<dt><b>Example Set very slow background scan</b></dt> 
<dd> <pre><b>&gt; scan-params 0x1000 0x0020</b></pre>  </dd>
</dl><h3>get-clock</h3>
<p>Get Clock Information</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; get-clock [address]</b></dd> 
<dt><b>[address]</b></dt> 
<dd>Optional remote device Bluetooth address (omit for local clock)</dd> 
<dt><b>Example Get local Bluetooth clock information</b></dt> 
<dd> <pre><b>&gt; get-clock</b></pre>  </dd> 
<dt><b>Example Get clock information for remote device</b></dt> 
<dd> <pre><b>&gt; get-clock 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Get clock for another remote device</b></dt> 
<dd> <pre><b>&gt; get-clock AA:BB:CC:DD:EE:FF</b></pre>  </dd>
</dl><h3>add-device</h3>
<p>Add Device</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; add-device [-a action] [-t type] &lt;address&gt;</b></dd> 
<dt><b>[-a action]</b></dt> 
<dd>Device action (auto, allow, deny) - &quot;auto&quot; for auto-connect, &quot;allow&quot; for allow-only, &quot;deny&quot; to block</dd> 
<dt><b>[-t type]</b></dt> 
<dd>Address type (public, random, le_public, le_random)</dd> 
<dt><b>&lt;address&gt;</b></dt> 
<dd>Bluetooth address of device to add</dd> 
<dt><b>Example Add device with auto-connect action and default type</b></dt> 
<dd> <pre><b>&gt; add-device 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Add another device with defaults</b></dt> 
<dd> <pre><b>&gt; add-device AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Add device with auto-connect action</b></dt> 
<dd> <pre><b>&gt; add-device -a auto 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Add device with allow-only action (no auto-connect)</b></dt> 
<dd> <pre><b>&gt; add-device -a allow 11:22:33:44:55:66</b></pre>  </dd> 
<dt><b>Example Add device with deny action (blocked)</b></dt> 
<dd> <pre><b>&gt; add-device -a deny CC:DD:EE:FF:00:11</b></pre>  </dd> 
<dt><b>Example Add device with public address type</b></dt> 
<dd> <pre><b>&gt; add-device -t public 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Add device with random address type</b></dt> 
<dd> <pre><b>&gt; add-device -t random AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Add LE device with public address</b></dt> 
<dd> <pre><b>&gt; add-device -t le_public 11:22:33:44:55:66</b></pre>  </dd> 
<dt><b>Example Add LE device with random address</b></dt> 
<dd> <pre><b>&gt; add-device -t le_random CC:DD:EE:FF:00:11</b></pre>  </dd> 
<dt><b>Example Add LE public device with auto-connect</b></dt> 
<dd> <pre><b>&gt; add-device -a auto -t le_public 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Add random address device with allow action</b></dt> 
<dd> <pre><b>&gt; add-device -a allow -t random AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Add LE random device with deny action</b></dt> 
<dd> <pre><b>&gt; add-device -a deny -t le_random CC:DD:EE:FF:00:11</b></pre>  </dd>
</dl><h3>del-device</h3>
<p>Remove Device</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; del-device [-t type] &lt;address&gt;</b></dd> 
<dt><b>[-t type]</b></dt> 
<dd>Address type (public, random, le_public, le_random)</dd> 
<dt><b>&lt;address&gt;</b></dt> 
<dd>Bluetooth address of device to remove</dd> 
<dt><b>Example Remove device using default address type</b></dt> 
<dd> <pre><b>&gt; del-device 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Remove another device</b></dt> 
<dd> <pre><b>&gt; del-device AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Remove device with public address type</b></dt> 
<dd> <pre><b>&gt; del-device -t public 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Remove device with random address type</b></dt> 
<dd> <pre><b>&gt; del-device -t random AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Remove LE device with public address</b></dt> 
<dd> <pre><b>&gt; del-device -t le_public 11:22:33:44:55:66</b></pre>  </dd> 
<dt><b>Example Remove LE device with random address</b></dt> 
<dd> <pre><b>&gt; del-device -t le_random CC:DD:EE:FF:00:11</b></pre>  </dd>
</dl><h3>clr-devices</h3>
<p>Clear Devices</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; clr-devices</b></dd> 
<dt><b>Example Clear all devices from the device list</b></dt> 
<dd> <pre><b>&gt; clr-devices</b></pre>  </dd>
</dl><h3>bredr-oob</h3>
<p>Local OOB data (BR/EDR)</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; bredr-oob</b></dd> 
<dt><b>Example Generate and display local BR/EDR OOB authentication data</b></dt> 
<dd> <pre><b>&gt; bredr-oob</b></pre>  </dd>
</dl><h3>le-oob</h3>
<p>Local OOB data (LE)</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; le-oob</b></dd> 
<dt><b>Example Generate and display local LE OOB authentication data</b></dt> 
<dd> <pre><b>&gt; le-oob</b></pre>  </dd>
</dl><h3>advinfo</h3>
<p>Show advertising features</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; advinfo</b></dd> 
<dt><b>Example Display advertising capabilities and supported features</b></dt> 
<dd> <pre><b>&gt; advinfo</b></pre>  </dd>
</dl><h3>advsize</h3>
<p>Show advertising size info</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; advsize [options] &lt;instance_id&gt;</b></dd> 
<dt><b>[options]</b></dt> 
<dd>Advertising options flags</dd> 
<dt><b>&lt;instance_id&gt;</b></dt> 
<dd>Advertising instance identifier (0-based)</dd> 
<dt><b>Example Show advertising data size information for instance 0</b></dt> 
<dd> <pre><b>&gt; advsize 0</b></pre>  </dd> 
<dt><b>Example Show size information for advertising instance 1</b></dt> 
<dd> <pre><b>&gt; advsize 1</b></pre>  </dd> 
<dt><b>Example Show size information for advertising instance 5</b></dt> 
<dd> <pre><b>&gt; advsize 5</b></pre>  </dd>
</dl><h3>add-adv</h3>
<p>Add advertising instance</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; add-adv [options] &lt;instance_id&gt;</b></dd> 
<dt><b>[options]</b></dt> 
<dd>Advertising options (-c connectable, -s scannable, -g general discoverable, -l limited discoverable, -m managed flags, -p TX power)</dd> 
<dt><b>&lt;instance_id&gt;</b></dt> 
<dd>Advertising instance identifier (0-based)</dd> 
<dt><b>Example Add advertising instance 0 with default settings</b></dt> 
<dd> <pre><b>&gt; add-adv 0</b></pre>  </dd> 
<dt><b>Example Add advertising instance 1</b></dt> 
<dd> <pre><b>&gt; add-adv 1</b></pre>  </dd> 
<dt><b>Example Add advertising instance 5</b></dt> 
<dd> <pre><b>&gt; add-adv 5</b></pre>  </dd> 
<dt><b>Example Add connectable advertising instance 0</b></dt> 
<dd> <pre><b>&gt; add-adv -c 0</b></pre>  </dd> 
<dt><b>Example Add scannable advertising instance 1</b></dt> 
<dd> <pre><b>&gt; add-adv -s 1</b></pre>  </dd> 
<dt><b>Example Add general discoverable advertising instance 2</b></dt> 
<dd> <pre><b>&gt; add-adv -g 2</b></pre>  </dd> 
<dt><b>Example Add limited discoverable advertising instance 3</b></dt> 
<dd> <pre><b>&gt; add-adv -l 3</b></pre>  </dd> 
<dt><b>Example Add managed flags advertising instance 4</b></dt> 
<dd> <pre><b>&gt; add-adv -m 4</b></pre>  </dd> 
<dt><b>Example Add TX power advertising instance 5</b></dt> 
<dd> <pre><b>&gt; add-adv -p 5</b></pre>  </dd> 
<dt><b>Example Add connectable and scannable advertising instance</b></dt> 
<dd> <pre><b>&gt; add-adv -c -s 0</b></pre>  </dd> 
<dt><b>Example Add general discoverable with TX power</b></dt> 
<dd> <pre><b>&gt; add-adv -g -p 1</b></pre>  </dd> 
<dt><b>Example Add connectable, general discoverable, and scannable</b></dt> 
<dd> <pre><b>&gt; add-adv -c -g -s 2</b></pre>  </dd>
</dl><h3>rm-adv</h3>
<p>Remove advertising instance</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; rm-adv &lt;instance_id&gt;</b></dd> 
<dt><b>&lt;instance_id&gt;</b></dt> 
<dd>Advertising instance identifier (0-based) to remove</dd> 
<dt><b>Example Remove advertising instance 0</b></dt> 
<dd> <pre><b>&gt; rm-adv 0</b></pre>  </dd> 
<dt><b>Example Remove advertising instance 1</b></dt> 
<dd> <pre><b>&gt; rm-adv 1</b></pre>  </dd> 
<dt><b>Example Remove advertising instance 5</b></dt> 
<dd> <pre><b>&gt; rm-adv 5</b></pre>  </dd>
</dl><h3>clr-adv</h3>
<p>Clear advertising instances</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; clr-adv</b></dd> 
<dt><b>Example Clear all advertising instances</b></dt> 
<dd> <pre><b>&gt; clr-adv</b></pre>  </dd>
</dl><h3>add-ext-adv-params</h3>
<p>Add extended advertising params</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; add-ext-adv-params [options] &lt;instance_id&gt;</b></dd> 
<dt><b>[options]</b></dt> 
<dd>Extended advertising options (-c connectable, -s scannable, -d directed, -h high duty cycle, -l legacy PDU, -a anonymous, -i include TX power)</dd> 
<dt><b>&lt;instance_id&gt;</b></dt> 
<dd>Extended advertising instance identifier (0-based)</dd> 
<dt><b>Example Add extended advertising parameters for instance 0</b></dt> 
<dd> <pre><b>&gt; add-ext-adv-params 0</b></pre>  </dd> 
<dt><b>Example Add extended advertising parameters for instance 1</b></dt> 
<dd> <pre><b>&gt; add-ext-adv-params 1</b></pre>  </dd> 
<dt><b>Example Add connectable extended advertising for instance 0</b></dt> 
<dd> <pre><b>&gt; add-ext-adv-params -c 0</b></pre>  </dd> 
<dt><b>Example Add scannable extended advertising for instance 1</b></dt> 
<dd> <pre><b>&gt; add-ext-adv-params -s 1</b></pre>  </dd> 
<dt><b>Example Add directed extended advertising for instance 2</b></dt> 
<dd> <pre><b>&gt; add-ext-adv-params -d 2</b></pre>  </dd> 
<dt><b>Example Add high duty cycle extended advertising for instance 3</b></dt> 
<dd> <pre><b>&gt; add-ext-adv-params -h 3</b></pre>  </dd> 
<dt><b>Example Add legacy PDU extended advertising for instance 4</b></dt> 
<dd> <pre><b>&gt; add-ext-adv-params -l 4</b></pre>  </dd> 
<dt><b>Example Add anonymous extended advertising for instance 5</b></dt> 
<dd> <pre><b>&gt; add-ext-adv-params -a 5</b></pre>  </dd> 
<dt><b>Example Add include TX power extended advertising for instance 6</b></dt> 
<dd> <pre><b>&gt; add-ext-adv-params -i 6</b></pre>  </dd> 
<dt><b>Example Add connectable and scannable extended advertising</b></dt> 
<dd> <pre><b>&gt; add-ext-adv-params -c -s 0</b></pre>  </dd> 
<dt><b>Example Add connectable extended advertising with TX power</b></dt> 
<dd> <pre><b>&gt; add-ext-adv-params -c -i 1</b></pre>  </dd> 
<dt><b>Example Add scannable legacy PDU extended advertising</b></dt> 
<dd> <pre><b>&gt; add-ext-adv-params -s -l 2</b></pre>  </dd>
</dl><h3>add-ext-adv-data</h3>
<p>Add extended advertising data</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; add-ext-adv-data [options] &lt;instance_id&gt;</b></dd> 
<dt><b>[options]</b></dt> 
<dd>Data options (-s for scan response data, -c for complete data)</dd> 
<dt><b>&lt;instance_id&gt;</b></dt> 
<dd>Extended advertising instance identifier (0-based)</dd> 
<dt><b>Example Add advertising data to extended instance 0</b></dt> 
<dd> <pre><b>&gt; add-ext-adv-data 0</b></pre>  </dd> 
<dt><b>Example Add advertising data to extended instance 1</b></dt> 
<dd> <pre><b>&gt; add-ext-adv-data 1</b></pre>  </dd> 
<dt><b>Example Add scan response data to extended instance 0</b></dt> 
<dd> <pre><b>&gt; add-ext-adv-data -s 0</b></pre>  </dd> 
<dt><b>Example Add scan response data to extended instance 1</b></dt> 
<dd> <pre><b>&gt; add-ext-adv-data -s 1</b></pre>  </dd> 
<dt><b>Example Add complete advertising data to instance 0</b></dt> 
<dd> <pre><b>&gt; add-ext-adv-data -c 0</b></pre>  </dd> 
<dt><b>Example Add complete scan response data to instance 1</b></dt> 
<dd> <pre><b>&gt; add-ext-adv-data -c -s 1</b></pre>  </dd>
</dl><h3>appearance</h3>
<p>Set appearance</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; appearance &lt;appearance&gt;</b></dd> 
<dt><b>&lt;appearance&gt;</b></dt> 
<dd>Appearance value (16-bit integer) representing device type</dd> 
<dt><b>Example Set appearance to Unknown</b></dt> 
<dd> <pre><b>&gt; appearance 0</b></pre>  </dd> 
<dt><b>Example Set appearance to Generic Phone</b></dt> 
<dd> <pre><b>&gt; appearance 64</b></pre>  </dd> 
<dt><b>Example Set appearance to Generic Computer</b></dt> 
<dd> <pre><b>&gt; appearance 128</b></pre>  </dd> 
<dt><b>Example Set appearance to Generic Audio/Video device</b></dt> 
<dd> <pre><b>&gt; appearance 832</b></pre>  </dd> 
<dt><b>Example Set appearance to Speaker</b></dt> 
<dd> <pre><b>&gt; appearance 833</b></pre>  </dd> 
<dt><b>Example Set appearance to Microphone</b></dt> 
<dd> <pre><b>&gt; appearance 834</b></pre>  </dd> 
<dt><b>Example Set appearance to Headset</b></dt> 
<dd> <pre><b>&gt; appearance 835</b></pre>  </dd> 
<dt><b>Example Set appearance to Headphones</b></dt> 
<dd> <pre><b>&gt; appearance 836</b></pre>  </dd> 
<dt><b>Example Set appearance to Generic HID</b></dt> 
<dd> <pre><b>&gt; appearance 960</b></pre>  </dd> 
<dt><b>Example Set appearance to Keyboard</b></dt> 
<dd> <pre><b>&gt; appearance 961</b></pre>  </dd> 
<dt><b>Example Set appearance to Mouse</b></dt> 
<dd> <pre><b>&gt; appearance 962</b></pre>  </dd> 
<dt><b>Example Set appearance to Joystick</b></dt> 
<dd> <pre><b>&gt; appearance 963</b></pre>  </dd> 
<dt><b>Example Set appearance to Generic Health Sensor</b></dt> 
<dd> <pre><b>&gt; appearance 1344</b></pre>  </dd> 
<dt><b>Example Set appearance to Heart Rate Sensor</b></dt> 
<dd> <pre><b>&gt; appearance 1345</b></pre>  </dd> 
<dt><b>Example Set appearance to Blood Pressure Monitor</b></dt> 
<dd> <pre><b>&gt; appearance 1346</b></pre>  </dd> 
<dt><b>Example Set appearance to Generic Sports and Fitness</b></dt> 
<dd> <pre><b>&gt; appearance 1472</b></pre>  </dd> 
<dt><b>Example Set appearance to Location Display</b></dt> 
<dd> <pre><b>&gt; appearance 1473</b></pre>  </dd> 
<dt><b>Example Set appearance to Location Navigation Display</b></dt> 
<dd> <pre><b>&gt; appearance 1474</b></pre>  </dd>
</dl><h3>phy</h3>
<p>Get/Set PHY Configuration</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; phy [LE1MTX] [LE1MRX] [LE2MTX] [LE2MRX] [LECODEDTX] [LECODEDRX]</b> <b>[BR1M1SLOT] [BR1M3SLOT] [BR1M5SLOT][EDR2M1SLOT] [EDR2M3SLOT]</b> <b>[EDR2M5SLOT][EDR3M1SLOT] [EDR3M3SLOT] [EDR3M5SLOT]</b></dd> 
<dt><b>[PHY flags]</b></dt> 
<dd>PHY configuration flags to enable (LE1MTX, LE1MRX, LE2MTX, LE2MRX, LECODEDTX, LECODEDRX, BR1M1SLOT, etc.)</dd> 
<dt><b>Example Display current PHY configuration</b></dt> 
<dd> <pre><b>&gt; phy</b></pre>  </dd> 
<dt><b>Example Enable LE 1M TX PHY</b></dt> 
<dd> <pre><b>&gt; phy LE1MTX</b></pre>  </dd> 
<dt><b>Example Enable LE 1M RX PHY</b></dt> 
<dd> <pre><b>&gt; phy LE1MRX</b></pre>  </dd> 
<dt><b>Example Enable LE 2M TX PHY</b></dt> 
<dd> <pre><b>&gt; phy LE2MTX</b></pre>  </dd> 
<dt><b>Example Enable LE 2M RX PHY</b></dt> 
<dd> <pre><b>&gt; phy LE2MRX</b></pre>  </dd> 
<dt><b>Example Enable LE Coded TX PHY</b></dt> 
<dd> <pre><b>&gt; phy LECODEDTX</b></pre>  </dd> 
<dt><b>Example Enable LE Coded RX PHY</b></dt> 
<dd> <pre><b>&gt; phy LECODEDRX</b></pre>  </dd> 
<dt><b>Example Enable BR 1M 1-slot packets</b></dt> 
<dd> <pre><b>&gt; phy BR1M1SLOT</b></pre>  </dd> 
<dt><b>Example Enable BR 1M 3-slot packets</b></dt> 
<dd> <pre><b>&gt; phy BR1M3SLOT</b></pre>  </dd> 
<dt><b>Example Enable BR 1M 5-slot packets</b></dt> 
<dd> <pre><b>&gt; phy BR1M5SLOT</b></pre>  </dd> 
<dt><b>Example Enable EDR 2M 1-slot packets</b></dt> 
<dd> <pre><b>&gt; phy EDR2M1SLOT</b></pre>  </dd> 
<dt><b>Example Enable EDR 2M 3-slot packets</b></dt> 
<dd> <pre><b>&gt; phy EDR2M3SLOT</b></pre>  </dd> 
<dt><b>Example Enable EDR 2M 5-slot packets</b></dt> 
<dd> <pre><b>&gt; phy EDR2M5SLOT</b></pre>  </dd> 
<dt><b>Example Enable EDR 3M 1-slot packets</b></dt> 
<dd> <pre><b>&gt; phy EDR3M1SLOT</b></pre>  </dd> 
<dt><b>Example Enable EDR 3M 3-slot packets</b></dt> 
<dd> <pre><b>&gt; phy EDR3M3SLOT</b></pre>  </dd> 
<dt><b>Example Enable EDR 3M 5-slot packets</b></dt> 
<dd> <pre><b>&gt; phy EDR3M5SLOT</b></pre>  </dd> 
<dt><b>Example Enable LE 1M TX and RX PHYs</b></dt> 
<dd> <pre><b>&gt; phy LE1MTX LE1MRX</b></pre>  </dd> 
<dt><b>Example Enable LE 1M and 2M TX/RX PHYs</b></dt> 
<dd> <pre><b>&gt; phy LE1MTX LE1MRX LE2MTX LE2MRX</b></pre>  </dd> 
<dt><b>Example Enable 1-slot packets for all BR/EDR PHYs</b></dt> 
<dd> <pre><b>&gt; phy BR1M1SLOT EDR2M1SLOT EDR3M1SLOT</b></pre>  </dd>
</dl><h3>wbs</h3>
<p>Toggle Wideband-Speech support</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; wbs &lt;on/off&gt;</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Wideband Speech support - &quot;on&quot; to enable for audio profiles, &quot;off&quot; to disable</dd> 
<dt><b>Example Enable Wideband Speech support for audio profiles</b></dt> 
<dd> <pre><b>&gt; wbs on</b></pre>  </dd> 
<dt><b>Example Disable Wideband Speech support</b></dt> 
<dd> <pre><b>&gt; wbs off</b></pre>  </dd>
</dl><h3>secinfo</h3>
<p>Show security information</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; secinfo</b></dd> 
<dt><b>Example Display security features and capabilities</b></dt> 
<dd> <pre><b>&gt; secinfo</b></pre>  </dd>
</dl><h3>expinfo</h3>
<p>Show experimental features</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; expinfo</b></dd> 
<dt><b>Example Display available experimental features and their status</b></dt> 
<dd> <pre><b>&gt; expinfo</b></pre>  </dd>
</dl><h3>exp-debug</h3>
<p>Set debug feature</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; exp-debug &lt;on/off&gt;</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Experimental debug features - &quot;on&quot; to enable, &quot;off&quot; to disable</dd> 
<dt><b>Example Enable experimental debug features</b></dt> 
<dd> <pre><b>&gt; exp-debug on</b></pre>  </dd> 
<dt><b>Example Disable experimental debug features</b></dt> 
<dd> <pre><b>&gt; exp-debug off</b></pre>  </dd>
</dl><h3>exp-privacy</h3>
<p>Set LL privacy feature</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; exp-privacy &lt;on/off&gt;</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Experimental Link Layer privacy - &quot;on&quot; to enable LL privacy features, &quot;off&quot; to disable</dd> 
<dt><b>Example Enable experimental Link Layer privacy features</b></dt> 
<dd> <pre><b>&gt; exp-privacy on</b></pre>  </dd> 
<dt><b>Example Disable experimental Link Layer privacy features</b></dt> 
<dd> <pre><b>&gt; exp-privacy off</b></pre>  </dd>
</dl><h3>exp-quality</h3>
<p>Set bluetooth quality report feature</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; exp-quality &lt;on/off&gt;</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Experimental quality reporting - &quot;on&quot; to enable Bluetooth quality reports, &quot;off&quot; to disable</dd> 
<dt><b>Example Enable experimental Bluetooth quality reporting</b></dt> 
<dd> <pre><b>&gt; exp-quality on</b></pre>  </dd> 
<dt><b>Example Disable experimental Bluetooth quality reporting</b></dt> 
<dd> <pre><b>&gt; exp-quality off</b></pre>  </dd>
</dl><h3>exp-offload</h3>
<p>Toggle codec support</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; exp-offload &lt;on/off&gt;</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Experimental codec offload - &quot;on&quot; to enable codec offload support, &quot;off&quot; to disable</dd> 
<dt><b>Example Enable experimental codec offload support</b></dt> 
<dd> <pre><b>&gt; exp-offload on</b></pre>  </dd> 
<dt><b>Example Disable experimental codec offload support</b></dt> 
<dd> <pre><b>&gt; exp-offload off</b></pre>  </dd>
</dl><h3>exp-iso</h3>
<p>Toggle ISO Socket support</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; exp-iso &lt;on/off&gt;</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Experimental ISO Socket support - &quot;on&quot; to enable ISO Socket support, &quot;off&quot; to disable</dd> 
<dt><b>Example Enable experimental ISO Socket support</b></dt> 
<dd> <pre><b>&gt; exp-offload on</b></pre>  </dd> 
<dt><b>Example Disable experimental ISO Socket support</b></dt> 
<dd> <pre><b>&gt; exp-offload off</b></pre>  </dd>
</dl><h3>read-sysconfig</h3>
<p>Read System Configuration</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; read-sysconfig</b></dd> 
<dt><b>Example Read current system configuration parameters</b></dt> 
<dd> <pre><b>&gt; read-sysconfig</b></pre>  </dd>
</dl><h3>set-sysconfig</h3>
<p>Set System Configuration</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; set-sysconfig &lt;-v|-h&gt; [options...]</b></dd> 
<dt><b>&lt;-v|-h&gt;</b></dt> 
<dd>Verbose output or help flag</dd> 
<dt><b>[options...]</b></dt> 
<dd>System configuration options (--br-page-scan-type, --br-page-scan-interval, etc.)</dd> 
<dt><b>Example Show help for system configuration options</b></dt> 
<dd> <pre><b>&gt; set-sysconfig -h</b></pre>  </dd> 
<dt><b>Example Set system configuration with verbose output</b></dt> 
<dd> <pre><b>&gt; set-sysconfig -v</b></pre>  </dd> 
<dt><b>Example Set BR/EDR page scan type with verbose output</b></dt> 
<dd> <pre><b>&gt; set-sysconfig -v --br-page-scan-type=0</b></pre>  </dd> 
<dt><b>Example Set BR/EDR page scan interval</b></dt> 
<dd> <pre><b>&gt; set-sysconfig -v --br-page-scan-interval=0x800</b></pre>  </dd> 
<dt><b>Example Set BR/EDR page scan window</b></dt> 
<dd> <pre><b>&gt; set-sysconfig -v --br-page-scan-window=0x12</b></pre>  </dd> 
<dt><b>Example Set BR/EDR inquiry scan type</b></dt> 
<dd> <pre><b>&gt; set-sysconfig -v --br-inquiry-scan-type=0</b></pre>  </dd> 
<dt><b>Example Set BR/EDR link supervision timeout</b></dt> 
<dd> <pre><b>&gt; set-sysconfig -v --br-link-supervision-timeout=0x2000</b></pre>  </dd> 
<dt><b>Example Set LE minimum connection interval</b></dt> 
<dd> <pre><b>&gt; set-sysconfig -v --le-min-connection-interval=0x18</b></pre>  </dd> 
<dt><b>Example Set LE maximum connection interval</b></dt> 
<dd> <pre><b>&gt; set-sysconfig -v --le-max-connection-interval=0x28</b></pre>  </dd> 
<dt><b>Example Set multiple BR/EDR scan parameters</b></dt> 
<dd> <pre><b>&gt; set-sysconfig -v --br-page-scan-type=0 --br-page-scan-interval=0x800 --br-page-scan-window=0x12</b></pre>  </dd> 
<dt><b>Example Set multiple LE connection parameters</b></dt> 
<dd> <pre><b>&gt; set-sysconfig -v --le-min-connection-interval=0x18 --le-max-connection-interval=0x28 --le-connection-latency=0</b></pre>  </dd>
</dl><h3>get-flags</h3>
<p>Get device flags</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; get-flags [-t type] &lt;address&gt;</b></dd> 
<dt><b>[-t type]</b></dt> 
<dd>Address type (public, random, le_public, le_random)</dd> 
<dt><b>&lt;address&gt;</b></dt> 
<dd>Bluetooth address of device to query flags for</dd> 
<dt><b>Example Get device flags for device using default type</b></dt> 
<dd> <pre><b>&gt; get-flags 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Get flags for another device</b></dt> 
<dd> <pre><b>&gt; get-flags AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Get flags for public address device</b></dt> 
<dd> <pre><b>&gt; get-flags -t public 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Get flags for random address device</b></dt> 
<dd> <pre><b>&gt; get-flags -t random AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Get flags for LE public address device</b></dt> 
<dd> <pre><b>&gt; get-flags -t le_public 11:22:33:44:55:66</b></pre>  </dd> 
<dt><b>Example Get flags for LE random address device</b></dt> 
<dd> <pre><b>&gt; get-flags -t le_random CC:DD:EE:FF:00:11</b></pre>  </dd>
</dl><h3>set-flags</h3>
<p>Set device flags</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; set-flags [-f flags] [-t type] &lt;address&gt;</b></dd> 
<dt><b>[-f flags]</b></dt> 
<dd>Device flags bitmask in hexadecimal (0x01=remote wake, 0x02=privacy)</dd> 
<dt><b>[-t type]</b></dt> 
<dd>Address type (public, random, le_public, le_random)</dd> 
<dt><b>&lt;address&gt;</b></dt> 
<dd>Bluetooth address of device to set flags for</dd> 
<dt><b>Example Set default flags for device</b></dt> 
<dd> <pre><b>&gt; set-flags 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Set default flags for another device</b></dt> 
<dd> <pre><b>&gt; set-flags AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Set remote wake flag for device</b></dt> 
<dd> <pre><b>&gt; set-flags -f 0x01 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Set device privacy flag</b></dt> 
<dd> <pre><b>&gt; set-flags -f 0x02 AA:BB:CC:DD:EE:FF</b></pre>  </dd> 
<dt><b>Example Set both remote wake and privacy flags</b></dt> 
<dd> <pre><b>&gt; set-flags -f 0x03 11:22:33:44:55:66</b></pre>  </dd> 
<dt><b>Example Set remote wake for public address device</b></dt> 
<dd> <pre><b>&gt; set-flags -f 0x01 -t public 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Set privacy flag for LE public device</b></dt> 
<dd> <pre><b>&gt; set-flags -f 0x02 -t le_public 11:22:33:44:55:66</b></pre>  </dd> 
<dt><b>Example Set multiple flags for LE random device</b></dt> 
<dd> <pre><b>&gt; set-flags -f 0x03 -t le_random CC:DD:EE:FF:00:11</b></pre>  </dd> 
<dt><b>Example Clear all flags for device</b></dt> 
<dd> <pre><b>&gt; set-flags -f 0x00 00:11:22:33:44:55</b></pre>  </dd> 
<dt><b>Example Clear all flags for LE public device</b></dt> 
<dd> <pre><b>&gt; set-flags -f 0x00 -t le_public 11:22:33:44:55:66</b></pre>  </dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
