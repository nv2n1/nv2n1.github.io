---
title: "bluetoothctl-advertise(1)"
name: "bluetoothctl-advertise"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bluetoothctl-advertise/"
description: "bluetoothctl-advertise – Advertise Submenu"
---

<p>bluetoothctl-advertise - Advertise Submenu</p> <h2>SYNOPSIS</h2>
<p>bluetoothctl [--options] [advertise.commands]</p><p>This submenu configures LE advertising data and parameters using the org.bluez.LEAdvertisement(5) and org.bluez.LEAdvertisingManager(5) interfaces.</p><h2>Advertise Options Commands</h2> <h3>uuids</h3>
<p>Set/Get advertise uuids.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; uuids [uuid1 uuid2 ...]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.LEAdvertisement(5)</b> property <b>ServiceUUIDs</b></dd> 
<dt><b>[uuid1 uuid2 ...]</b></dt> 
<dd>List of UUIDs to advertise (default: none)</dd> 
<dt><b>Example Show current advertised UUIDs</b></dt> 
<dd> <pre><b>&gt; uuids</b></pre>  </dd> 
<dt><b>Example Advertise custom 16-bit service UUID</b></dt> 
<dd> <pre><b>&gt; uuids 0x1234</b></pre>  </dd> 
<dt><b>Example Advertise custom 32-bit service UUID</b></dt> 
<dd> <pre><b>&gt; uuids 0x12345678</b></pre>  </dd> 
<dt><b>Example Advertise custom 128-bit service UUID</b></dt> 
<dd> <pre><b>&gt; uuids 90f95193-35de-4306-a6e9-699328f15059</b></pre>  </dd> 
<dt><b>Example Advertise Battery and Generic Attribute services</b></dt> 
<dd> <pre><b>&gt; uuids 0x180F 0x1801</b></pre>  </dd> 
<dt><b>Example Advertise Device Information, Battery, and HID services</b></dt> 
<dd> <pre><b>&gt; uuids 0x180A 0x180F 0x1812</b></pre>  </dd> 
<dt><b>Example Advertise Generic Access service</b></dt> 
<dd> <pre><b>&gt; uuids 0x1800</b></pre>  </dd> 
<dt><b>Example Advertise Environmental Sensing service</b></dt> 
<dd> <pre><b>&gt; uuids 0x181A</b></pre>  </dd> 
<dt><b>Example Advertise Pulse Oximeter service</b></dt> 
<dd> <pre><b>&gt; uuids 0x183B</b></pre>  </dd> 
<dt><b>Example Mix short and full UUID formats</b></dt> 
<dd> <pre><b>&gt; uuids 0x180F 12345678-1234-5678-9abc-123456789abc</b></pre>  </dd>
</dl><h3>solicit</h3>
<p>Set/Get advertise solicit uuids.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; solicit [uuid1 uuid2 ...]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.LEAdvertisement(5)</b> property <b>SolicitUUIDs</b></dd> 
<dt><b>[uuid1 uuid2 ...]</b></dt> 
<dd>List of UUIDs to advertise (default: none)</dd> 
<dt><b>Example Show current solicited service UUIDs</b></dt> 
<dd> <pre><b>&gt; solicit</b></pre>  </dd> 
<dt><b>Example Solicit Generic Access service</b></dt> 
<dd> <pre><b>&gt; solicit 0x1800</b></pre>  </dd> 
<dt><b>Example Solicit Device Information service</b></dt> 
<dd> <pre><b>&gt; solicit 0x180A</b></pre>  </dd> 
<dt><b>Example Solicit User Data service</b></dt> 
<dd> <pre><b>&gt; solicit 0x181C</b></pre>  </dd> 
<dt><b>Example Solicit Battery and Generic Attribute services</b></dt> 
<dd> <pre><b>&gt; solicit 0x180F 0x1801</b></pre>  </dd> 
<dt><b>Example Solicit Device Info, Environmental Sensing, and Pulse Oximeter</b></dt> 
<dd> <pre><b>&gt; solicit 0x180A 0x181A 0x183B</b></pre>  </dd>
</dl><h3>service</h3>
<p>Set/Get advertise service data.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; service [uuid] [data=xx xx ...]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.LEAdvertisement(5)</b> property <b>ServiceData</b></dd> 
<dt><b>[uuid]</b></dt> 
<dd>Service UUID</dd> 
<dt><b>[data=xx xx ...]</b></dt> 
<dd>Service data</dd> 
<dt><b>Example Show current service data</b></dt> 
<dd> <pre><b>&gt; service</b></pre>  </dd> 
<dt><b>Example Set battery level to 100 (0x64)</b></dt> 
<dd> <pre><b>&gt; service 0x180F 64</b></pre>  </dd> 
<dt><b>Example Set battery level to 50 (0x32)</b></dt> 
<dd> <pre><b>&gt; service 0x180F 32</b></pre>  </dd> 
<dt><b>Example Set battery level to 0 (0x00)</b></dt> 
<dd> <pre><b>&gt; service 0x180F 00</b></pre>  </dd> 
<dt><b>Example Set environmental data (temperature, humidity, pressure)</b></dt> 
<dd> <pre><b>&gt; service 0x181A 20 15 C8 07</b></pre>  </dd> 
<dt><b>Example Set device information data</b></dt> 
<dd> <pre><b>&gt; service 0x180A 01 02 03 04</b></pre>  </dd> 
<dt><b>Example Set custom service data with 128-bit UUID</b></dt> 
<dd> <pre><b>&gt; service 12345678-1234-5678-9abc-123456789abc FF EE DD CC</b></pre>  </dd>
</dl><h3>manufacturer</h3>
<p>Set/Get advertise manufacturer data.</p>
<p>Updating is in real time while advertising. This is currently limited to 25 bytes and will return an error message of &quot;Too much data&quot; if that maximum has been exceeded. However, this does not check if the advertising payload length maximum has been exceeded so you may receive an error from bluetoothd that it &quot;Failed to register advertisement&quot; which means you need to reduce your manufacturer data length.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; manufacturer [id] [data=xx xx ...]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.LEAdvertisement(5)</b> property <b>ManufacturerData</b></dd> 
<dt><b>[id]</b></dt> 
<dd>Manufacturer ID (default: 0x004C for Apple Inc.)</dd> 
<dt><b>[data=xx xx ...]</b></dt> 
<dd>Manufacturer data</dd> 
<dt><b>Example Show current manufacturer data</b></dt> 
<dd> <pre><b>&gt; manufacturer</b></pre>  </dd> 
<dt><b>Example Set Apple Inc. manufacturer data</b></dt> 
<dd> <pre><b>&gt; manufacturer 0x004C 01 02 03 04</b></pre>  </dd> 
<dt><b>Example Set Apple manufacturer data with 8 bytes</b></dt> 
<dd> <pre><b>&gt; manufacturer 0x004C FF FE FD FC FB FA F9 F8</b></pre>  </dd> 
<dt><b>Example Set Microsoft Corp. manufacturer data</b></dt> 
<dd> <pre><b>&gt; manufacturer 0x0006 10 11 12 13</b></pre>  </dd> 
<dt><b>Example Set Samsung Electronics manufacturer data</b></dt> 
<dd> <pre><b>&gt; manufacturer 0x0075 AA BB CC DD EE</b></pre>  </dd> 
<dt><b>Example Set Google LLC manufacturer data</b></dt> 
<dd> <pre><b>&gt; manufacturer 0x00E0 01 23 45 67 89 AB CD EF</b></pre>  </dd> 
<dt><b>Example Set custom manufacturer ID with test data</b></dt> 
<dd> <pre><b>&gt; manufacturer 0xFFFF DE AD BE EF</b></pre>  </dd>
</dl><h3>data</h3>
<p>Set/Get advertise data.</p>
<p>This allows you to advertise data with a given type. You cannot use a registered data type value {1} with this command. For LE the advertising shows up in the primary advertisements.</p>
<p>If you set only the type of the data without any data (data 0x0c) this will cause a parse error when turning advertise on.</p>
<p>You can modify the advertising data while it is advertising.</p>
<p>To get the currently set data use the command data without any arguments.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; data [type] [data=xx xx ...]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.LEAdvertisement(5)</b> property <b>Data</b></dd> 
<dt><b>[type]</b></dt> 
<dd>Advertising data type</dd> 
<dt><b>[data=xx xx ...]</b></dt> 
<dd>Advertising data (default: none)</dd> 
<dt><b>Example Show current advertising data</b></dt> 
<dd> <pre><b>&gt; data</b></pre>  </dd> 
<dt><b>Example Set slave connection interval range data</b></dt> 
<dd> <pre><b>&gt; data 0x0C 01 0x0F 13</b></pre>  </dd> 
<dt><b>Example Set complete local name to &quot;Hello&quot;</b></dt> 
<dd> <pre><b>&gt; data 0x09 48 65 6C 6C 6F</b></pre>  </dd> 
<dt><b>Example Set shortened local name to &quot;Test&quot;</b></dt> 
<dd> <pre><b>&gt; data 0x08 54 65 73 74</b></pre>  </dd> 
<dt><b>Example Set flags (LE General Discoverable + BR/EDR not supported)</b></dt> 
<dd> <pre><b>&gt; data 0x01 06</b></pre>  </dd> 
<dt><b>Example Set appearance (keyboard, 0x0341)</b></dt> 
<dd> <pre><b>&gt; data 0x19 41 03</b></pre>  </dd> 
<dt><b>Example Set TX power level to +4 dBm</b></dt> 
<dd> <pre><b>&gt; data 0x0A 04</b></pre>  </dd> 
<dt><b>Example Set TX power level to -4 dBm</b></dt> 
<dd> <pre><b>&gt; data 0x0A FC</b></pre>  </dd> 
<dt><b>Example Set URI &quot;//google.com&quot;</b></dt> 
<dd> <pre><b>&gt; data 0x24 17 2F 2F 67 6F 6F 67 6C 65 2E 63 6F 6D</b></pre>  </dd> 
<dt><b>Example Set service data for Battery Service (UUID 0x180F, level 100)</b></dt> 
<dd> <pre><b>&gt; data 0x16 0F 18 64</b></pre>  </dd>
</dl><h3>sr-uuids</h3>
<p>Set/Get scan response uuids.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; sr-uuids [uuid1 uuid2 ...]</b></dd> 
<dt><b>[uuid1 uuid2 ...]</b></dt> 
<dd>List of UUIDs to advertise in scan response</dd> 
<dt><b>Example Show current scan response UUIDs</b></dt> 
<dd> <pre><b>&gt; sr-uuids</b></pre>  </dd> 
<dt><b>Example Set Generic Access in scan response</b></dt> 
<dd> <pre><b>&gt; sr-uuids 0x1800</b></pre>  </dd> 
<dt><b>Example Set Device Info and Battery services in scan response</b></dt> 
<dd> <pre><b>&gt; sr-uuids 0x180A 0x180F</b></pre>  </dd> 
<dt><b>Example Set custom UUID in scan response</b></dt> 
<dd> <pre><b>&gt; sr-uuids 12345678-1234-5678-9abc-123456789abc</b></pre>  </dd>
</dl><h3>sr-solicit</h3>
<p>Set/Get scan response solicit uuids.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; sr-solicit [uuid1 uuid2 ...]</b></dd> 
<dt><b>[uuid1 uuid2 ...]</b></dt> 
<dd>List of UUIDs to advertise in scan response</dd> 
<dt><b>Example Show current scan response solicited UUIDs</b></dt> 
<dd> <pre><b>&gt; sr-solicit</b></pre>  </dd> 
<dt><b>Example Solicit Generic Attribute service in scan response</b></dt> 
<dd> <pre><b>&gt; sr-solicit 0x1801</b></pre>  </dd> 
<dt><b>Example Solicit Device Info and Environmental Sensing in scan response</b></dt> 
<dd> <pre><b>&gt; sr-solicit 0x180A 0x181A</b></pre>  </dd>
</dl><h3>sr-service</h3>
<p>Set/Get scan response service data.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; sr-service [uuid] [data=xx xx ...]</b></dd> 
<dt><b>[uuid]</b></dt> 
<dd>Service UUID</dd> 
<dt><b>[data=xx xx ...]</b></dt> 
<dd>Service data</dd> 
<dt><b>Example Show current scan response service data</b></dt> 
<dd> <pre><b>&gt; sr-service</b></pre>  </dd> 
<dt><b>Example Set battery level to 128 in scan response</b></dt> 
<dd> <pre><b>&gt; sr-service 0x180F 80</b></pre>  </dd> 
<dt><b>Example Set environmental data in scan response</b></dt> 
<dd> <pre><b>&gt; sr-service 0x181A 22 18 C0 05</b></pre>  </dd> 
<dt><b>Example Set device info &quot;Hello&quot; in scan response</b></dt> 
<dd> <pre><b>&gt; sr-service 0x180A 48 65 6C 6C 6F</b></pre>  </dd>
</dl><h3>sr-manufacturer</h3>
<p>Set/Get scan response manufacturer data.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; sr-manufacturer [id] [data=xx xx ...]</b></dd> 
<dt><b>[id]</b></dt> 
<dd>Manufacturer ID (default: 0x004C for Apple Inc.)</dd> 
<dt><b>[data=xx xx ...]</b></dt> 
<dd>Manufacturer data</dd> 
<dt><b>Example Show current scan response manufacturer data</b></dt> 
<dd> <pre><b>&gt; sr-manufacturer</b></pre>  </dd> 
<dt><b>Example Set Apple manufacturer data in scan response</b></dt> 
<dd> <pre><b>&gt; sr-manufacturer 0x004C 05 06 07 08</b></pre>  </dd> 
<dt><b>Example Set Microsoft manufacturer data in scan response</b></dt> 
<dd> <pre><b>&gt; sr-manufacturer 0x0006 20 21 22 23</b></pre>  </dd> 
<dt><b>Example Set custom manufacturer data in scan response</b></dt> 
<dd> <pre><b>&gt; sr-manufacturer 0xFFFF CA FE BA BE</b></pre>  </dd>
</dl><h3>sr-data</h3>
<p>Set/Get scan response data.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; sr-data [type] [data=xx xx ...]</b></dd> 
<dt><b>[type]</b></dt> 
<dd>Scan Response data type</dd> 
<dt><b>[data=xx xx ...]</b></dt> 
<dd>Scan Response data</dd> 
<dt><b>Example Show current scan response data</b></dt> 
<dd> <pre><b>&gt; sr-data</b></pre>  </dd> 
<dt><b>Example Set complete local name &quot;ScanResp&quot; in scan response</b></dt> 
<dd> <pre><b>&gt; sr-data 0x09 53 63 61 6E 52 65 73 70</b></pre>  </dd> 
<dt><b>Example Set TX power level +8 dBm in scan response</b></dt> 
<dd> <pre><b>&gt; sr-data 0x0A 08</b></pre>  </dd> 
<dt><b>Example Set Battery service data (level 50) in scan response</b></dt> 
<dd> <pre><b>&gt; sr-data 0x16 0F 18 32</b></pre>  </dd>
</dl><h3>discoverable</h3>
<p>Set/Get advertise discoverable.</p>
<p>For LE discoverable on will set the LE General Discoverable Mode flag to true in the primary advertisement if on.</p>
<p>This feature can be changed during advertising, but will only trigger LE General Discoverable Mode even if you had previously selected discoverable-timeout this will be ignored.</p>
<p>Entering the command by itself will show the status of the setting</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; discoverable [on/off]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.LEAdvertisement(5)</b> property <b>Discoverable</b></dd> 
<dt><b>[on/off]</b></dt> 
<dd>Enable/Disable LE General Discoverable Mode</dd> 
<dt><b>Example Show current discoverable setting</b></dt> 
<dd> <pre><b>&gt; discoverable</b></pre>  </dd> 
<dt><b>Example Enable LE General Discoverable Mode</b></dt> 
<dd> <pre><b>&gt; discoverable on</b></pre>  </dd> 
<dt><b>Example Disable discoverable mode</b></dt> 
<dd> <pre><b>&gt; discoverable off</b></pre>  </dd>
</dl><h3>discoverable-timeout</h3>
<p>Set/Get advertise discoverable timeout.</p>
<p>Using this feature in LE will cause the LE Limited Discoverable Mode flag to be set in the primary advertisement and The LE General Discoverable Mode flag will not be set.</p>
<p>The LE Limited Discoverable Mode flag will automatically turn off after [seconds] discoverable [on] must be set to use this feature.</p>
<p>Entering the command by itself will show the current value set.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; discoverable-timeout [seconds]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.LEAdvertisement(5)</b> property <b>DiscoverableTimeout</b></dd> 
<dt><b>[seconds]</b></dt> 
<dd>Timeout duration in seconds for LE Limited Discoverable Mode</dd> 
<dt><b>Example Show current discoverable timeout</b></dt> 
<dd> <pre><b>&gt; discoverable-timeout</b></pre>  </dd> 
<dt><b>Example Set LE Limited Discoverable for 30 seconds</b></dt> 
<dd> <pre><b>&gt; discoverable-timeout 30</b></pre>  </dd> 
<dt><b>Example Set LE Limited Discoverable for 2 minutes</b></dt> 
<dd> <pre><b>&gt; discoverable-timeout 120</b></pre>  </dd> 
<dt><b>Example Set LE Limited Discoverable for 5 minutes</b></dt> 
<dd> <pre><b>&gt; discoverable-timeout 300</b></pre>  </dd> 
<dt><b>Example Disable discoverable timeout (unlimited)</b></dt> 
<dd> <pre><b>&gt; discoverable-timeout 0</b></pre>  </dd>
</dl><h3>tx-power</h3>
<p>Show/Enable/Disable TX power to be advertised.</p>
<p>This sets the TX Power Level field in the advertising packet.</p>
<p>The value is in dBm and can be between -127 and 127.</p>
<p>When this feature is turned on the LE device will advertise its transmit power in the primary advertisement.</p>
<p>This feature can be modified while advertising.</p>
<p>Entering the command by itself will show the current value set.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; tx-power [on/off]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.LEAdvertisement(5)</b> property <b>Includes</b></dd> 
<dt><b>[on/off]</b></dt> 
<dd>Enable or disable TX power advertisement (optional, shows current if omitted)</dd> 
<dt><b>Example Show current TX power advertisement setting</b></dt> 
<dd> <pre><b>&gt; tx-power</b></pre>  </dd> 
<dt><b>Example Enable TX power advertisement with default power</b></dt> 
<dd> <pre><b>&gt; tx-power on</b></pre>  </dd> 
<dt><b>Example Disable TX power advertisement</b></dt> 
<dd> <pre><b>&gt; tx-power off</b></pre>  </dd>
</dl><h3>name</h3>
<p>Configure local name to be advertised.</p>
<p>Local name to be used in the advertising report.</p>
<p>If the string is too big to fit into the packet it will be truncated.</p>
<p>It will either advertise as a complete local name or if it has to be truncated then a shortened local name.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; name [on/off/name]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.LEAdvertisement(5)</b> property <b>LocalName</b></dd> 
<dt><b>[name]</b></dt> 
<dd>Local name (optional, shows current if omitted)</dd> 
<dt><b>Example Show current advertised name setting</b></dt> 
<dd> <pre><b>&gt; name</b></pre>  </dd> 
<dt><b>Example Enable advertising the system hostname</b></dt> 
<dd> <pre><b>&gt; name on</b></pre>  </dd> 
<dt><b>Example Disable name advertisement</b></dt> 
<dd> <pre><b>&gt; name off</b></pre>  </dd> 
<dt><b>Example Advertise &quot;My Device&quot; as local name</b></dt> 
<dd> <pre><b>&gt; name &quot;My Device&quot;</b></pre>  </dd> 
<dt><b>Example Advertise &quot;Smart Sensor&quot; as local name</b></dt> 
<dd> <pre><b>&gt; name &quot;Smart Sensor&quot;</b></pre>  </dd> 
<dt><b>Example Advertise device with ID suffix</b></dt> 
<dd> <pre><b>&gt; name &quot;BLE-Peripheral-001&quot;</b></pre>  </dd> 
<dt><b>Example Advertise long name (will be truncated to fit)</b></dt> 
<dd> <pre><b>&gt; name &quot;0123456789abcdef0123456789abcdef&quot;</b></pre>  </dd> 
<dt><b>Example Long descriptive name (automatically truncated)</b></dt> 
<dd> <pre><b>&gt; name &quot;This is a very long device name that will be truncated&quot;</b></pre>  </dd> 
<dt><b>Example Name with special characters</b></dt> 
<dd> <pre><b>&gt; name &quot;Device™&quot;</b></pre>  </dd> 
<dt><b>Example Name with accented characters</b></dt> 
<dd> <pre><b>&gt; name &quot;Tëst-Dëvicë&quot;</b></pre>  </dd>
</dl><h3>appearance</h3>
<p>Configure custom appearance to be advertised.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; appearance [on/off/value]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.LEAdvertisement(5)</b> property <b>Appearance</b></dd> 
<dt><b>[value]</b></dt> 
<dd>Appearance value (optional, shows current if omitted)</dd> 
<dt><b>Example Show current appearance setting</b></dt> 
<dd> <pre><b>&gt; appearance</b></pre>  </dd> 
<dt><b>Example Enable appearance advertisement with default value</b></dt> 
<dd> <pre><b>&gt; appearance on</b></pre>  </dd> 
<dt><b>Example Disable appearance advertisement</b></dt> 
<dd> <pre><b>&gt; appearance off</b></pre>  </dd> 
<dt><b>Example Set appearance to keyboard (0x03C1)</b></dt> 
<dd> <pre><b>&gt; appearance 961</b></pre>  </dd> 
<dt><b>Example Set appearance to mouse (0x03C2)</b></dt> 
<dd> <pre><b>&gt; appearance 962</b></pre>  </dd> 
<dt><b>Example Set appearance to joystick (0x03C3)</b></dt> 
<dd> <pre><b>&gt; appearance 963</b></pre>  </dd> 
<dt><b>Example Set appearance to gamepad (0x03C4)</b></dt> 
<dd> <pre><b>&gt; appearance 964</b></pre>  </dd> 
<dt><b>Example Set appearance to generic audio sink (0x0340)</b></dt> 
<dd> <pre><b>&gt; appearance 832</b></pre>  </dd> 
<dt><b>Example Set appearance to speaker (0x0341)</b></dt> 
<dd> <pre><b>&gt; appearance 833</b></pre>  </dd> 
<dt><b>Example Set appearance to microphone (0x0342)</b></dt> 
<dd> <pre><b>&gt; appearance 834</b></pre>  </dd> 
<dt><b>Example Set appearance to headset (0x0343)</b></dt> 
<dd> <pre><b>&gt; appearance 835</b></pre>  </dd> 
<dt><b>Example Set appearance to headphones (0x0344)</b></dt> 
<dd> <pre><b>&gt; appearance 836</b></pre>  </dd> 
<dt><b>Example Set appearance to heart rate sensor (0x0540)</b></dt> 
<dd> <pre><b>&gt; appearance 1344</b></pre>  </dd> 
<dt><b>Example Set appearance to thermometer (0x05C0)</b></dt> 
<dd> <pre><b>&gt; appearance 1472</b></pre>  </dd> 
<dt><b>Example Set appearance to glucose meter (0x0640)</b></dt> 
<dd> <pre><b>&gt; appearance 1600</b></pre>  </dd> 
<dt><b>Example Set appearance to generic phone (0x0040)</b></dt> 
<dd> <pre><b>&gt; appearance 64</b></pre>  </dd> 
<dt><b>Example Set appearance to generic computer (0x0080)</b></dt> 
<dd> <pre><b>&gt; appearance 128</b></pre>  </dd> 
<dt><b>Example Set appearance to generic watch (0x00C0)</b></dt> 
<dd> <pre><b>&gt; appearance 192</b></pre>  </dd>
</dl><h3>duration</h3>
<p>Set/Get advertise duration.</p>
<p>The Duration parameter configures the length of an Instance.</p>
<p>The value is in seconds.</p>
<p>A value of 0 indicates a default value is chosen for the Duration.</p>
<p>The default is 2 seconds.</p>
<p>If only one advertising Instance has been added, then the Duration value will be ignored.</p>
<p>If multiple advertising Instances have been added, then the Duration value will be used to determine the length of time each Instance is advertised for.</p>
<p>The Duration value is used to calculate the number of advertising events that will be used to advertise each Instance.</p>
<p>The number of advertising events is calculated by dividing the Duration value by the advertising interval.</p>
<p>The advertising interval is determined by the advertising parameters that are set for each Instance. The advertising interval is the maximum of the advertising intervals set for each Instance.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; duration [seconds]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.LEAdvertisement(5)</b> property <b>Duration</b></dd> 
<dt><b>[seconds]</b></dt> 
<dd>Duration in seconds (optional, shows current if omitted)</dd> 
<dt><b>Example Show current advertising duration setting</b></dt> 
<dd> <pre><b>&gt; duration</b></pre>  </dd> 
<dt><b>Example Use default duration (2 seconds)</b></dt> 
<dd> <pre><b>&gt; duration 0</b></pre>  </dd> 
<dt><b>Example Set duration to 1 second</b></dt> 
<dd> <pre><b>&gt; duration 1</b></pre>  </dd> 
<dt><b>Example Set duration to 5 seconds</b></dt> 
<dd> <pre><b>&gt; duration 5</b></pre>  </dd> 
<dt><b>Example Set duration to 10 seconds</b></dt> 
<dd> <pre><b>&gt; duration 10</b></pre>  </dd> 
<dt><b>Example Set duration to 30 seconds</b></dt> 
<dd> <pre><b>&gt; duration 30</b></pre>  </dd> 
<dt><b>Example Set duration to 1 minute</b></dt> 
<dd> <pre><b>&gt; duration 60</b></pre>  </dd> 
<dt><b>Example Set duration to 5 minutes</b></dt> 
<dd> <pre><b>&gt; duration 300</b></pre>  </dd>
</dl><h3>timeout</h3>
<p>Set/Get advertise timeout.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; timeout [seconds]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.LEAdvertisement(5)</b> property <b>Timeout</b></dd> 
<dt><b>[seconds]</b></dt> 
<dd>Timeout in seconds (optional, shows current if omitted)</dd> 
<dt><b>Example Show current advertising timeout setting</b></dt> 
<dd> <pre><b>&gt; timeout</b></pre>  </dd> 
<dt><b>Example Unlimited advertising (no timeout)</b></dt> 
<dd> <pre><b>&gt; timeout 0</b></pre>  </dd> 
<dt><b>Example Stop advertising after 30 seconds</b></dt> 
<dd> <pre><b>&gt; timeout 30</b></pre>  </dd> 
<dt><b>Example Stop advertising after 2 minutes</b></dt> 
<dd> <pre><b>&gt; timeout 120</b></pre>  </dd> 
<dt><b>Example Stop advertising after 1 hour</b></dt> 
<dd> <pre><b>&gt; timeout 3600</b></pre>  </dd>
</dl><h3>secondary</h3>
<p>Set/Get advertise secondary channel.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; secondary [1M/2M/Coded]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.LEAdvertisement(5)</b> property <b>SecondaryChannel</b></dd> 
<dt><b>[1M/2M/Coded]</b></dt> 
<dd>Secondary channel (optional, shows current if omitted)</dd> 
<dt><b>Example Show current secondary channel setting</b></dt> 
<dd> <pre><b>&gt; secondary</b></pre>  </dd> 
<dt><b>Example Use LE 1M PHY for secondary advertising channel</b></dt> 
<dd> <pre><b>&gt; secondary 1M</b></pre>  </dd> 
<dt><b>Example Use LE 2M PHY for secondary advertising channel</b></dt> 
<dd> <pre><b>&gt; secondary 2M</b></pre>  </dd> 
<dt><b>Example Use LE Coded PHY for secondary advertising channel</b></dt> 
<dd> <pre><b>&gt; secondary Coded</b></pre>  </dd>
</dl><h3>rsi</h3>
<p>Show/Enable/Disable RSI to be advertised.</p>
<p>RSI (Resolvable Set Identifier) is used to advertise a resolvable identifier for Coordinated Set Identification.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; rsi [on/off]</b></dd> 
<dt><b>[on/off]</b></dt> 
<dd>Enable or disable RSI advertisement (optional, shows current if omitted)</dd> 
<dt><b>Example Show current RSI setting</b></dt> 
<dd> <pre><b>&gt; rsi</b></pre>  </dd> 
<dt><b>Example Enable RSI advertisement</b></dt> 
<dd> <pre><b>&gt; rsi on</b></pre>  </dd> 
<dt><b>Example Disable RSI advertisement</b></dt> 
<dd> <pre><b>&gt; rsi off</b></pre>  </dd>
</dl><h3>interval</h3>
<p>Set/Get advertise interval.</p>
<p>The Interval parameter configures the advertising interval of an Instance.</p>
<p>The value is in milliseconds.</p>
<p>A value of 0 indicates a default value is chosen for the Interval.</p>
<p>The default is 100 milliseconds.</p>
<p>The Interval value is used to calculate the number of advertising events that will be used to advertise each Instance.</p>
<p>The number of advertising events is calculated by dividing the Duration value by the advertising interval.</p>
<p>The advertising interval is determined by the advertising parameters that are set for each Instance.</p>
<p>The advertising interval is the maximum of the advertising intervals set for each Instance.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; interval [min] [max]</b></dd> 
<dt><b>[min]</b></dt> 
<dd>Minimum advertising interval in milliseconds (optional, shows current if omitted)</dd> 
<dt><b>[max]</b></dt> 
<dd>Maximum advertising interval in milliseconds (optional, defaults to min value)</dd> 
<dt><b>Example Show current advertising interval setting</b></dt> 
<dd> <pre><b>&gt; interval</b></pre>  </dd> 
<dt><b>Example Set minimum advertising interval (20ms)</b></dt> 
<dd> <pre><b>&gt; interval 20</b></pre>  </dd> 
<dt><b>Example Set advertising interval range (50-100ms)</b></dt> 
<dd> <pre><b>&gt; interval 50 100</b></pre>  </dd> 
<dt><b>Example Set normal advertising interval (100ms)</b></dt> 
<dd> <pre><b>&gt; interval 100</b></pre>  </dd> 
<dt><b>Example Set moderate advertising interval (200ms)</b></dt> 
<dd> <pre><b>&gt; interval 200</b></pre>  </dd> 
<dt><b>Example Set slow advertising interval (500ms)</b></dt> 
<dd> <pre><b>&gt; interval 500</b></pre>  </dd> 
<dt><b>Example Set very slow advertising interval (1 second)</b></dt> 
<dd> <pre><b>&gt; interval 1000</b></pre>  </dd> 
<dt><b>Example Set maximum advertising interval (10.24 seconds)</b></dt> 
<dd> <pre><b>&gt; interval 10240</b></pre>  </dd>
</dl><h3>clear</h3>
<p>Clear advertise config.</p>
<p>This will stop advertising if it is currently advertising.</p>
<p>If you want to change the advertise configuration while advertising you must first clear the advertise configuration and then set the new advertise configuration.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; clear [uuids/service/manufacturer/config-name...]</b></dd> 
<dt><b>[uuids/service/manufacturer/config-name...]</b></dt> 
<dd>List of configuration to clear</dd> 
<dt><b>Example Clear all advertising configuration</b></dt> 
<dd> <pre><b>&gt; clear</b></pre>  </dd> 
<dt><b>Example Clear only advertised UUIDs</b></dt> 
<dd> <pre><b>&gt; clear uuids</b></pre>  </dd> 
<dt><b>Example Clear only service data</b></dt> 
<dd> <pre><b>&gt; clear service</b></pre>  </dd> 
<dt><b>Example Clear only manufacturer data</b></dt> 
<dd> <pre><b>&gt; clear manufacturer</b></pre>  </dd> 
<dt><b>Example Clear only advertised name</b></dt> 
<dd> <pre><b>&gt; clear name</b></pre>  </dd> 
<dt><b>Example Clear only appearance data</b></dt> 
<dd> <pre><b>&gt; clear appearance</b></pre>  </dd> 
<dt><b>Example Clear only TX power advertisement</b></dt> 
<dd> <pre><b>&gt; clear tx-power</b></pre>  </dd> 
<dt><b>Example Clear UUIDs and service data</b></dt> 
<dd> <pre><b>&gt; clear uuids service</b></pre>  </dd> 
<dt><b>Example Clear manufacturer data and name</b></dt> 
<dd> <pre><b>&gt; clear manufacturer name</b></pre>  </dd> 
<dt><b>Example Clear UUIDs, service data, and manufacturer data</b></dt> 
<dd> <pre><b>&gt; clear uuids service manufacturer</b></pre>  </dd> 
<dt><b>Example Clear discoverable mode and TX power</b></dt> 
<dd> <pre><b>&gt; clear discoverable tx-power</b></pre>  </dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
