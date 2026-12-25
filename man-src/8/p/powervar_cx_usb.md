---
title: "powervar_cx_usb(8)"
name: "powervar_cx_usb"
section: "8"
letter: "p"
url: "/docs/linux/man/8-powervar_cx_usb/"
description: "powervar_cx_usb – Driver for Powervar GTS and UPM Series UPS equipment with USB connection"
---

<p>powervar_cx_usb – Driver for Powervar GTS and UPM Series UPS equipment with USB connection</p> <h2>SYNOPSIS</h2>
<p>powervar_cx_usb -h</p><p>powervar_cx_usb -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the Powervar driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver supports two Powervar UPS families with USB connections:</p>

<p>•UPM (either USB or Serial)</p>

<p>•GTS (USB only)</p>
<p>For serial connected UPM Series devices, see also <b>powervar_cx_ser</b>(8).</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in the <b>ups.conf</b>(5) file:</p>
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

<p>•https://libusb.sourceforge.io/api-1.0/group__libusb__lib.html</p> <p><b>startdelay</b>=<i>num</i></p>
<p>Change startup delay time from 1 second default.</p>
<p><b>offdelay</b>=<i>num</i></p>
<p>Change shutdown delay time from 0 second default.</p>
<p><b>disptesttime</b>=<i>num</i></p>
<p>Change display test time from the 10 second default (UPM only).</p> <h2>INSTANT COMMANDS</h2>
<p>This driver supports the following Instant Commands (see <b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8)):</p> <h3>All GTS and UPM UPS units</h3>
<p><b>beeper.disable</b></p>
<p>Disable the UPS beeper.</p>
<p><b>beeper.enable</b></p>
<p>Enable the UPS beeper.</p>
<p><b>beeper.mute</b></p>
<p>Temporarily mute the UPS beeper.</p>
<p><b>shutdown.return</b></p>
<p>Turn off the load possibly after a delay and return when power is back.</p>
<p><b>shutdown.stop</b></p>
<p>Stop a shutdown in progress.</p>
<p><b>shutdown.reboot</b></p>
<p>Shut down the load briefly while rebooting the UPS.</p>
<p><b>shutdown.stayoff</b></p>
<p>Turn off the load and remain off.</p>
<p><b>test.battery.start.deep</b></p>
<p>Start a &quot;deep&quot; battery test. This test runs the UPS until the low battery point and then returns to the AC line.</p>
<p><b>test.battery.start.quick</b></p>
<p>Start a &quot;quick&quot; battery test. The default time is 2 minutes. This time can be set in the <b>ups.conf</b> file. See <b>testime</b> above.</p>
<p><b>test.battery.stop</b></p>
<p>Stops a battery test that is in progress.</p>
<p><b>test.failure.start</b></p>
<p>Starts a simulation of an input power failure.</p>
<p><b>test.failure.stop</b></p>
<p>Stops a simulation of an input power failure.</p> <h3>All UPM UPS units</h3>
<p><b>test.panel.start</b></p>
<p>Start testing the UPS panel.</p>
<p><b>reset.input.minmax</b></p>
<p>Reset minimum and maximum input voltage status.</p> <h2>WRITABLE VARIABLES</h2>
<p>See <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8) to see what variables are writable for the UPS.</p> <h2>AUTHORS</h2>
<p>•Bill Elliot &lt;bill@wreassoc.com&gt;</p> <h2>SEE ALSO</h2>
<p>For serial connected UPM Series devices, see <b>powervar_cx_ser</b>(8).</p> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
