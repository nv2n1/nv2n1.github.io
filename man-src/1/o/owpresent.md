---
title: "owpresent(1)"
name: "owpresent"
section: "1"
letter: "o"
url: "/docs/linux/man/1-owpresent/"
description: "owdir, owread, owwrite, owget, owexist, owpresent – lightweight owserver access"
---

<p>owdir, owread, owwrite, owget, owexist, owpresent – lightweight owserver access</p> <h2>SYNOPSIS</h2>
<h3>Minimal options</h3><p>owdir -s [host:]port [directory] owread -s [host:]port filepath owwrite -s [host:]port filepath value owget -s [host:]port [directory] | filepath</p><h3>Server discovery</h3><p>owdir --autoserver [directory] owread --autoserver filepath owwrite --autoserver filepath value owget --autoserver [directory] | filepath</p><h3>Full options</h3><p>owdir -q --quiet -f --format f[.]i[[.]c] ] [ --dir ] -s [host:]port [directory] [directory2 ...]</p><p>owread -q --quiet -C --celsius -K --kelvin -F --fahrenheit -R --rankine [ --hex ] [ --start= offset ] [ --size= bytes ] -s [host:]port filepath [filepath2 ...]</p><p>owwrite -q --quiet -C --celsius -K --kelvin -F --fahrenheit -R --rankine [ --hex ] [ --start= offset ] -s [host:]port filepath value [filepath2 value2 ...]</p><p>owget -q --quiet -f --format f[.]i[[.]c] -C --celsius -K --kelvin -F --fahrenheit -R --rankine [ --hex ] [ --start= offset ] [ --size= bytes ] [ --dir ] -s [host:]port [directory] | filepath</p><h3>Version</h3><p>owdir -V --version owread -V --version owwrite -V --version owget -V --version</p><h3>Help</h3><p>owdir -h | --help owread -h | --help owwrite -h | --help owget -h | --help</p><h2>DESCRIPTION</h2> <h3>1-Wire</h3>
<p><i>1-wire</i> is a wiring protocol and series of devices designed and manufactured by Dallas Semiconductor, Inc. The bus is a low-power low-speed low-connector scheme where the data line can also provide power.</p>
<p>Each device is uniquely and unalterably numbered during manufacture. There are a wide variety of devices, including memory, sensors (humidity, temperature, voltage, contact, current), switches, timers and data loggers. More complex devices (like thermocouple sensors) can be built with these basic devices. There are also 1-wire devices that have encryption included.</p>
<p>The 1-wire scheme uses a single <i>bus master</i> and multiple <i>slaves</i> on the same wire. The bus master initiates all communication. The slaves can be individually discovered and addressed using their unique ID.</p>
<p>Bus masters come in a variety of configurations including serial, parallel, i2c, network or USB adapters.</p> <h3>OWFS design</h3>
<p><i>OWFS</i> is a suite of programs that designed to make the 1-wire bus and its devices easily accessible. The underlying principle is to create a virtual filesystem, with the unique ID being the directory, and the individual properties of the device are represented as simple files that can be read and written.</p>
<p>Details of the individual slave or master design are hidden behind a consistent interface. The goal is to provide an easy set of tools for a software designer to create monitoring or control applications. There are some performance enhancements in the implementation, including data caching, parallel access to bus masters, and aggregation of device communication. Still the fundamental goal has been ease of use, flexibility and correctness rather than speed.</p> <h3>OWSHELL programs</h3>
<p><b>owdir owread owwrite</b> and <b>owget</b> are collectively called the <b>owshell</b> programs. They allow lightweight access to an <b>owserver (1)</b> for use in command line scripts.</p>
<p>Unlike <b>owserver (1) owhttpd (1) owftpd (1) owhttpd (1)</b> there is not persistent connection with the 1-wire bus, no caching and no multithreading. Instead, each program connects to a running <b>owserver (1)</b> and performs a quick set of queries.</p>
<p><b>owserver (1)</b> performs the actual 1-wire connection (to physical 1-wire buses or other <b>owserver</b> programs), performs concurrency locking, caching, and error collection.</p>
<p><b>owshell</b> programs are intended for use in command line scripts. An alternative approach is to mount an <b>owfs (1)</b> filesystem and perform direct file lists, reads and writes.</p> <h3>owdir</h3>
<p><b>owdir</b> performs a <i>directory</i> listing. With no argument, all the devices on the main 1-wire bus will be listed. Given the name of a 1-wire device, the available properties will be listed. It is the equivalent of</p>
<dl> 
 
<dd><i>ls directory</i></dd>
</dl>
<p>in the <b>owfs (1)</b> filesystem.</p> <h3>owread</h3>
<p><b>owread</b> obtains for value of a 1-wire device property. e.g. 28.0080BE21AA00/temperature gives the DS18B20 temperature. It is the equivalent of</p>
<dl> 
 
<dd><i>cat filepath</i></dd>
</dl>
<p>in the <b>owfs (1)</b> filesystem.</p> <h3>owwrite</h3>
<p><b>owwrite</b> performs a change of a property, changing a 1-wire device setting or writing to memory. It is the equivalent of</p>
<dl> 
 
