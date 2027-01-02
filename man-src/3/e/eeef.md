---
title: "EEEF(3)"
name: "eeef"
section: "3"
letter: "e"
url: "/docs/linux/man/3-eeef/"
description: "EEEF – 1-wire is a wiring protocol and series of devices designed and manufactured by Dallas Semiconductor, Inc."
---

<dl> 
<dt><b>UVI, Moisture, Barometer, HUB</b></dt> 
<dd>- HobbyBoards EE/EF Microprocessor-based slaves: Ultra Violet (UV) Index sensor, Soil and Leaf moisture measurements, Barometer, 4-channel hub with switchable branches</dd>
</dl> <h2>SYNOPSIS</h2>
<h3>General EE device</h3><p>EE [.]XXXXXXXXXXXX[XX][/[ temperature | version | type_number | temperature_offset | address | crc8 | id | locator | r_address | r_id | r_locator | type ]]</p><h3>UVI sensor</h3><p>EE [.]XXXXXXXXXXXX[XX][/[ UVI/UVI | UVI/UVI_offset | UVI/in_case | UVI/valid | temperature | version | type_number | temperature_offset ]]</p><h3>General EF device</h3><p>EF [.]XXXXXXXXXXXX[XX][/[ version | type_number | address | crc8 | id | locator | r_address | r_id | r_locator | type ]]</p><h3>Moisture Meter</h3><p>moisture/sensor.[0-3|ALL] moisture/is_moisture.[0-3|ALL|BYTE] | moisture/is_leaf.[0-3|ALL|BYTE] moisture/calibrate/min | moisture/calibrate/max | moisture/calibrate/raw.[0-4|ALL]</p><h3>Hub</h3><p>hub/branch.[0-3|ALL|BYTE] | hub/short.[0-3|ALL|BYTE]</p><h2>FAMILY CODE</h2>
<dl> 
<dt><i>EE</i></dt> 
<dd>Device with temperature</dd> 
<dt><i>EE</i></dt> 
<dd>UVI</dd> 
<dt><i>EF</i></dt> 
<dd>Device without temperature</dd> 
<dt><i>EF</i></dt> 
<dd>Moisture Meter</dd> 
<dt><i>EF</i></dt> 
<dd>Hub</dd>
</dl> <h2>TEMPERATURE PROPERTIES</h2> <h3>temperature</h3>
<p><i>read-only, floating point</i> <br/> Temperature read every 30 seconds. Resolution .5C (uses an on-board DS18B20). Temperature is only present in the EE-series devices.</p> <h3>temperature_offset</h3>
<p><i>read-write, floating point</i> <br/> Offset stored on device to apply to temperature readings.</p> <h2>UVI PROPERTIES</h2> <h3>UVI/UVI</h3>
<p><i>read-only floating point</i> <br/> UV Index (ultraviolet index) in the range 0.0 to 16.0 resolution .1</p>
<p>Only the UVI version of the EE device has a UVI sensor. Readings made every .5 seconds.</p> <h3>UVI/UVI_offset</h3>
<p><i>read-write, floating point</i> <br/> Signed offset to apply to the UVI measurement. Stored on-device non-volatile.</p> <h3>UVI/in_case</h3>
<p><i>read-write, yes-no</i> <br/> Flag to apply compensation for the protective case. Stored on-device non-volatile.</p> <h3>UVI/valid</h3>
<p><i>read-only, yes-no</i> Flag the the EE device type matches the known UVI type.</p> <h2>Moisture Meter</h2> <h3>moisture/sensor.0 .. moisture/sensor.3 moisture/sensor.ALL</h3>
<p><i>read-only integer</i> <br/> Up to 4 sensors reading moisture can be attached. <i>OWFS</i> addresses the sensors as 0 through 3 while the datasheet uses 1-4. Two types of external sensors are supported (and the data range):</p>
<dl> 
<dt>Watermark Soil Moisture Sensor</dt> 
<dd>0-199</dd> 
<dt>Leaf Wetness Sensor</dt> 
<dd>0-99</dd>
</dl> <h3>moisture/is_moisture.0 .. moisture/is_moisture.3 moisture/is_moisture.ALL</h3> <h3>moisture/is_leaf.0 .. moisture/is_leaf.3 moisture/is_leaf.ALL</h3>
<p><i>read-write yes_no</i> <br/> Set or get the type of sensor attached to each channel. Note that <i>OWFS</i> addresses the sensors as 0 through 3 while the datasheet uses 1-4. Two types of external sensors are supported:</p>
<dl> 
<dt>Watermark Soil Moisture</dt> 
<dd>Sensor</dd> 
<dt>Leaf Wetness</dt> 
<dd>Sensor</dd>
</dl>
<p>Note that <i>is_leaf</i> and <i>is_moisture</i> are complementary and clearing one sets the other.</p>
 <h3>moisture/calibrate/min</h3> <h3>moisture/calibrate/max</h3>
