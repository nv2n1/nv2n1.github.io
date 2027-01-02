---
title: "socomec_jbus(8)"
name: "socomec_jbus"
section: "8"
letter: "s"
url: "/docs/linux/man/8-socomec_jbus/"
description: "socomec_jbus – Driver for Socomec JBUS UPS with RS-232 serial Modbus connection."
---

<p>socomec_jbus – Driver for Socomec JBUS UPS with RS-232 serial Modbus connection.</p> <h2>SYNOPSIS</h2>
<p>socomec_jbus -h</p><p>socomec_jbus -a DEVICE_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the socomec_jbus driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver supports Socomec JBUS series, online (double conversion) UPS with the following characteristics.</p>

<p>1.Single phase and 3-phase UPS</p>

<p>2.Connection: RS-232</p>
<p>These are typically provided with a Netvision WEB/SNMP management card / external box that would be better served by the <b><a href="/docs/linux/man/8-snmp-ups/">snmp-ups</a></b>(8) driver. In case netvision isn’t available, you can hook up the UPS directly via the serial port and use this driver.</p>
<p>Currently, it has only been tested on the following model.</p>

<p>•DIGYS 3/3 15kVA</p>
<p>In theory, any Socomec JBUS model should work. It should be discovered as “Unknown Socomec JBUS” with a numeric id that I’ll need to add it to the list of supported UPSs.</p>
<p>Sadly, Socomec document only mentions DELPHYS MX and DELPHYS MX elite and I have the id of my own DIGYS, so chances are, your model will not be recognized but will probably mostly work. Please report successful or unsuccessful results to the bug tracker or the mailing list. Make sure to include the full model number of your UPS manually in your report.</p>
<p>socomec_jbus uses the libmodbus project, for Modbus implementation.</p> <h2>CABLING</h2>
<p>The UPS has an RS-232 port which should be connected with a NULL-modem cable to a PC serial port. The UPS tested has a female DB9 connector, so if you construct the cable yourself, make note of the connector type to avoid using gender changers.</p>
<p>RS-232 is supported on all operating systems, either via a built-in serial port on your computer, or by using an external USB-to-RS-232 converter. If you plan to use an USB-to-RS-232 converter, make sure it’s supported by your operating system.</p> <h2>INSTALLATION</h2>
<p>This driver should be built by default if libmodbus and development headers are available. You can force the configure script to build it with the following arguments:</p>
 <pre>:; ./configure --with-serial=yes --with-modbus=yes</pre> <p>You also need to give proper (R/W) permissions on the local serial device file to allow the NUT driver run-time user to access it. This may need additional setup for start-up scripting, udev or upower rules, to apply the rights on every boot — especially if your device nodes are tracked by a virtual filesystem.</p>
<p>For example, a USB-to-serial converter can be identified as /dev/ttyACM0 or /dev/ttyUSB0 on Linux, or /dev/ttyU0 on FreeBSD (note the capital &quot;U&quot;). A built-in serial port can be identified as /dev/ttyS0 on Linux or one of /dev/cua* names on FreeBSD.</p> <h2>INSTANT COMMANDS</h2>
<p>This driver does not (yet?) support sending commands to the UPS.</p> <h2>VARIABLES</h2>
<p>This driver does not support writable runtime variables (see <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8)): for the same reasons. Both should be trivial to implement, but since I’ve already found one or two inconsistencies in the documentation, I’m withholding from trying them.</p> <h2>KNOWN ISSUES AND BUGS</h2>
<p>Well, it is an alpha release at best, but so far appears to report the UPS status reliably. Mostly based on the work of Yifeng Li &lt;tomli@tomli.me&gt; on the <b>huawei-ups2000</b>(8) in that very same source tree.</p> <h3>Read failure on some JBUS addresses</h3>
<p>The driver polls all documented JBUS addresses, and it is quite possible that your UPS model does not support one of them (e.g. the Digys does not support address <i>0x1020</i> which should provide the current UPS status). This should be logged with LOG_ERR from modbus_read_input_registers() along with the address that produced the error.</p> <h3>Data stale</h3>
<p>Under certain circumstances, some registers can return invalid values and trigger a &quot;data stale&quot; error. Once a data stale error has occurred, you should see error messages similar to the example below in the system log.</p>
 <pre>socomec_jbus: modbus_read_input_registers(addr:XXXX, count:Z):
    Illegal data address
upsd: Data for UPS [socomec] is stale - check driver
upsd: UPS [socomec] data is no longer stale</pre> <p>So far all known problems have been fixed by the author, but an unknown one cannot be ruled out. If you have encountered &quot;data stale&quot; problems during normal uses, please file a bug report with full logs attached.</p>
<p>Before troubleshooting or reporting a problem, it’s important to check your <b>dmesg</b> log for USB connect and disconnect events to avoid wasting time on the NUT driver when the actual problem is USB. For example, if someone yanks the cable out of the USB port, or if a new USB device is plugged into a USB host/hub that is struggling to power its ports (common on single-board computers like Raspberry Pi), or if you have flaky cabling or EMI noise, the serial converter can get disconnected from USB, at least briefly. This creates a permanent data stale, the driver must be restarted (plugging the USB back won’t fix it, since the driver is still using the nonexistent serial device). These USB problems usually have nothing to do with NUT. If it’s the case, you should solve the underlying USB problem — check the cable, check the converter, try a powered USB hub, try a full-speed USB isolator, etc.</p> <h2>AUTHOR</h2>
<p>Thanos Chatziathanassiou &lt;tchatzi@arx.net&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>•The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>

<p>•Socomec JBUS/Modbus Reference Guide: https://www.socomec.com/files/live/sites/systemsite/files/GB-JBUS-MODBUS-for-Delphys-MP-and-Delphys-MX-operating-manual.pdf</p>

<p>•libmodbus home page: http://libmodbus.org</p>
