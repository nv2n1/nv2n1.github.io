---
title: "owtcl(3)"
name: "owtcl"
section: "3"
letter: "o"
url: "/docs/linux/man/3-owtcl/"
description: "Owtcl – OWFS library access commands for Tcl"
---

<p>Owtcl – OWFS library access commands for Tcl</p> <h2>SYNOPSIS</h2>
<p>package require ow</p><p>ow option ?arg ...?</p><p>::OW::init interface ?interface ...? ?arg ...? ::OW::finish ::OW::isconnect ::OW::get ?path? ?arg ...? ::OW::put path ?value? ::OW::isdirectory path ::OW::isdir path ::OW::exists path</p><h2>DESCRIPTION</h2> <h3>1-Wire</h3>
<p><i>1-wire</i> is a wiring protocol and series of devices designed and manufactured by Dallas Semiconductor, Inc. The bus is a low-power low-speed low-connector scheme where the data line can also provide power.</p>
<p>Each device is uniquely and unalterably numbered during manufacture. There are a wide variety of devices, including memory, sensors (humidity, temperature, voltage, contact, current), switches, timers and data loggers. More complex devices (like thermocouple sensors) can be built with these basic devices. There are also 1-wire devices that have encryption included.</p>
<p>The 1-wire scheme uses a single <i>bus master</i> and multiple <i>slaves</i> on the same wire. The bus master initiates all communication. The slaves can be individually discovered and addressed using their unique ID.</p>
<p>Bus masters come in a variety of configurations including serial, parallel, i2c, network or USB adapters.</p> <h3>OWFS design</h3>
<p><i>OWFS</i> is a suite of programs that designed to make the 1-wire bus and its devices easily accessible. The underlying principle is to create a virtual filesystem, with the unique ID being the directory, and the individual properties of the device are represented as simple files that can be read and written.</p>
<p>Details of the individual slave or master design are hidden behind a consistent interface. The goal is to provide an easy set of tools for a software designer to create monitoring or control applications. There are some performance enhancements in the implementation, including data caching, parallel access to bus masters, and aggregation of device communication. Still the fundamental goal has been ease of use, flexibility and correctness rather than speed.</p> <h3>owtcl</h3>
<p><b>owtcl (3)</b> is a Tcl extension that provides an interface to OWFS. The underlying interface to the 1-wire bus is identical to <b>owfs (1)</b> (filesystem view) and <b>owhttpd (1)</b> web server interface. Only the top layer has been modified to return native Tcl data.</p> <h2>COMMANDS</h2>
<p>Performs one of several operations, depending on <i>option</i>. The legal <i>option</i>s (which may be abbreviated) are:</p>
<dl> 
<dt><b>ow open </b><i>arg ...</i></dt> 
<dd>Connect to 1-wire adapter or <i>owserver</i>. <i>arg ...</i> defines a way of connection to the 1-wire bus. <br/> The full set of initialization args is extensive. They correspond roughly to the command line args of <b>owfs (1)</b> <b>owhttpd (1)</b> and <b>owftpd (1)</b>  </dd> 
<dt><b>ow close</b></dt> 
<dd>Close connection to 1-wire bus or owserver.  </dd> 
<dt><b>ow version</b> ?<i>-list</i>?</dt> 
<dd>Return version of the owtcl and owlib/  </dd> 
<dt><b>ow opened</b></dt> 
<dd>Return 1 if connected to 1-wire adapter or <i>owserver</i>, otherwise 0.  </dd> 
<dt><b>ow error</b> <i>level</i> <i>value</i></dt> 
<dd>Set debug options. See <b>owfs (5)</b>  </dd> 
<dt><b>ow error</b> <i>print</i> <i>value</i></dt> 
<dd>Set debug options. See <b>owfs (5)</b>  </dd> 
<dt><b>ow get</b> <i>path</i> ?<i>-list</i>?</dt> 
<dd>Returns contents of OWFS directory as the list if path contains name OWFS directory. If path is name of OWFS file, returns of contents of this file. For files *.ALL returns a values list.   </dd> 
<dt><b>ow put </b><i>path </i><i>value</i></dt> 
<dd>Puts <i>value</i> in OWFS file indicated in <i>path</i>. For files *.ALL use a value list.  </dd> 
<dt><b>ow isdirectory </b><i>path</i></dt> 
<dd>If <i>path</i> is the directory return 1. Otherwise return 0.  </dd> 
<dt><b>ow isdir </b><i>path</i></dt> 
<dd>Synonym of <b>ow isdirectory</b>  </dd> 
<dt><b>ow set </b><i>path</i></dt> 
<dd>Creates a new <b>ow</b>-like command with root in the <i>path</i>. A new command allows options <i>get</i>, <i>put</i>, <i>isdirectory</i>, <i>isdir</i> and <i>set</i>.   </dd>
</dl> <h2>LOW-LEVEL COMMANDS</h2>
<p>The following low-level commands are possible:</p>
<dl> 
<dt><b>::OW::init </b><i>interface </i>?<i>interface ...</i>? ?<i>arg ...</i>?</dt> 
<dd>Connect to 1-wire adapter or <i>owserver</i>. <i>interface</i> and <i>arg ...</i> defines a way of connection to the 1-wire bus. <br/> The full set of initialization options is extensive. They correspond roughly to the command line options of ,B owfs (1) <b>owhttpd (1)</b> and <b>owftpd (1)</b>  </dd> 
<dt><b>::OW::finish</b></dt> 
<dd>Close connection to 1-wire bus or owserver.  </dd> 
<dt><b>::OW::isconnect</b></dt> 
<dd>Return 1 if connected to 1-wire adapter or <i>owserver</i>, otherwise 0.  </dd> 
<dt><b>::OW::get </b>?<i>path</i>? ?<i>-list</i>?</dt> 
<dd>Returns contents of OWFS directory as the list if path contains name OWFS directory. If path is name of OWFS file, returns of contents of this file. For files *.ALL returns a values list. If path is not defined, contents of root OWFS directory come back.  </dd> 
<dt><b>::OW::put </b><i>path </i>?<i>value</i>?</dt> 
<dd>Puts <i>value</i> in OWFS file indicated in <i>path</i>. For files *.ALL use a value list. If /fIvalue is not defined, puts a empty string.  </dd> 
<dt><b>::OW::isdirectory </b><i>path</i></dt> 
<dd>If <i>path</i> is the directory - return 1. Otherwise return 0.  </dd> 
<dt><b>::OW::isdir </b><i>path</i></dt> 
<dd>Synonym of <b>::OW::isdirectory</b>  </dd> 
<dt><b>::OW::exists </b><i>path</i></dt> 
<dd>If <i>path</i> is exists - return 1. Otherwise return 0.  </dd>
</dl> <h2>EXAMPLE</h2> <pre>package require ow
ow open -d /dev/ttyS0 -t 60
set save_templow [ow get /28.86BF80000000/templow]
ow put /28.86BF80000000/templow 10
set room_sensor [ow set /28.86BF80000000]
$room_sensor put temphigh 50
set room_temp [$room_sensor set temperature]
set current_temp [$room_temp get]</pre>  <h2>SEE ALSO</h2> <h3>Programs</h3>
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
<p>Serg Oskin (serg@oskin.ru)</p>