<p><i>read-write unsigned integer</i> <br/> Set or get the upper and lower range for the raw data for leaf wetness scaling. See the datasheet for details.</p>
 <h3>moisture/calibrate/raw.0 .. moisture/calibrate/raw.3 moisture/calibrate/raw.ALL</h3>
<p><i>read-only unsigned integer</i> <br/> Read the raw leaf wetness values for setting scaling. See the datasheet for details. Note that <i>OWFS</i> addresses the sensors as 0 through 3 while the datasheet uses 1-4.</p> <h2>Hub</h2>
<p>4-channel hub. Individual branches can be switched on and off.</p> <h3>hub/branch.0 .. hub/branch.3 hub/branch.ALL hub/branch.BYTE</h3>
<p><i>read-write, yes-no</i> <br/> The HobbyBoards hub has four 1-wire bus lines. Each branch is electricaly isolated from reflections and shorts, and can be optionally excluded from the 1-wire network.</p>
<p>You can turn each <i>branch</i> on or off by writing 0 (off) or 1 (on) to the corresponding property. Note that <i>OWFS</i> indexes the branches 0 to 3 while the datasheet uses 1 to 4.</p>
<p>The easiest way to turn all the branches on is to write 15 (0x0F) to <i>hub/branch.BYTE</i></p> <h3>hub/short.0 .. hub/short.3 hub/short.ALL hub/short.BYTE</h3>
<p><i>read-only, yes-no</i> <br/> Is the corresponding branch in &quot;short&quot; condition? (Electrically shorted out).</p> <h2>IDENTIFICATION PROPERTIES</h2> <h3>version</h3>
<p><i>read-only, ascii</i> <br/> Firmware version for the EE/EF device. Reported in nn.nn format where nn is major/minor decimal value.</p>
<p>Note: This format was changed as of version owfs-2.9p6 at the request of the HobbyBoards. Formerly reported in HH.HH format where HH is a hex digit (0-9A-F).</p> <h3>type_number</h3>
<p><i>read-only, integer</i> <br/> Index of the type of sensor built into this device. Current known assignments:</p>
<dl> 
<dt>1</dt> 
<dd>UVI (Ultraviolet index)</dd> 
<dt>2</dt> 
<dd>Moisture meter</dd> 
<dt>3</dt> 
<dd>Moisture meter with datalogger</dd> 
<dt>4</dt> 
<dd>Sniffer</dd> 
<dt>5</dt> 
<dd>Hub</dd>
</dl> <h2>STANDARD PROPERTIES</h2> <h3>address</h3> <h3>r_address</h3>
<p><i>read-only, ascii</i> <br/> The entire 64-bit unique ID. Given as upper case hexadecimal digits (0-9A-F). <br/> <i>address</i> starts with the <i>family</i> code <br/> <i>r address</i> is the <i>address</i> in reverse order, which is often used in other applications and labeling.</p> <h3>crc8</h3>
<p><i>read-only, ascii</i> <br/> The 8-bit error correction portion. Uses cyclic redundancy check. Computed from the preceding 56 bits of the unique ID number. Given as upper case hexadecimal digits (0-9A-F).</p> <h3>family</h3>
<p><i>read-only, ascii</i> <br/> The 8-bit family code. Unique to each <i>type</i> of device. Given as upper case hexadecimal digits (0-9A-F).</p> <h3>id</h3> <h3>r_id</h3>
<p><i>read-only, ascii</i> <br/> The 48-bit middle portion of the unique ID number. Does not include the family code or CRC. Given as upper case hexadecimal digits (0-9A-F). <br/> <i>r id</i> is the <i>id</i> in reverse order, which is often used in other applications and labeling.</p> <h3>locator</h3> <h3>r_locator</h3>
<p><i>read-only, ascii</i> <br/> Uses an extension of the 1-wire design from iButtonLink company that associated 1-wire physical connections with a unique 1-wire code. If the connection is behind a <b>Link Locator</b> the <i>locator will show a unique 8-byte number (16 character hexadecimal) starting with family code FE.</i> <br/> If no <b>Link Locator</b> is between the device and the master, the <i>locator</i> field will be all FF. <br/> <i>r locator</i> is the <i>locator</i> in reverse order.</p> <h3>present (DEPRECATED)</h3>
<p><i>read-only, yes-no</i> <br/> Is the device currently <i>present</i> on the 1-wire bus?</p> <h3>type</h3>
<p><i>read-only, ascii</i> <br/> Part name assigned by Dallas Semi. E.g. <i>DS2401</i> Alternative packaging (iButton vs chip) will not be distiguished.</p> <h2>ALARMS</h2>
<p>None</p> <h2>DESCRIPTION</h2> <h3>1-Wire</h3>
<p><i>1-wire</i> is a wiring protocol and series of devices designed and manufactured by Dallas Semiconductor, Inc. The bus is a low-power low-speed low-connector scheme where the data line can also provide power.</p>
<p>Each device is uniquely and unalterably numbered during manufacture. There are a wide variety of devices, including memory, sensors (humidity, temperature, voltage, contact, current), switches, timers and data loggers. More complex devices (like thermocouple sensors) can be built with these basic devices. There are also 1-wire devices that have encryption included.</p>
<p>The 1-wire scheme uses a single <i>bus master</i> and multiple <i>slaves</i> on the same wire. The bus master initiates all communication. The slaves can be individually discovered and addressed using their unique ID.</p>
<p>Bus masters come in a variety of configurations including serial, parallel, i2c, network or USB adapters.</p> <h3>OWFS design</h3>
<p><i>OWFS</i> is a suite of programs that designed to make the 1-wire bus and its devices easily accessible. The underlying principle is to create a virtual filesystem, with the unique ID being the directory, and the individual properties of the device are represented as simple files that can be read and written.</p>
<p>Details of the individual slave or master design are hidden behind a consistent interface. The goal is to provide an easy set of tools for a software designer to create monitoring or control applications. There are some performance enhancements in the implementation, including data caching, parallel access to bus masters, and aggregation of device communication. Still the fundamental goal has been ease of use, flexibility and correctness rather than speed.</p> <h3>EE / EF</h3>
<p>The <b>EEEF (3)</b> are a reference platform of microprocessor based 1-wire slaves. In general they require external power, and have an on-board index for the specific capabilities. They are designed by Eric Vickery at HobbyBoards.com</p>
<p>The <i>EE</i> class device uses family code EE and has an included temperature sensor. The <i>EF</i> devices have no temperature sensor,</p> <h3>UVI</h3>
<p>The <i>UVI</i> sensor is an implementation of the <i>EE</i> class device with Ultra Violet Index sensing. All it's specific properties are in the <i>UVI/</i> directory.</p> <h2>ADDRESSING</h2>
<p>All 1-wire devices are factory assigned a unique 64-bit address. This address is of the form:</p>
<dl> 
<dt><b>Family Code</b></dt> 
<dd>8 bits</dd> 
<dt><b>Address</b></dt> 
<dd>48 bits</dd> 
<dt><b>CRC</b></dt> 
<dd>8 bits</dd>
</dl>
<p>Addressing under OWFS is in hexadecimal, of form:</p>
<dl> 
 
