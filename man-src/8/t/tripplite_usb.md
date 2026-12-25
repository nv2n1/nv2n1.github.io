---
title: "tripplite_usb(8)"
name: "tripplite_usb"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tripplite_usb/"
description: "tripplite_usb – Driver for older Tripp Lite USB UPSes (not PDC HID)"
---

<p>tripplite_usb – Driver for older Tripp Lite USB UPSes (not PDC HID)</p> <h2>SYNOPSIS</h2>
<p>tripplite_usb -h</p><p>tripplite_usb -a UPS_NAME [OPTIONS]</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver should work with older Tripp Lite UPSes which are detected as USB HID-class devices, but are not true HID Power-Device Class devices. So far, the devices supported by tripplite_usb have product ID <i>0001</i>, and the newer units (such as those with &quot;LCD&quot; in the model name) with product ID <i>2001</i> require the <b><a href="/docs/linux/man/8-usbhid-ups/">usbhid-ups</a></b>(8) driver instead.</p>
<p>Please report success or failure to the nut-upsuser mailing list. A key piece of information is the protocol number, returned in ups.firmware.aux. Also, be sure to turn on debugging (-DDD) for more informative log messages.</p>
<p>If your Tripp Lite UPS uses a serial port, you may wish to investigate the <b><a href="/docs/linux/man/8-tripplite/">tripplite</a></b>(8) or <b><a href="/docs/linux/man/8-tripplitesu/">tripplitesu</a></b>(8) drivers.</p>
<p>This driver has been tested with the following models:</p>

<p>•INTERNETOFFICE700</p>

<p>•OMNIVS1000</p>

<p>•OMNIVS1500XL (some warnings)</p>

<p>•SMART700USB</p>

<p>•SMART1500RM2U</p>

<p>•SMART2200RMXL2U</p>

<p>•SMART3000RM2U</p>
<p>If you have used Tripp Lite’s PowerAlert software to connect to your UPS, there is a good chance that tripplite_usb will work if it uses one of the following protocols:</p>

<p>•Protocol 0004</p>

<p>•Protocol 1001</p>

<p>•Protocol 2001</p>

<p>•Protocol 3003</p>

<p>•Protocol 3005</p>
<p>On the other hand, if the web page for your UPS on the Tripp-Lite website says &quot;HID-compliant USB port also enables direct integration with built-in power management and auto-shutdown features of Windows and MAC OS X&quot;, then you should use the <b><a href="/docs/linux/man/8-usbhid-ups/">usbhid-ups</a></b>(8) driver instead.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in the <b>ups.conf</b>(5) file (or with <i>-x</i> on the command line):</p>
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

<p>•https://libusb.sourceforge.io/api-1.0/group__libusb__lib.html</p> 
<p>•-x upsid=&quot;12345&quot;</p>
<p>Select a specific UPS by its unique UPS ID. The argument is a regular expression that must match the UPS ID string. This allows for precise identification of UPS devices when multiple devices of the same make and model are connected. See below regarding how to read and write the ups id (unit id) using <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8).</p>

<p><br/>
<b>Notes for tripplite_usb driver handling of common USB matching settings:</b></p>
<p>•<b>product</b> is a regular expression to match the product string for the UPS. This would be useful if you have two different Tripp Lite UPS models connected to the same monitoring system, and you want to be sure that you shut them down in the correct order.</p><p>This regex is matched against the full USB product string as seen in <b><a href="/docs/linux/man/8-lsusb/">lsusb</a></b>(8). The ups.model in the <b><a href="/docs/linux/man/8-upsc/">upsc</a></b>(8) output only lists the name after TRIPP LITE, so to match a <i>SMART2200RMXL2U</i>, you could use the regex like .*SMART2200.*.</p> 
<p>•The <b>productid</b> is a regular expression which matches the UPS PID as four hexadecimal digits. So far, the only known devices that work with this driver have PID 0001.</p>

