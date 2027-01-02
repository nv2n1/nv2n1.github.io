---
title: "LCD(3)"
name: "lcd"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lcd/"
description: "LCD – LCD controller"
---

<p><b>LCD</b> - LCD controller</p> <h2>SYNOPSIS</h2>
<p>1-wire LCD controller by Louis Swart</p><p>FF [.]XXXXXXXXXXXX[XX][/[ backlight | counters.[0-3|ALL] | cumulative.[0-3|ALL] | branch.[0-1|ALL] | data | gpio.[0-3|ALL] | LCDon | line16.[0-3|ALL] | line20.[0-3|ALL] | line40.[0|1|ALL] | memory | register | screen16 | screen20 | screen40 | version | address | crc8 | id | locator | r_address | r_id | r_locator | type ]]</p><h2>FAMILY CODE</h2>
<p><i>FF</i></p> <h2>SPECIAL PROPERTIES</h2> <h3>backlight</h3>
<p><i>write-only,yes-no</i> <br/> Write a non-zero value to turn on the LCD backlight. Write zero to turn off.</p> <h3>counters[0-3,ALL]</h3>
<p><i>read-only,unsigned integer</i> <br/> Read the number of times the gpio has been externally changed. If wired to a push switch, will count twice per button press. The LCD firmware resets all the counter when any one is read. Use the <i>ALL</i> extension to read them all, simultaneously, or use the <i>cumulative</i> property instead. <br/> <i>ALL</i> is an aggregate of the properties, comma separated. Read atomically.</p> <h3>cumulative[0-3,ALL]</h3>
<p><i>read-write,unsigned integer</i> <br/> Cumulative sum of the <i>counters</i> property. To reset, write a zero. The cumulative counter can have any value written, which allows preservation of counts across program restarts if the value at program termination is stored. <br/> Reading <i>cumulative</i> will reset the <i>counters</i> property. All the cumulative counters will be updated so that no counts will be lost. Reads of <i>counters</i> can be interspersed without losing <i>cumulative</i> accuracy. <br/> Note: <i>cumulative</i> requires the <i>caching</i> system be compiled into libow. <br/> <i>ALL</i> is an aggregate of the properties, comma separated.</p> <h3>data</h3>
<p><i>read-write,unsigned int</i> <br/> Contents of the LCD data byte (see datasheet). Not usually needed.</p> <h3>LCDon</h3>
<p><i>write-only,yes-no</i> <br/> Write a non-zero value to turn on the LCD screen (also clears). Write a zero to turn off.</p> <h3>line16[0-3,ALL] line20[0-3,ALL] line40[0-1,ALL]</h3>
<p><i>write-only,ascii</i> <br/> Write text to the LCD screen. Assumes 16/20/40 char width. (Cannot be determined from controller). <br/> <i>ALL</i> is an aggregate of the properties, comma separated. Each is set in turn.</p> <h3>memory</h3>
<p><i>read-write,binary</i> <br/> 112 bytes of on-board memory.</p> <h3>register</h3>
<p><i>read-write,unsigned int</i> <br/> Contents of the LCD register (see datasheet). Not usually needed.</p> <h3>screen16 screen20 screen40</h3>
<p><i>write-only,ascii</i> <br/> Write text to the LCD screen. Assumes 16/20/40 char width. (Cannot be determined from controller).</p> <h3>version</h3>
<p><i>read-only,ascii</i> <br/> Self-reported LCD controller version. 16 bytes.</p> <h2>STANDARD PROPERTIES</h2> <h3>address</h3> <h3>r_address</h3>
<p><i>read-only, ascii</i> <br/> The entire 64-bit unique ID. Given as upper case hexadecimal digits (0-9A-F). <br/> <i>address</i> starts with the <i>family</i> code <br/> <i>r address</i> is the <i>address</i> in reverse order, which is often used in other applications and labeling.</p> <h3>crc8</h3>
<p><i>read-only, ascii</i> <br/> The 8-bit error correction portion. Uses cyclic redundancy check. Computed from the preceding 56 bits of the unique ID number. Given as upper case hexadecimal digits (0-9A-F).</p> <h3>family</h3>
<p><i>read-only, ascii</i> <br/> The 8-bit family code. Unique to each <i>type</i> of device. Given as upper case hexadecimal digits (0-9A-F).</p> <h3>id</h3> <h3>r_id</h3>
<p><i>read-only, ascii</i> <br/> The 48-bit middle portion of the unique ID number. Does not include the family code or CRC. Given as upper case hexadecimal digits (0-9A-F). <br/> <i>r id</i> is the <i>id</i> in reverse order, which is often used in other applications and labeling.</p> <h3>locator</h3> <h3>r_locator</h3>
<p><i>read-only, ascii</i> <br/> Uses an extension of the 1-wire design from iButtonLink company that associated 1-wire physical connections with a unique 1-wire code. If the connection is behind a <b>Link Locator</b> the <i>locator will show a unique 8-byte number (16 character hexadecimal) starting with family code FE.</i> <br/> If no <b>Link Locator</b> is between the device and the master, the <i>locator</i> field will be all FF. <br/> <i>r locator</i> is the <i>locator</i> in reverse order.</p> <h3>present (DEPRECATED)</h3>
<p><i>read-only, yes-no</i> <br/> Is the device currently <i>present</i> on the 1-wire bus?</p> <h3>type</h3>
<p><i>read-only, ascii</i> <br/> Part name assigned by Dallas Semi. E.g. <i>DS2401</i> Alternative packaging (iButton vs chip) will not be distiguished.</p> <h2>ALARMS</h2>
<p>None implemented.</p> <h2>DESCRIPTION</h2> <h3>1-Wire</h3>
<p><i>1-wire</i> is a wiring protocol and series of devices designed and manufactured by Dallas Semiconductor, Inc. The bus is a low-power low-speed low-connector scheme where the data line can also provide power.</p>
<p>Each device is uniquely and unalterably numbered during manufacture. There are a wide variety of devices, including memory, sensors (humidity, temperature, voltage, contact, current), switches, timers and data loggers. More complex devices (like thermocouple sensors) can be built with these basic devices. There are also 1-wire devices that have encryption included.</p>
<p>The 1-wire scheme uses a single <i>bus master</i> and multiple <i>slaves</i> on the same wire. The bus master initiates all communication. The slaves can be individually discovered and addressed using their unique ID.</p>
<p>Bus masters come in a variety of configurations including serial, parallel, i2c, network or USB adapters.</p> <h3>OWFS design</h3>
<p><i>OWFS</i> is a suite of programs that designed to make the 1-wire bus and its devices easily accessible. The underlying principle is to create a virtual filesystem, with the unique ID being the directory, and the individual properties of the device are represented as simple files that can be read and written.</p>
<p>Details of the individual slave or master design are hidden behind a consistent interface. The goal is to provide an easy set of tools for a software designer to create monitoring or control applications. There are some performance enhancements in the implementation, including data caching, parallel access to bus masters, and aggregation of device communication. Still the fundamental goal has been ease of use, flexibility and correctness rather than speed.</p> <h3>LCD</h3>
<p>The <b>LCD (3)</b> controller is a microprocessor driven device that simulates the operation of 1-wire devices. It's creator has arbitrarily chosen the <i>family code</i> FF. The controller requires external power. Full details are available from the designer. <br/> The main draw of the <b>LCD</b> controller is as any easy way to provide output to users.</p> <h2>ADDRESSING</h2>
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
<p>Available from http://www.louisswart.co.za/1-Wire_index.html</p> <h2>SEE ALSO</h2> <h3>Programs</h3>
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
