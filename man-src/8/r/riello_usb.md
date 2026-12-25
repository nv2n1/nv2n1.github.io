---
title: "riello_usb(8)"
name: "riello_usb"
section: "8"
letter: "r"
url: "/docs/linux/man/8-riello_usb/"
description: "riello_usb – Driver for Riello UPS Protocol UPS equipment via USB"
---

<p>riello_usb – Driver for Riello UPS Protocol UPS equipment via USB</p> <h2>SYNOPSIS</h2>
<p>riello_usb -h</p><p>riello_usb -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the riello_usb driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>riello_usb supports all recent Riello UPS with USB.</p>
<p>Older Riello UPS products are not supported.</p> <h2>EXTRA ARGUMENTS</h2>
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
<p>Run-time troubleshooting of USB-capable NUT drivers can involve not only raising the common NUT debug verbosity (e.g. using the DEBUG_MIN setting in <b>ups.conf</b>(5) or protocol commands to change the driver.debug value), but may also benefit from LibUSB specific debugging.</p><p>For the latter, you can set the LIBUSB_DEBUG driver option; alternatively you can classically export the environment variable LIBUSB_DEBUG before starting a NUT driver program (may be set and &quot;exported&quot; in driver init script or service method, perhaps via <b>nut.conf</b>(5)), to a numeric value such as 4 (&quot;All messages are emitted&quot;).</p>
<p>For more details, including the currently supported values for your version of the library, see e.g.:</p>

<p>•https://libusb.sourceforge.io/api-1.0/</p>

<p>•https://libusb.sourceforge.io/api-1.0/group__libusb__lib.html</p> <p>You may need to tweak some settings, depending on the make and model of your UPS (see <b>ups.conf</b>(5)):</p>
<p><b>localcalculation</b></p>
<p>When enabled, driver will calculate values of battery.runtime and battery.charge &quot;locally&quot; in the driver. This is for some Riello models (iPlug and iDialog series) which provide incorrect values in hardware readings, or none at all. This &quot;local calculation&quot; is done according to nominal battery capacity, nominal battery voltage, actual battery charge, maximum and actual UPS load.</p><p>You may want to also configure <i>default.battery.voltage.low</i> and <i>default.battery.voltage.high</i> in case the built-in default range (from 10.7V to 12.9V) does not match your hardware, or give a shot to <i>default.battery.voltage.nominal</i> (e.g. <i>24</i>) if your device does not serve that either.</p>

<p><br/>
<b>Note</b>
<br/>
Lead (PbAc) battery charge graph is not linear, so guesstimated charge value may not be perfectly accurate. However it should be good enough to determine battery actual status and roughly estimate the time it can still power the system.</p> 
<p><br/>
<b>Warning</b>
<br/>
This keyword may be deprecated in future releases of the driver, in favor of runtimecal and other settings which it requires (as seen in <b><a href="/docs/linux/man/8-nutdrv_qx/">nutdrv_qx</a></b>(8), <b><a href="/docs/linux/man/8-blazer_ser/">blazer_ser</a></b>(8) and <b><a href="/docs/linux/man/8-blazer_usb/">blazer_usb</a></b>(8) drivers).</p> <h2>AUTHOR</h2>
<p>Massimo Zampieri</p> <h2>SEE ALSO</h2> <h3>Related drivers</h3>
<p><b><a href="/docs/linux/man/8-riello_ser/">riello_ser</a></b>(8)</p> <h3>The core driver</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
