---
title: "owfs.conf(5)"
name: "owfs-conf"
section: "5"
letter: "o"
url: "/docs/linux/man/5-owfs-conf/"
description: "owfs.conf – owfs programs configuration file"
---

<p><b>owfs.conf</b> - owfs programs configuration file</p> <h2>SYNOPSIS</h2>
<p>An OWFS configuration file is specified on the command line:</p><dl> 
<dt><b>owfs -c config_file [other options]</b></dt> 
<dd>The file name is arbitrary, there is no default configuration file used.</dd>
</dl><h2>USAGE</h2>
<p>A configuration file can be invoked for any of the OWFS programs ( <b>owfs (1) owhttpd (1) owserver (1) owftpd (1)</b> ) or any of the language bindings ( <b>owperl (1) owcapi (1) owtcl (1) owphp owpython</b> ) to set command line parameters.</p> <h2>SYNTAX</h2>
<p>Similar to Unix shell script or perl syntax</p>
<dl> 
<dt>Comments</dt> 
<dd># Any <i>#</i> marks the start of a comment <br/> # blank lines are ignored  </dd> 
<dt>Options</dt> 
<dd><b>option</b> # some options (like 'foreground') take no values <br/> <b>option = value</b> # other options need a value <br/> <b>option value</b> # '=' can be omitted if whitespace separates <br/> <b>Option</b> # Case is ignored (for options, not values) <br/> <b>opt</b> # non-ambiguous abbreviation allowed <br/> <b>-opt --opt</b> # hyphens ignored</dd> 
<dt><i>owserver</i></dt> 
<dd><b>server:</b> opt = value # only <i>owserver</i> effected by this line <br/> <b>! server:</b> opt = value # <i>owserver</i> NOT effected by this line</dd> 
<dt><i>owhttpd</i></dt> 
<dd><b>http:</b> opt = value # only <i>owhttpd</i> effected by this line <br/> <b>! http:</b> opt = value # <i>owhttpd</i> NOT effected by this line</dd> 
<dt><i>owftpd</i></dt> 
<dd><b>ftp:</b> opt = value # only <i>owftpd</i> effected by this line <br/> <b>! ftp:</b> opt = value # <i>owftpd</i> NOT effected by this line</dd> 
<dt><i>owfs</i></dt> 
<dd><b>owfs:</b> opt = value # only <i>owfs</i> effected by this line <br/> <b>! owfs:</b> opt = value # <i>owfs</i> NOT effected by this line</dd> 
<dt>Limits</dt> 
<dd># maximum line length of 250 characters <br/> # no limit on number of lines</dd>
</dl> <h2>DESCRIPTION</h2> <h3>1-Wire</h3>
<p><i>1-wire</i> is a wiring protocol and series of devices designed and manufactured by Dallas Semiconductor, Inc. The bus is a low-power low-speed low-connector scheme where the data line can also provide power.</p>
<p>Each device is uniquely and unalterably numbered during manufacture. There are a wide variety of devices, including memory, sensors (humidity, temperature, voltage, contact, current), switches, timers and data loggers. More complex devices (like thermocouple sensors) can be built with these basic devices. There are also 1-wire devices that have encryption included.</p>
<p>The 1-wire scheme uses a single <i>bus master</i> and multiple <i>slaves</i> on the same wire. The bus master initiates all communication. The slaves can be individually discovered and addressed using their unique ID.</p>
<p>Bus masters come in a variety of configurations including serial, parallel, i2c, network or USB adapters.</p> <h3>OWFS design</h3>
<p><i>OWFS</i> is a suite of programs that designed to make the 1-wire bus and its devices easily accessible. The underlying principle is to create a virtual filesystem, with the unique ID being the directory, and the individual properties of the device are represented as simple files that can be read and written.</p>
<p>Details of the individual slave or master design are hidden behind a consistent interface. The goal is to provide an easy set of tools for a software designer to create monitoring or control applications. There are some performance enhancements in the implementation, including data caching, parallel access to bus masters, and aggregation of device communication. Still the fundamental goal has been ease of use, flexibility and correctness rather than speed.</p> <h3>Configuration</h3>
<p><b>owfs.conf (5)</b> allows a uniform set of command line parameters to be set.</p>
<p>Not all OWFS programs use the same command line options, but the non-relevant ones will be ignored.</p>
<p>Command line and configuration options can mixed. They will be invoked in the order presented. Left to right for the command line. Top to bottom for the configuration file.</p>
<p>Configuration files can call other configuration files. There is an arbitrary depth of 5 levels to prevent infinite loops. More than one configuration file can be specified.</p> <h2>SAMPLE</h2>
<dl> 
<dt>Here is a sample configuration file with all the possible parameters included.</dt> 
<dd># <b>Sources</b> <br/> <i>device</i> = /dev/ttyS0 # serial port: DS9097U DS9097 ECLO or LINK <br/> <i>device</i> = /dev/i2c-0 # i2c port: DS2482-100 or DS2482-800 <br/> <i>usb</i> # USB device: DS9490 PuceBaboon <br/> <i>usb</i> = 2 # Second DS9490 <br/> <i>usb</i> = all # All DS9490s <br/> <i>altUSB</i> # Willy Robison's tweaks <br/> <i>LINK</i> = /dev/ttyS0 # serial LINK in ascii mode <br/> <i>LINK</i> = [address:]port # LINK-HUB-E (tcp access) <br/> <i>HA7</i> # HA7Net autodiscovery mode <br/> <i>HA7</i> = address[:port] # HA7Net at tcp address (port 80) <br/> <i>etherweather</i> = address[:port] # Etherweather device <br/> <i>server</i> = [address:]port # <b>owserver</b> tcp address <br/> <i>FAKE</i> = 10,1B # Random simulated device with family codes (hex) <br/> <i>TESTER</i> = 28,3E # Predictable simulated device with family codes <br/> # <br/> # <b>Sinks</b> <br/> # # <b>owfs</b> specific <br/> <i>mountpoint</i> = filelocation # <i>FUSE</i> mount point <br/> <i>allow_other #</i> Short hand for <i>FUSE</i> mount option &quot; <br/> # # <b>owhttpd owserver owftpd</b> specific <br/> <i>port</i> = [address:]port # tcp out port <br/> # <br/> # <b>Temperature scales</b> <br/> <i>Celsius</i> # default <br/> <i>Fahrenheit</i> <br/> <i>Kelvin</i> <br/> <i>Rankine</i> <br/> # <br/> # <b>Timeouts (all in seconds)</b> <br/> # cache for values that change on their own <br/> <i>timeout_volatile</i> = value # seconds &quot;volatile&quot; values remain in cache <br/> # cache for values that change on command <br/> <i>timeout_stable</i> = value # seconds &quot;stable&quot; values remain in cache <br/> # cache for directory lists (non-alarm) <br/> <i>timeout_directory</i> = value # seconds &quot;directory&quot; values remain in cache <br/> # cache for 1-wire device location <br/> <i>timeout_presence</i> = value # seconds &quot;device presence&quot; (which bus) <br/> <i>timeout_serial</i> = value # seconds to wait for serial response <br/> <i>timeout_usb</i> = value # seconds to wait for USB response <br/> <i>timeout_network</i> = value # seconds to wait for tcp/ip response <br/> <i>timeout_ftp</i> = value # seconds inactivity before closing ftp session <br/> # <br/> # <b>Process control</b> <br/> <i>configuration</i> = filename # file (like this) of program options <br/> <i>pid_file</i> = filename # file to store PID number <br/> <i>foreground</i> <br/> <i>background</i> # default <br/> <i>readonly</i> # prevent changing 1-wire device contents <br/> <i>write</i> # default <br/> <i>error_print</i> = 0-3 # 0-mixed 1-syslog 2-stderr 3-suppressed <br/> <i>error_level</i> = 0-9 # increasing noise <br/> # <br/> # <b>zeroconf / Bonjour</b> <br/> <i>zero</i> # turn on zeroconf announcement (default) <br/> <i>nozero</i> # turn off zeroconf announcement <br/> <i>announce</i> = name # name of announced service (optional) <br/> <i>autoserver</i> # Add owservers descovered by zeroconf/Bonjour <br/> <i>noautoserver</i> # Don't use zeroconf/Bonjour owservers (default) <br/> # <br/> # <b>tcp persistence</b> <br/> <i>timeout_persistent_low</i> = 600 # minimum time a persistent socket will stay open <br/> <i>timeout_persistent_high</i> = 3600 # max time an idle client socket will stay around <br/> # <br/> # <b>Display</b> <br/> <i>format</i> = f[.]i[[.]c] # 1-wire address <i>f</i> amily <i>i</i> d code <i>c</i> rc <br/> # <br/> # <b>Cache</b> <br/> <i>cache_size</i> = 1000000 # maximum cache size (in bytes) or 0 for no limit (default 0) # <br/> # <b>Information</b> <br/> # (silly in a configuration file) <br/> <i>version</i> <br/> <i>help</i> <br/> <i>morehelp</i></dd>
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
