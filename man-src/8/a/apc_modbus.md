---
title: "apc_modbus(8)"
name: "apc_modbus"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apc_modbus/"
description: "apc_modbus – Driver for APC Smart-UPS Modbus protocol"
---

<p>apc_modbus – Driver for APC Smart-UPS Modbus protocol</p> <h2>SYNOPSIS</h2>
<p>apc_modbus -h</p><p>apc_modbus -a UPS_NAME [OPTIONS]</p><h2>SUPPORTED HARDWARE</h2>
<p>Generally this driver should work for all the APC Modbus UPS devices. Some devices might expose more than is currently supported, like multiple phases. A general rule of thumb is that APC devices (or firmware versions) released after 2010 are more likely to support Modbus than the USB HID standard.</p>
<p>Tested with the following hardware:</p>

<p>•SMT1500 (Smart-UPS 1500, Firmware 9.6)</p>

<p>•SMX750 (Smart-UPS X 750, Firmware 10.1)</p>

<p>•SMX1500 (Smart-UPS X 1500, Firmware 15.0)</p>

<p>•SMX2200 (Smart-UPS X 2200, Firmware 15.0)</p>
<p>Note that you will have to enable Modbus communication. In the front panel of the UPS, go to Advanced Menu mode, under Configuration and enable Modbus.</p>

<p><br/>
<b>Note</b></p><p>This driver was tested with Serial, TCP and USB interfaces for Modbus. Notably, the Serial ports are not available on all devices nowadays; the TCP support may require a purchase of an additional network management card; and the USB support <b>currently</b> requires a non-standard build of libmodbus (pull request against the upstream library is pending, as of at the time of this publication) as a pre-requisite to building NUT with this part of the support. For more details (including how to build the custom library and NUT with it) please see NUT PR #2063</p>
 
<p><br/>
<b>Note</b></p><p>As currently published, this driver supports reading information from the UPS. Implementation of support to write (set modifiable variables or send commands) is expected with a later release. This can impact the host shutdown routines in particular (no ability to actively tell the UPS to power off or cycle in the end). As a workaround, you can try integrating apctest (from the &quot;apcupsd&quot; project) with a &quot;Test to kill power&quot; into your late-shutdown procedure, if needed.</p>
 <h2>EXTRA ARGUMENTS</h2>
<p>This driver also supports the following optional settings:</p>
<p><b>port =</b> <i>string</i></p>
<p>Required option for all NUT drivers. Some <i>value</i> must be set, typically <b>auto</b> for drivers that handle USB connections.</p>
<p><br/>
<b>Note</b>
<br/>
This could be a device filesystem path like /dev/usb/hiddev0 but current use of libusb API precludes knowing and matching by such identifiers. They may also be inherently unreliable (dependent on re-plugging and enumeration order). At this time the actual <i>value</i> is ignored, but syntactically some <i>port</i> configuration must still be there.</p> <p>It is possible to control multiple UPS units simultaneously by running several instances of this driver, provided they can be uniquely distinguished by setting some combination of the <b>vendor</b>, <b>product</b>, <b>vendorid</b>, <b>productid</b>, <b>serial</b>, <b>bus</b> and/or <b>device</b> options detailed below. For devices or operating systems that do not provide sufficient information, the <b>allow_duplicates</b> option can be of use (limited and risky!)</p>
<p><b>vendorid =</b> <i>regex</i>, <b>productid =</b> <i>regex</i>, <b>vendor =</b> <i>regex</i>, <b>product =</b> <i>regex</i>, <b>serial =</b> <i>regex</i></p>
<p>Select a specific UPS, in case there is more than one connected via USB. Each option specifies an extended regular expression (see <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7) for more information on regular expressions), which must match the UPS’s entire respective vendor/product/serial string values (minus any surrounding whitespace), or the whole 4-digit hexadecimal code for vendorid and productid.</p><p>Try <b><a href="/docs/linux/man/8-lsusb/">lsusb</a></b>(8) or running this NUT driver with -DD command-line argument for finding out the strings to match.</p>
<p>Examples:</p>

<p>•-x vendor=&quot;Foo.Corporation.*&quot;</p>

<p>•-x vendorid=&quot;051d*&quot; (APC)</p>

<p>•-x product=&quot;.*(Smart|Back)-?UPS.*&quot;</p> <p><b>bus =</b> <i>regex</i></p>
<p>OPTIONAL, NOT RECOMMENDED.</p><p>Select a UPS on a specific USB bus or group of buses. The argument is a regular expression that must match the bus name where the UPS is connected (e.g. bus=&quot;002&quot; or bus=&quot;00[2-3]&quot;) as seen on Linux in /sys/bus/usb/devices or <b><a href="/docs/linux/man/8-lsusb/">lsusb</a></b>(8); including leading zeroes.</p>