<p>•The <b>serial</b> option may be or not be helpful: it does not appear that these particular Tripp Lite UPSes supported by this driver use the iSerial descriptor field to return a serial number. However, in case your unit does, you may specify it here.</p>
 <p><b>offdelay</b></p>
<p>This setting controls the delay between receiving the &quot;kill&quot; command (<i>-k</i>) and actually cutting power to the computer.</p>
<p><b>battery_min</b>, <b>battery_max</b></p>
<p>These floating-point values correspond to the &quot;empty&quot; (10%) and &quot;full&quot; (100%) voltages of the battery. They are used for an approximation of the battery state-of-charge. The calculated battery.charge value will be clamped to the range of 10% through 100%, so the resting voltage of the charged battery can be used for <b>battery_max</b>, and the higher float charge voltage should not cause problems.</p> <h2>RUNTIME VARIABLES</h2>
<p><b>ups.delay.shutdown</b></p>
<p>This variable is the same as the <i>offdelay</i> setting, but it can be changed at runtime by <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8).</p>
<p><b>ups.id</b></p>
<p>Some SMARTPRO models feature an Unit ID (ups.id) that can be set and retrieved. If your UPS supports this feature, this variable will be listed in the output of <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8).</p>
<p><b>outlet.1.switch</b></p>
<p>Some Tripp Lite units have a switchable outlet (usually outlet #1) which can be turned on and off by writing <i>1</i> or <i>0</i>, respectively, to outlet.1.switch with <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8).</p><p>If your unit has multiple switchable outlets, substitute the outlet number for <i>1</i> in the variable name. Be sure to test this first — there is no other way to be certain that the number used by the driver matches the label on the unit.</p> <h2>KNOWN ISSUES AND BUGS</h2>
<p>The driver was not developed with any official documentation from Tripp Lite, so certain events may confuse the driver. If you observe any strange behavior, please re-run the driver with -DDD to increase the verbosity.</p>
<p>So far, the Tripp Lite UPSes do not seem to have a serial number or other globally unique identifier accessible through USB. Thus, when monitoring several Tripp Lite USB UPSes, you should use either the <i>bus</i>, <i>device</i> or <i>product</i> configuration options to uniquely specify which UPS a given driver instance should control.</p>
<p>For instance, you can easily monitor an OMNIVS1000 and a SMART1500RM2U at the same time, since they have different USB Product ID strings. If you have two SMART1500RM2U units, you would have to find which USB bus and device number each unit is on (via <b><a href="/docs/linux/man/8-lsusb/">lsusb</a></b>(8)).</p>
<p>Some of the SMART*2U models have a configurable Unit ID number, and you can now use the upsid config argument to uniquely specify which UPS a given driver instance should control. This allows for precise identification of UPS devices when multiple devices are connected. To retrieve or set the upsid, you can use the <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8) utility.</p> <h2>AUTHORS</h2>
<p>Written by Charles Lepple, based on the <b><a href="/docs/linux/man/8-tripplite/">tripplite</a></b>(8) driver by Rickard E. (Rik) Faith and Nicholas Kain.</p>
<p>Please do not email the authors directly — use the nut-upsdev mailing list.</p>
<p>A Tripp Lite OMNIVS1000 was graciously donated to the NUT project by Bradley Feldman (http://www.bradleyloritheo.com)</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Other drivers for Tripp-Lite hardware:</h3>
<p><b><a href="/docs/linux/man/8-tripplite/">tripplite</a></b>(8), <b><a href="/docs/linux/man/8-tripplitesu/">tripplitesu</a></b>(8), <b><a href="/docs/linux/man/8-usbhid-ups/">usbhid-ups</a></b>(8)</p> <h3>Other tools:</h3>
<p><b><a href="/docs/linux/man/7-regex/">regex</a></b>(7), <b><a href="/docs/linux/man/8-lsusb/">lsusb</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