<dd><b>01.123456789ABC</b></dd>
</dl>
<p>where <b>01</b> is an example 8-bit family code, and <b>12345678ABC</b> is an example 48 bit address.</p>
<p>The dot is optional, and the CRC code can included. If included, it must be correct.</p> <h2>DATASHEET</h2>
<dl> 
<dt><b>UVI</b></dt> 
<dd>http://www.hobby-boards.com/catalog/links/uvi2-r1/UVI%20Meter%20User%20Manual.pdf</dd> 
<dt><b>Moisture and Leaf Sensor</b></dt> 
<dd>http://www.hobby-boards.com/download/manuals/Moisture%20Meter.pdf</dd> 
<dt><b>4 Channel Hub</b></dt> 
<dd>http://www.hobby-boards.com/download/manuals/4%20Channel%20Hub.pdf</dd>
</dl> <h2>SEE ALSO</h2> <h3>Programs</h3>
<p><b>owfs (1) owhttpd (1) owftpd (1) owserver (1)</b> <b>owdir (1) owread (1) owwrite (1) owpresent (1)</b> <b>owtap (1)</b></p> <h3>Configuration and testing</h3>
<p><b>owfs (5) owtap (1) owmon (1)</b></p> <h3>Language bindings</h3>
<p><b>owtcl (3) owperl (3) owcapi (3)</b></p> <h3>Clocks</h3>
<p><b>DS1427 (3) DS1904 (3) DS1994 (3) DS2404 (3) DS2404S (3) DS2415 (3) DS2417 (3)</b></p> <h3>ID</h3>
<p><b>DS2401 (3) DS2411 (3) DS1990A (3)</b></p> <h3>Memory</h3>
<p><b>DS1982 (3) DS1985 (3) DS1986 (3) DS1991 (3) DS1992 (3) DS1993 (3) DS1995 (3) DS1996 (3) DS2430A (3) DS2431 (3) DS2433 (3) DS2502 (3) DS2506 (3) DS28E04 (3) DS28EC20 (3)</b></p> <h3>Switches</h3>
<p><b>DS2405 (3) DS2406 (3) DS2408 (3) DS2409 (3) DS2413 (3) DS28EA00 (3) InfernoEmbedded (3)</b></p> <h3>Temperature</h3>
<p><b>DS1822 (3) DS1825 (3) DS1820 (3) DS18B20 (3) DS18S20 (3) DS1920 (3) DS1921 (3) DS1821 (3) DS28EA00 (3) DS28E04 (3) EDS0064 (3) EDS0065 (3) EDS0066 (3) EDS0067 (3) EDS0068 (3) EDS0071 (3) EDS0072 (3) MAX31826 (3)</b></p> <h3>Humidity</h3>
<p><b>DS1922 (3) DS2438 (3) EDS0065 (3) EDS0068 (3)</b></p> <h3>Voltage</h3>
<p><b>DS2450 (3)</b></p> <h3>Resistance</h3>
<p><b>DS2890 (3)</b></p> <h3>Multifunction (current, voltage, temperature)</h3>
<p><b>DS2436 (3) DS2437 (3) DS2438 (3) DS2751 (3) DS2755 (3) DS2756 (3) DS2760 (3) DS2770 (3) DS2780 (3) DS2781 (3) DS2788 (3) DS2784 (3)</b></p> <h3>Counter</h3>
<p><b>DS2423 (3)</b></p> <h3>LCD Screen</h3>
<p><b>LCD (3) DS2408 (3)</b></p> <h3>Crypto</h3>
<p><b>DS1977 (3)</b></p> <h3>Pressure</h3>
<p><b>DS2406 (3) TAI8570 (3) EDS0066 (3) EDS0068 (3)</b></p> <h3>Moisture</h3>
<p><b>EEEF (3) DS2438 (3)</b></p> <h2>AVAILABILITY</h2>
<p>http://www.owfs.org</p> <h2>AUTHOR</h2>
<p>Paul Alfille (paul.alfille@gmail.com)</p>
