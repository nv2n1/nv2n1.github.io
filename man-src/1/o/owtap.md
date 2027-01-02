---
title: "owtap(1)"
name: "owtap"
section: "1"
letter: "o"
url: "/docs/linux/man/1-owtap/"
description: "owtap – Packet sniffer for the owserver protocol"
---

<p><b>owtap</b> - Packet sniffer for the owserver protocol</p> <h2>SYNOPSIS</h2>
<pre><code>owtap -p owtap-tcp-port -s owserver-tcp-port</code></pre><h2>DESCRIPTION</h2> <h3>1-Wire</h3>
<p><i>1-wire</i> is a wiring protocol and series of devices designed and manufactured by Dallas Semiconductor, Inc. The bus is a low-power low-speed low-connector scheme where the data line can also provide power.</p>
<p>Each device is uniquely and unalterably numbered during manufacture. There are a wide variety of devices, including memory, sensors (humidity, temperature, voltage, contact, current), switches, timers and data loggers. More complex devices (like thermocouple sensors) can be built with these basic devices. There are also 1-wire devices that have encryption included.</p>
<p>The 1-wire scheme uses a single <i>bus master</i> and multiple <i>slaves</i> on the same wire. The bus master initiates all communication. The slaves can be individually discovered and addressed using their unique ID.</p>
<p>Bus masters come in a variety of configurations including serial, parallel, i2c, network or USB adapters.</p> <h3>OWFS design</h3>
<p><i>OWFS</i> is a suite of programs that designed to make the 1-wire bus and its devices easily accessible. The underlying principle is to create a virtual filesystem, with the unique ID being the directory, and the individual properties of the device are represented as simple files that can be read and written.</p>
<p>Details of the individual slave or master design are hidden behind a consistent interface. The goal is to provide an easy set of tools for a software designer to create monitoring or control applications. There are some performance enhancements in the implementation, including data caching, parallel access to bus masters, and aggregation of device communication. Still the fundamental goal has been ease of use, flexibility and correctness rather than speed.</p> <h3>owserver</h3>
<p><b>owserver (1)</b> is the backend component of the OWFS 1-wire bus control system. <b>owserver (1)</b> arbitrates access to the bus from multiple client processes. The physical bus is usually connected to a serial or USB port, and other processes connect to <b>owserver (1)</b> over network sockets (tcp port).</p>
<p>Frontend clients include a filesystem representation: <b>owfs (1)</b> , and a webserver: <b>owhttpd (1).</b> Direct language bindings are also available, e.g: <b>owperl (3).</b></p>
<p>There are also many light-weight clients that can only talk to <b>owserver (1)</b> and not to the 1-Wire bus directly. They include shell and multiple language modules (perl, Visual Basic, python,...)</p> <h3>owserver protocol</h3>
<p>All the <b>owserver (1)</b> clients use the <b>owserver protocol</b> for communication. The <b>owserver protocol</b> is a well documented tcp/ip client/server protocol. Assigned the &quot;well known port&quot; default of 4304.</p> <h3>owtap</h3>
<p><b>owtap (1)</b> is interposed between <b>owserver (1)</b> and clients, to display and help resolve communication problems. Network communication is forwarded in both directions, but a visual display is also created, with statistics and &quot;drill-down&quot; of individual packets.</p> <h2>SPECIFIC OPTIONS</h2> <h3>-p</h3>
<p>TCP port or IPaddress:port for <i>owtap</i> <br/> Other OWFS programs will access owtap via this address. (e.g. owdir -s IP:port /)</p> <h3>-s</h3>
<p>TCP port or IPaddress:port for <i>owserver</i> <br/> The tcp port (IP:port) for the &quot;upstream&quot; owserver.</p> <h2>EXAMPLE</h2>
<p>If <b>owserver (1)</b> is started: <br/> <b>owserver -p 4304 -d /dev/ttyS0</b> <br/> owserver on tcp port 4304 and connects to a physical 1-wire bus on a serial port.</p>
<p>You can directly query <b>owserver (1)</b> with <br/> <b>owdir -s 4304 /</b></p>
<p>To see the protocol in action: <br/> <b>owtap -s 4304 -p 3000</b> <br/> <b>owdir -p 3000 /</b></p>
<p>In this case <b>owtap (1)</b> is connecting to <b>owserver (1)</b> on the original port (4304) and offering a new port (3000) for clients.</p> <h2>PLATFOMS</h2>
<p><b>owtap (1)</b> is a pure <i>Tcl/TK</i> program and will run wherever <i>Tcl/TK</i> is available (Windows, Macintosh, Linux, Unix)</p> <h2>LINKS</h2> <h3>owserver protocol</h3>
<p>http://www.owfs.org/index.php?page=owserver-protocol</p> <h3>Tcl/TK</h3>
<p>http://www.tcl.tk</p> <h2>SEE ALSO</h2> <h3>Programs</h3>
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