<p><br/>
<b>Note</b>
<br/>
Bus numbers are not guaranteed by the OS to be stable across re-boots, kernel driver reloads or device re-plugging (e.g. changing visible population of USB hubs).</p> <p><b>device =</b> <i>regex</i></p>
<p>OPTIONAL, NOT RECOMMENDED.</p><p>Select a UPS on a specific USB device or group of devices. The argument is a regular expression that must match the device name where the UPS is connected (e.g. device=&quot;001&quot; or device=&quot;00[1-2]&quot;) as seen on Linux in /sys/bus/usb/devices or <b><a href="/docs/linux/man/8-lsusb/">lsusb</a></b>(8); including leading zeroes.</p>

<p><br/>
<b>Note</b>
<br/>
Device numbers are not guaranteed by the OS to be stable across re-boots or device re-plugging.</p> <p><b>busport =</b> <i>regex</i></p>
<p>OPTIONAL, NOT RECOMMENDED.</p><p>If supported by the hardware, OS and libusb on the particular deployment, this option should allow to specify physical port numbers on an USB hub, rather than logical device enumeration values, and in turn — this should be less volatile across reboots or re-plugging. The value may be seen in the USB topology output of lsusb -tv on systems with that tool, for example.</p>

<p><br/>
<b>Note</b>
<br/>
This option is not practically supported by some NUT builds (it should be ignored with a warning then), and not by all systems that NUT can run on.</p> <p><b>allow_duplicates</b></p>
<p>OPTIONAL, NOT RECOMMENDED.</p><p>If you have several UPS devices which may not be uniquely identified by the options above (e.g. only <i>VID:PID</i> can be discovered there), this flag allows each driver instance where it is set to take the first match if available, or proceed to try another.</p>
<p>Normally the driver initialization would abort at this point claiming &quot;Resource busy&quot; or similar error, assuming that the otherwise properly matched device is unique — and some other process already handles it.</p>

<p><br/>
<b>Warning</b>
<br/>
This feature is inherently non-deterministic! The association of driver instance name to actual device may vary between runs!</p><p>If you only care to know that <b>at least</b> one of your no-name UPSes is online, this option can help.</p>
<p>If you must really know <b>which</b> one, it will not!</p>
 <p><b>usb_set_altinterface =</b> <i>bAlternateSetting</i></p>
<p>Force redundant call to usb_set_altinterface(), especially if needed for devices serving multiple USB roles where the UPS is not represented by the interface number 0 (default).</p>
<p><b>usb_config_index</b>, <b>usb_hid_rep_index</b>, <b>usb_hid_desc_index</b>, <b>usb_hid_ep_in</b>, <b>usb_hid_ep_out</b></p>
<p>Force use of specific interface, endpoint, descriptor index etc. numbers, rather than defaulting to <i>0</i> (rarely other values in certain drivers for some devices known to use non-zero numbers). Specified as a hexadecimal number.</p><p>As a rule of thumb for usb_hid_desc_index discovery, you can see larger wDescriptorLength values (roughly 600+ bytes) in reports of lsusb or similar tools.</p> <p><b>LIBUSB_DEBUG =</b> <i>INTEGER</i></p>
<p>Run-time troubleshooting of USB-capable NUT drivers can involve not only raising the common NUT debug verbosity (e.g. using the DEBUG_MIN setting in <b><a href="/docs/linux/man/5-ups-conf/">ups.conf</a></b>(5) or protocol commands to change the driver.debug value), but may also benefit from LibUSB specific debugging.</p><p>For the latter, you can set the LIBUSB_DEBUG driver option; alternatively you can classically export the environment variable LIBUSB_DEBUG before starting a NUT driver program (may be set and &quot;exported&quot; in driver init script or service method, perhaps via <b><a href="/docs/linux/man/5-nut-conf/">nut.conf</a></b>(5)), to a numeric value such as 4 (&quot;All messages are emitted&quot;).</p>
<p>For more details, including the currently supported values for your version of the library, see e.g.:</p>

<p>•https://libusb.sourceforge.io/api-1.0/</p>

