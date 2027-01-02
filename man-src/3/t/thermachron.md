---
title: "Thermachron(3)"
name: "thermachron"
section: "3"
letter: "t"
url: "/docs/linux/man/3-thermachron/"
description: "DS1921 – Thermochron temperature logging iButton."
---

<p><b>DS1921</b> - Thermochron temperature logging iButton.</p> <h2>SYNOPSIS</h2>
<p>Temperature logging iButton.</p><p>21 [.]XXXXXXXXXXXX[XX][/[ about/[measuring| resolution| samples| templow| temphigh| version] | clock/[date| running| udate] | histotgram/[counts[0-62|ALL]| gap| temperature[counts[0-62|ALL]] | log[date[0-2047|ALL]| elements| temperature[0-2047|ALL]| udate[0-2047|ALL]] | memory | mission/[date| delay| easystart| frequency| rollover| running| samples| sampling| udate] | overtemp/[date[0-11|ALL]| elements| end[0-11|ALL]| count[0-11|ALL]| temperature[0-11|ALL]| udate[0-11|ALL]] | pages/page.[0-15|ALL] | temperature | undertemp/[date[0-11|ALL]| elements|end[0-11|ALL]| count[0-11|ALL]| temperature[0-11|ALL]| udate[0-11|ALL]] | address | crc8 | id | locator | r_address | r_id | r_locator | type ]]</p><h2>FAMILY CODE</h2>
<p><i>21</i></p> <h2>SPECIAL PROPERTIES</h2> <h3>about/measuring</h3>
<p><i>read-only, yes-no</i> <br/> Is this <i>DS1921</i> currently <i>measuring</i> a temperature?</p> <h3>about/resolution</h3>
<p><i>read-only, floating point</i> <br/> What is the <i>resolution</i> of the temperature measurments (in the current temperature scale).</p> <h3>about/samples</h3>
<p><i>read-only, unsigned integer</i> <br/> How many total temperature measurements has this <i>DS1921</i> performed?</p> <h3>about/temphigh</h3>
<p><i>read-only, floating point</i> <br/> Highest temperature this <i>DS1921</i> can measure (in the current temperature scale).</p> <h3>about/templow</h3>
<p><i>read-only, floating point</i> <br/> Lowest temperature this <i>DS1921</i> can measure (in the current temperature scale).</p> <h3>about/version</h3>
<p><i>read-only, ascii</i> <br/> Specific <i>version</i> of this <i>DS1921.</i></p> <h3>clock/date</h3>
<p><i>read-write, ascii</i> <br/> 26 character date representation of the internal time stored in this <i>DS1921.</i> Increments once per second while <i>clock/running</i> <br/> Setting <i>date</i> to a null string will put the current system time. <br/> Accepted date formats are: <br/> Sat[urday] March 12 12:23:59 2001 <br/> Apr[il] 4 9:34:56 2002 <br/> 3/23/04 23:34:57 <br/> current locale setting (your system's format)</p> <h3>clock/running</h3>
<p><i>read-write, yes-no</i> <br/> Whether the internal clock is running. This can be explicitly set, and is automatically started by setting <i>clock/date</i> or <i>clock/udate</i> or by starting a mission with <i>mission/easystart</i> or <i>mission/frequency</i></p>
<p>The main reason to stop the clock is to conserve the internal battery. The clock cannot be stopped during a mission, and the clock is essential for a mission.</p> <h3>clock/udate</h3>
<p><i>read-write, unsigned integer</i> <br/> A numeric representation of <i>clock/date</i> <br/> The number of seconds in UNIX time (since Jan 1, 1970).</p> <h3>histogram/counts.0 ... histogram/counts.62 histogram/counts.ALL</h3>
<p><i>read-only, unsigned integer</i> <br/> The number of samples in the current mission whose temperature fell within the <i>histogram/temperature</i> to <i>histogram/temperature+histogram/gap</i> range.</p> <h3>histogram/elements</h3>
<p><i>read-only, unsigned integer</i> <br/> The number of bins in the histogram. Always 63.</p> <h3>histogram/gap</h3>
<p><i>read-only, floating point</i> <br/> The size of the histogram bin. Depends on the Thermochron version ( <i>about/version</i> ) and is usually 4 times <i>about/resolution</i></p>
<p>Given in the current temperatature scale.</p> <h3>histogram/temperature.0 ... histogram/temperature.62 histogram/temperature.ALL</h3>
<p><i>read-only, floating point</i> <br/> Lower limit of the temperature range for the corresponding histogram bin. In the current temperature scale.</p> <h3>log/date.0 ... log/date.2047 log/date.ALL</h3>
<p><i>read-only, ascii</i> <br/> Date that the corresponding <i>log/temperature</i> was taken, in ascii format. (See <i>clock/date</i> for more on the format). The number of valid entries is actually <i>log/elements</i> since the log may not be full.</p>
<p><i>mission/samples</i> gives the total number of samples that have been taken but there is only room in the log for 2048 entries. Once the log is full, <i>mission/rollover</i> determines the Thermochron's behavior.</p>
<p>If <i>mission/rollover</i> is false(0), the log will hold the <b>first</b> 2048 samples and <i>log/date.0</i> will always be the same as <i>mission/date</i></p>
<p>If <i>mission/rollover</i> is true (1) then the log will hold the <b>last</b> 2048 samples and the entries will be shifted down with each new sample.</p>
<p>Note the <i>OWFS</i> code &quot;untwists&quot; the rollover behavior. The data will always be a linear array of earliest to latest.</p>
<p><i>ALL</i> is the all data elements comma separated.</p> <h3>log/elements</h3>
<p><i>read-only, unsigned integer</i> <br/> Number of valid entries in the log. <i>OWFS</i> offers the full 2048 values in the log memory, but not that many samples may yet have been taken. <i>log/elements</i> will range from 0 to 2048 and always be less than or equal to <i>mission/samples</i></p> <h3>log/temperature.0 ... log/temperature.2047 log/temperature.ALL</h3>
<p><i>read-write, floating point</i> <br/> The temperature readings (in the current temperature scale) that correspond to the <i>log/date</i> sample. See <i>log/date</i> for details on the indexing scheme and rollover behavior.</p> <h3>log/udate.0 ... log/udate.2047 log/udate.ALL</h3>
<p><i>read-write, unsigned integer</i> <br/> A numeric representation of <i>log/date</i> <br/> The number of seconds in UNIX time (since Jan 1, 1970).</p> <h3>memory</h3>
<p><i>read-write, binary</i> <br/> User available storage space. 512 bytes. Can also be accessed as 16 pages of 32 bytes with the <i>pages/page.x</i> properties.</p> <h3>overtemp/count.0 ... overtemp/count.11 overtemp/count.ALL</h3> <h3>undertemp/count.0 ... undertemp/count.11 undertemp/count.ALL</h3>
<p><i>read-only, unsigned integer</i> <br/> Number of sampling periods that the Thermochron stayed out of range during a mission. Each sampling period is <i>mission/frequency</i> minutes long.</p> <h3>overtemp/end.0 ... overtemp/end.11 overtemp/end.ALL</h3> <h3>undertemp/end.0 ... undertemp/end.11 undertemp/end.ALL</h3>
<p><i>read-only, ascii</i> <br/> End of time that the Thermochron went out of range during the current mission. See <i>clock/date</i> for format.</p>
<p>Each period can be up to 255 samples in length, and span the time <i>overtemp/date</i> to <i>overtemp/end</i> ( or <i>undertemp/date</i> to <i>undertemp/end</i> ).</p> <h3>overtemp/date.0 ... overtemp/date.11 overtemp/date.ALL</h3> <h3>undertemp/date.0 ... undertemp/date.11 undertemp/date.ALL</h3>
<p><i>read-only, ascii</i> <br/> Time that the Thermochron went out of range during the current mission. See <i>clock/date</i> for format.</p> <h3>overtemp/elements</h3> <h3>undertemp/elements</h3>
<p><i>read-only, unsigned integer</i> <br/> Number of entries (0 to 12) in the <i>overtemp</i> or <i>undertemp</i> array.</p> <h3>overtemp/temperature</h3> <h3>undertemp/temperature</h3>
<p><i>read-write, floating point</i> <br/> Temperature limit to trigger alarm and error log. <i>overtemp/temperature</i> gives upper limit and <i>undertemp/temperature</i> gives lower limit. <br/> In current temperature scale.</p> <h3>overtemp/udate.0 ... overtemp/udate.11 overtemp/udate.ALL</h3> <h3>undertemp/udate.0 ... undertemp/udate.11 undertemp/udate.ALL</h3>
<p><i>read-only, unsigned integer</i> <br/> A numeric representation of <i>overtemp/date</i> or <i>undertemp/date</i> <br/> The number of seconds in UNIX time (since Jan 1, 1970).</p> <h3>pages/page.0 ... pages/page.15 pages/page.ALL</h3>
<p><i>read-write, binary</i> <br/> Memory is split into 16 pages of 32 bytes each. User available. The log memory, register banks and histogram data area are all separate from this memory area. <br/> <i>ALL</i> is an aggregate of the pages. Each page is accessed sequentially.</p> <h3>temperature</h3>
<p><i>read-only, floating point</i> <br/> Last temperature explicitly requested. Only available when the mission is not in progress. Value returned in in the current temperature scale.</p> <h2>STANDARD PROPERTIES</h2> <h3>address</h3> <h3>r_address</h3>
<p><i>read-only, ascii</i> <br/> The entire 64-bit unique ID. Given as upper case hexadecimal digits (0-9A-F). <br/> <i>address</i> starts with the <i>family</i> code <br/> <i>r address</i> is the <i>address</i> in reverse order, which is often used in other applications and labeling.</p> <h3>crc8</h3>
<p><i>read-only, ascii</i> <br/> The 8-bit error correction portion. Uses cyclic redundancy check. Computed from the preceding 56 bits of the unique ID number. Given as upper case hexadecimal digits (0-9A-F).</p> <h3>family</h3>
<p><i>read-only, ascii</i> <br/> The 8-bit family code. Unique to each <i>type</i> of device. Given as upper case hexadecimal digits (0-9A-F).</p> <h3>id</h3> <h3>r_id</h3>
<p><i>read-only, ascii</i> <br/> The 48-bit middle portion of the unique ID number. Does not include the family code or CRC. Given as upper case hexadecimal digits (0-9A-F). <br/> <i>r id</i> is the <i>id</i> in reverse order, which is often used in other applications and labeling.</p> <h3>locator</h3> <h3>r_locator</h3>
<p><i>read-only, ascii</i> <br/> Uses an extension of the 1-wire design from iButtonLink company that associated 1-wire physical connections with a unique 1-wire code. If the connection is behind a <b>Link Locator</b> the <i>locator will show a unique 8-byte number (16 character hexadecimal) starting with family code FE.</i> <br/> If no <b>Link Locator</b> is between the device and the master, the <i>locator</i> field will be all FF. <br/> <i>r locator</i> is the <i>locator</i> in reverse order.</p> <h3>present (DEPRECATED)</h3>
<p><i>read-only, yes-no</i> <br/> Is the device currently <i>present</i> on the 1-wire bus?</p> <h3>type</h3>
<p><i>read-only, ascii</i> <br/> Part name assigned by Dallas Semi. E.g. <i>DS2401</i> Alternative packaging (iButton vs chip) will not be distiguished.</p> <h2>ALARMS</h2>
<p>None.</p> <h2>DESCRIPTION</h2> <h3>1-Wire</h3>
<p><i>1-wire</i> is a wiring protocol and series of devices designed and manufactured by Dallas Semiconductor, Inc. The bus is a low-power low-speed low-connector scheme where the data line can also provide power.</p>
<p>Each device is uniquely and unalterably numbered during manufacture. There are a wide variety of devices, including memory, sensors (humidity, temperature, voltage, contact, current), switches, timers and data loggers. More complex devices (like thermocouple sensors) can be built with these basic devices. There are also 1-wire devices that have encryption included.</p>
<p>The 1-wire scheme uses a single <i>bus master</i> and multiple <i>slaves</i> on the same wire. The bus master initiates all communication. The slaves can be individually discovered and addressed using their unique ID.</p>
<p>Bus masters come in a variety of configurations including serial, parallel, i2c, network or USB adapters.</p> <h3>OWFS design</h3>
<p><i>OWFS</i> is a suite of programs that designed to make the 1-wire bus and its devices easily accessible. The underlying principle is to create a virtual filesystem, with the unique ID being the directory, and the individual properties of the device are represented as simple files that can be read and written.</p>
<p>Details of the individual slave or master design are hidden behind a consistent interface. The goal is to provide an easy set of tools for a software designer to create monitoring or control applications. There are some performance enhancements in the implementation, including data caching, parallel access to bus masters, and aggregation of device communication. Still the fundamental goal has been ease of use, flexibility and correctness rather than speed.</p> <h3>DS1921 Thermochron</h3>
<p>The <b>DS1921 (3)</b> is an iButton device with many intriguing functions. Essentially it monitors temperature, giving both a log of readings, and a histogram of temperature ranges. The specification is somewhat complex, but OWFS hides many of the implementation details.</p>
<p>While on a <i>mission</i> the <b>DS1921 (3)</b> records temperature readings in a 2048-sample log and adds them to a 62-bin histogram.</p> <h2>ADDRESSING</h2>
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
<p>http://pdfserv.maxim-ic.com/en/ds/DS2438.pdf <br/> http://pdfserv.maxim-ic.com/en/an/humsensor.pdf</p> <h2>SEE ALSO</h2> <h3>Programs</h3>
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