<dd><i>echo value &gt; filepath</i></dd>
</dl>
<p>in the <b>owfs (1)</b> filesystem.</p> <h3>owget</h3>
<p><b>owget (1)</b> is a convenience program, combining the function of <b>owdir (1)</b> and <b>owread (1)</b> by first trying to read the argument as a directory, and if that fails as a 1-wire property.</p> <h2>STANDARD OPTIONS</h2> <h3>--autoserver</h3>
<p>Find an <i>owserver</i> using the Service Discovery protocol. Essentially Apple's Bonjour (aka zeroconf). Only the first <i>owserver</i> will be used, and that choice is probably arbitrary.</p> <h3>-s [host:]port</h3>
<p>Connect via tcp (network) to an <i>owserver</i> process that is connected to a physical 1-wire bus. This allows multiple processes to share the same bus. The <i>owserver</i> process can be local or remote.</p>
<p>If the server option is not specified, the default is the local machine and the IANA allocated default port of 4304. Thus &quot;-s localhost:4304&quot; is the equivalent.</p>  <h2>--hex</h2>
<p>Hexadecimal mode. For reading data, each byte of character will be displayed as two characrters 0-9ABCDEF. Most useful for reading memory locations. No spaces between data.</p>
<p>Writing data in hexadecimal mode just means that the data should be given as one long hexadecimal string.</p> <h2>--start=offset</h2>
<p>Read or write memory locations starting at the offset byte rather than the beginning. An offset of 0 means the beginning (and is the default).</p> <h2>--size=bytes</h2>
<p>Read up to the specified number of bytes of a memory location.</p> <h2>HELP OPTIONS</h2> <h3>-h --help</h3>
<p>Shows (this) basic summary of options.</p> <h3>-V --version</h3>
<p><i>Version</i> of this program.</p> <h2>DISPLAY OPTIONS</h2> <h3>--dir</h3>
<p>Modify the display of directories to indicate which entries are also directories. A directory member will have a trailing '/' if it is a directory itself. This aids recursive searches.</p> <h3>-f --format f[.]i[[.]c]</h3>
<p>Display format for the 1-wire devices. Each device has a 8 byte address, consisting of:</p>
<dl> 
<dt><i>f</i></dt> 
<dd>family code, 1 byte</dd> 
<dt><i>i</i></dt> 
<dd>ID number, 6 bytes</dd> 
<dt><i>c</i></dt> 
<dd>CRC checksum, 1 byte</dd>
</dl>
<p>Possible formats are <i>f.i</i> (default, 01.A1B2C3D4E5F6), <i>fi fic f.ic f.i.c</i> and <i>fi.c</i></p>
<p>All formats are accepted as input, but the output will be in the specified format.</p> <h2>EXAMPLE</h2>
<dl> 
<dt>owdir -s 3000 --format fic</dt> 
<dd>Get the device listing (full 16 hex digits, no dots) from the local <i>owserver</i> at port 3000</dd> 
<dt>owread -F --autoserver 51.125499A32000/typeK/temperature</dt> 
<dd>Read temperature from the DS2751-based thermocouple on an auto-discovered <i>owserver</i> Temperature in fahrenheit.</dd> 
<dt>owwrite -s 10.0.1.2:3001 32.000800AD23110/pages/page.1 &quot;Passed&quot;</dt> 
<dd>Connect to a OWFS server process ( <i>owserver</i> ) that was started on another machine at tcp port 3001 and write to the memory of a DS2780</dd>
</dl> <h2>SEE ALSO</h2> <h3>Programs</h3>
<p><b>owfs (1) owhttpd (1) owftpd (1) owserver (1)</b> <b>owdir (1) owread (1) owwrite (1) owpresent (1)</b> <b>owtap (1)</b></p> <h3>Configuration and testing</h3>
<p><b>owfs (5) owtap (1) owmon (1)</b></p> <h3>Language bindings</h3>
<p><b>owtcl (3) owperl (3) owcapi (3)</b></p> <h3>Clocks</h3>
<p><b>DS1427 (3) DS1904(3) DS1994 (3) DS2404 (3) DS2404S (3) DS2415 (3) DS2417 (3)</b></p> <h3>ID</h3>
<p><b>DS2401 (3) DS2411 (3) DS1990A (3)</b></p> <h3>Memory</h3>
<p><b>DS1982 (3) DS1985 (3) DS1986 (3) DS1991 (3) DS1992 (3) DS1993 (3) DS1995 (3) DS1996 (3) DS2430A (3) DS2431 (3) DS2433 (3) DS2502 (3) DS2506 (3) DS28E04 (3) DS28EC20 (3)</b></p> <h3>Switches</h3>
<p><b>DS2405 (3) DS2406 (3) DS2408 (3) DS2409 (3) DS2413 (3) DS28EA00 (3)</b></p> <h3>Temperature</h3>
<p><b>DS1822 (3) DS1825 (3) DS1820 (3) DS18B20 (3) DS18S20 (3) DS1920 (3) DS1921 (3) DS1821 (3) DS28EA00 (3) DS28E04 (3)</b></p> <h3>Humidity</h3>
<p><b>DS1922 (3)</b></p> <h3>Voltage</h3>
<p><b>DS2450 (3)</b></p> <h3>Resistance</h3>
<p><b>DS2890 (3)</b></p> <h3>Multifunction (current, voltage, temperature)</h3>
<p><b>DS2436 (3) DS2437 (3) DS2438 (3) DS2751 (3) DS2755 (3) DS2756 (3) DS2760 (3) DS2770 (3) DS2780 (3) DS2781 (3) DS2788 (3) DS2784 (3)</b></p> <h3>Counter</h3>
<p><b>DS2423 (3)</b></p> <h3>LCD Screen</h3>
<p><b>LCD (3) DS2408 (3)</b></p> <h3>Crypto</h3>
<p><b>DS1977 (3)</b></p> <h3>Pressure</h3>
<p><b>DS2406 (3) -- TAI8570</b></p> <h2>AVAILABILITY</h2>
<p>http://www.owfs.org</p> <h2>AUTHOR</h2>
<p>Paul Alfille (paul.alfille@gmail.com)</p>