<p>•https://libusb.sourceforge.io/api-1.0/group__libusb__lib.html</p> <p><b>porttype</b>=<i>value</i></p>
<p>Set the type of the port used. Available values are serial for RS232/485 based connections, tcp for TCP/IP connections and usb for USB connections.</p>
<p><b>port</b>=<i>value</i></p>
<p>Depending on the port type you can select a port here. For usb only auto is supported, for serial you can pass a device path like /dev/ttyS0 and for tcp you can pass an IP address or a hostname with optional port like example.com:502.</p>
<p><b>baudrate</b>=<i>num</i></p>
<p>Set the speed of the serial connection. The default baudrate is 9600.</p>
<p><b>parity</b>=<i>value</i></p>
<p>Set the parity of the serial connection. Available values are N for none, E for even and O for odd. The default parity is N (none).</p>
<p><b>databits</b>=<i>num</i></p>
<p>Set the data bits of the serial connection. The default databits is 8.</p>
<p><b>stopbits</b>=<i>num</i></p>
<p>Set the stop bits of the serial connection. The default stopbits is 1.</p>
<p><b>slaveid</b>=<i>num</i></p>
<p>Set the Modbus slave id. The default slave id is 1.</p>
<p><b>response_timeout_ms</b>=<i>num</i></p>
<p>Set the Modbus response timeout. The default timeout is set by libmodbus. It can be good to set a higher timeout on TCP connections with high latency.</p> <h2>BUGS</h2> <h3>RTU USB support</h3>
<p>This driver relies on advanced features of libmodbus to talk Modbus protocol over USB specifically (Serial and TCP are part of common library codebase). At the time of this writing, the common library project is just expecting a merge of the pull request with this ability.</p>
<p>For the time being, if your OS distribution does not ship the required feature set, you may have to build your own libmodbus and subsequently (re-)build NUT against this library, as detailed in the NUT GitHub Wiki at https://github.com/networkupstools/nut/wiki/APC-UPS-with-Modbus-protocol</p>
<p>The short sequence may be like follows:</p>
 <pre>cd ~/
git clone -b rtu_usb https://github.com/networkupstools/libmodbus
cd libmodbus
./autogen.sh
./configure --with-libusb --prefix=/path/to/prefix
make install</pre> 

<p><br/>
<b>Note</b></p>
<p>•you may need to ‘make &amp;&amp; sudo make install` if you want to place this library files’ variant into a system path (like --prefix=/usr/local/ups to match NUT defaults — this activity would need privilege elevation via sudo), and not into your home directory or some /tmp location.</p>

<p>•conversely, you may want to ./configure --with-libusb --enable-static --disable-shared --prefix=/path/to/prefix and only build and install a static libmodbus.a (can well be installed into /tmp or similarly short-lived location), so that the customized Modbus+USB logic gets built directly into apc_modbus binary program and there would be no potential run-time conflict with a dynamic library file available elsewhere in the system.</p>
  <pre>cd ~/
git clone https://github.com/networkupstools/nut
cd nut
./autogen.sh
./configure --with-drivers=apc_modbus --with-usb --with-modbus \
   --with-modbus-includes=-I/path/to/prefix/include/modbus \
   --with-modbus-libs=&quot;-L/path/to/prefix/lib -lmodbus&quot;
make</pre> 

<p><br/>
<b>Note</b></p>
<p>•Other NUT configure options may be needed for proper behavior, such as --prefix, --with-sysconfdir, --with-user and --with-group to match your packaged or otherwise preceding NUT installation.</p>
 <p>The ./configure --enable-inplace-runtime may be a good start to inherit build configuration from an existing NUT deployment, as further detailed at https://github.com/networkupstools/nut/wiki/Building-NUT-for-in%E2%80%90place-upgrades-or-non%E2%80%90disruptive-tests</p> <h3>Using host names for UPS NMC</h3>
<p>An UPS network management card may be assigned a fixed/static IP address or a dynamic one (e.g. by DHCP) in your network. Due to this, you may want or have to use a dynamic naming service to access the UPS. Note that this may become a problem specifically during large outages and shutdowns, when your DHCP/DNS server might already go down while the driver needs to resolve the name involved (especially during late-shutdown hooks, when a new instance of the driver program might start just to tell the UPS to power off or to power-cycle).</p>
<p>It may be wise to ensure your OS name service client can cache the UPS name sufficiently long, or to use fixed IP addressing (and an entry in /etc/hosts for good measure, so you only have one spot to eventually re-configure this).</p> <h2>AUTHORS</h2>
<p>•Axel Gembe &lt;axel@gembe.net&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8), <b><a href="/docs/linux/man/5-ups-conf/">ups.conf</a></b>(5)</p> <h3>Internet resources</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
