---
title: "huawei-ups2000(8)"
name: "huawei-ups2000"
section: "8"
letter: "h"
url: "/docs/linux/man/8-huawei-ups2000/"
description: "huawei-ups2000 – Driver for Huawei UPS2000 (1kVA-3kVA) UPS with USB or RS-232 serial Modbus connection."
---

<p>huawei-ups2000 – Driver for Huawei UPS2000 (1kVA-3kVA) UPS with USB or RS-232 serial Modbus connection.</p> <h2>SYNOPSIS</h2>
<p>huawei-ups2000 -h</p><p>huawei-ups2000 -a DEVICE_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the huawei-ups2000 driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver supports Huawei UPS2000 series, online (double conversion) UPS with the following characteristics.</p>

<p>1.Output power: 1 kVA to 3 kVA (higher power models are unsupported).</p>

<p>2.Connection: USB or RS-232 (for most UPS models, USB is only supported on Linux 5.12 and newer kernels, but there are exceptions, read the section <b>Cabling</b> carefully).</p>
<p>The UPS2000 series has two variants: UPS2000-A with a tower chassis, and UPS2000-G with a rack-mount chassis. Within these two variants, there are also two sub-variants: a standard runtime model powered by an internal battery pack denoted by an &quot;S&quot; suffix, and a long runtime model powered by an external battery pack denoted by an &quot;L&quot; suffix.</p>
<p>All of these models should be equally supported, but more testers are needed. Currently, it has been tested on the following models.</p>

<p>•UPS2000-A-1KTTS (firmware: UPS2000A, V2R1C1SPC40, P1.0-D1.0)</p>

<p>•UPS2000-A-1KTTS (firmware: UPS2000A, V2R1C1SPC50, P1.0-D1.0)</p>

<p>•UPS2000-A-2KTTS (firmware: UPS2000A, V2R1C1SPC50, P1.0-D1.0)</p>

<p>•UPS2000-G-1KRTS (firmware: UPS2000A, V2R1C1SPC40, P1.0-D1.0)</p>

<p>•UPS2000-G-1KRTS (firmware: UPS2000G, V2R1C1SPC50, P1.0-D1.0)</p>

<p>•UPS2000-G-3KRTS (firmware: UPS2000A, V2R1C1SPC40, P1.0-D1.0)</p>

<p>•UPS2000-G-3KRTS (firmware: UPS2000G, V2R1C1SPC50, P1.0-D1.0)</p>

<p>•UPS2000-G-3KRTL (firmware: UPS2000A, V2R1C1SPC40, P1.0-D1.0)</p>
<p>If your model is not in the list, we encourage you to report successful or unsuccessful results to the bug tracker or the mailing list. Make sure to include the full model number of your UPS manually in your report, because many units only report themselves as &quot;UPS2000-A&quot; regardless of their models, including the G series.</p>
<p>As of 2022, there is also a new hardware variant with a WCH CH341 USB-to-serial chip instead of a MaxLinear/Exar RX21V1410 chip and reports itself as &quot;UPS2000G&quot;. Driver support has been added since v0.03.</p>
<p>huawei-ups2000 uses the libmodbus project, for Modbus implementation.</p> <h2>CABLING</h2>
<p>The UPS has a USB port and a RS-232 port. Both are supported, but on most UPS models, USB is only usable on Linux 5.12 and later, via the <b>xr_serial</b> kernel module. But for the newer hardware variant with a WCH CH341 chip, it should have better compatibility via the <b>ch341</b> kernel module. See subsection <b>USB</b> for details. On the other hand, RS-232 is always supported on all operating systems.</p>
<p>Only one port can be used at a time. When USB is used, RS-232 should be unplugged from the UPS, and vice versa. Further, optional adapter cards, such as RS-485 or SNMP, are not supported. They should be removed from the UPS.</p>
<p>Because the UPS port can be unresponsive under certain circumstances, it’s recommended to power cycle your UPS after making a cabling change, especially after changing the port type. That is, turn off the UPS power output via the front panel, then unplug the UPS from line power input. Wait for the LCD screen to go black. Finally reconnect line power and restart your UPS.</p> <h3>USB</h3>
<p>The USB port on the UPS2000 is originally powered by a MaxLinear/Exar RX21V1410 USB-to-serial converter chip, it’s only supported by Linux 5.12 or newer, via the <b>xr_serial</b> kernel module. Its <b>lsusb</b> report is:</p>
 <pre>04e2:1410 Exar Corp. XR21V1410 USB-UART IC</pre> <p>However, a recent hardware variant switched to the WCH CH341 serial chip:</p>
 <pre>1a86:5523 QinHeng Electronics CH341 in serial mode, usb to serial port converter</pre> <p>If your unit has a WCH CH341 chip (likely only found in units made after 2022), when the UPS2000 is connected via USB, you should see the following logs in <b>dmesg</b>.</p>
 <pre>ch341 2-1.2:1.0: ch341-uart converter detected
usb 2-1.2: ch341-uart converter now attached to ttyUSB0</pre> <p>If so, you should be able to proceed without worrying about kernel compatibility. This CH341 chip has been around for a decade and should be compatible with your system.</p>
<p>On the other hand, if your unit has a MaxLinear/Exar XR21V1410 chip, like most users do, when the UPS2000 is connected via USB to a supported Linux system, you should see the following logs in <b>dmesg</b>.</p>
 <pre>xr_serial 1-1.2:1.1: xr_serial converter detected
usb 1-1.2: xr_serial converter now attached to ttyUSB0</pre> <p>The driver must be <b>xr_serial</b>. If your system doesn’t have the necessary device driver, you will get this message instead:</p>
 <pre>cdc_acm 1-1.2:1.0: ttyACM0: USB ACM device</pre> <p>The generic driver <b>cdc_acm</b> is incompatible and cannot be used. You should upgrade your Linux kernel to Linux 5.12 or newer.</p>

<p><br/>
<b>Warning</b></p><p>On an unsupported system, the XR21V1410 USB device can still be recognized as a USB ACM device, but communication is impossible, please don’t waste your time on <b>cdc_acm</b>.</p>
 <p>If you’re already running on Linux 5.12 or newer kernels, but still cannot see the <b>xr_serial</b> driver, it means the driver is not enabled in your kernel build. If you’re a regular user, you should file a bug report to your Linux distro maintainers and ask them to enable <b>xr_serial</b> (kernel option CONFIG_USB_SERIAL_XR).</p>
<p>When upgrading the Linux kernel isn’t an option, or when you are using another operating system (e.g. FreeBSD), RS-232 must be used. Even for CH341 users, one can try this option if USB somehow refuses to work.</p> <h3>RS-232</h3>
<p>RS-232 is supported on all operating systems, either via a built-in serial port on your computer, or by using an external USB-to-RS-232 converter. If you plan to use an USB-to-RS-232 converter, make sure it’s supported by your operating system.</p> <h2>INSTALLATION</h2>
<p>This driver may be not built by default. You can build it by installing libmodbus (with development packages) and running</p>
 <pre>configure --with-serial=yes --with-modbus=yes</pre> <p>You also need to give proper (R/W) permissions on the local serial device file to allow the NUT driver run-time user to access it. This may need additional setup for start-up scripting, udev or upower rules, to apply the rights on every boot — especially if your device nodes are tracked by a virtual filesystem.</p>
<p>For example, a USB-to-serial converter can be identified as /dev/ttyACM0 or /dev/ttyUSB0 on Linux, or /dev/ttyU0 on FreeBSD (note the capital &quot;U&quot;). A built-in serial port can be identified as /dev/ttyS0 on Linux or one of /dev/cua* names on FreeBSD.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in the <b><a href="/docs/linux/man/5-ups-conf/">ups.conf</a></b>(5) file:</p>
<p><b>offdelay=</b><i>value</i></p>
<p>Time to wait before shutting down the UPS (seconds), acceptable range is 6 seconds (0.1 minutes) to 5940 seconds (99 minutes). Defaults to 60 seconds. Must be a multiple of 6 seconds. To ensure your system has adequate time to shut down after a power failure, it’s highly recommended to adjust <b>offdelay</b>.</p>
<p><b>rebootdelay=</b><i>value</i></p>
<p>Time to wait before rebooting the UPS (seconds), acceptable range is 6 seconds (0.1 minutes) to 5940 seconds (99 minutes). Defaults to 60 seconds. Must be a multiple of 6 seconds. This is used by the <b>shutdown.reboot.graceful</b> instant command. If you’ve adjusted <b>offdelay</b>, you should also adjust <b>rebootdelay</b>.</p>
<p><b>ondelay=</b><i>value</i></p>
<p>Time to wait before switching on the UPS (seconds), acceptable range is 60 seconds (1 minutes) to 5940 seconds (99 minutes). Defaults to 60 seconds. Must be a multiple of 60 seconds (not 6 seconds). You don’t need to adjust this delay unless you have special requirements.</p>

<p><br/>
<b>Note</b></p><p>Due to hardware limitation, in this driver, <b>ondelay</b> is respected only when line power is available. If a power failure has occurred, the UPS and the load is always immediately switched on, as soon (or as late) as line power is restored.</p>
 <h2>INSTANT COMMANDS</h2>
<p>This driver supports some instant commands (see <b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8)):</p>
<p><b>shutdown.stayoff</b></p>
<p>After an <b>offdelay</b>, turn off the load. When line power is back, remain off.</p>
<p><b>shutdown.return</b></p>
<p>After an <b>offdelay</b>, turn off the load. When line power is back, turn on the load, possibly after an <b>ondelay</b>.</p>

<p><br/>
<b>Note</b></p><p>Normally, the load is turned on as soon as line power is back. But if line power is never lost, or has came back unexpectedly in the middle of an ongoing shutdown (an undesirable &quot;power race&quot; condition that many entry-level products on the market fail to recover from), the load is turned on after an <b>ondelay</b>. Thus, UPS2000 is unaffected by a power race, the load is guaranteed to always restart.</p>
 <p><b>shutdown.reboot</b></p>
<p>Like <b>shutdown.return</b>, except that the load is turned off immediately (6 seconds in this implementation).</p>
<p><b>shutdown.reboot.graceful</b></p>
<p>Like <b>shutdown.return</b>, except that the load is turned off after a <b>rebootdelay</b>, not an <b>offdelay</b>.</p>
<p><b>beeper.enable</b></p>
<p>Enable the UPS beeper.</p>
<p><b>beeper.disable</b></p>
<p>Disable the UPS beeper.</p>
<p><b>beeper.toggle</b></p>
<p>Toggle the UPS beeper.</p>
<p><b>bypass.start</b></p>
<p>Put the UPS in bypass mode. Use with caution. It exposes your equipment to unregulated line power and provides no protection from power failures. Also, the UPS may shut down whenever the bypass input voltage is out of the nominal range. As a warning, the UPS beeps once every 10 seconds in bypass mode.</p>

<p><br/>
<b>Note</b></p><p>The driver has a basic foolproof mechanism. If the bypass input is already abnormal due to a power failure, the driver refuses to enter bypass mode by aborting the command and logging an error. However, it offers no protection after the UPS has entered (or in the middle of entering) bypass mode. Thus, again, use with caution.</p>
 <p><b>bypass.stop</b></p>
<p>Put the UPS out of bypass mode.</p>
<p><b>load.on</b></p>
<p>Turn on the load immediately.</p>
<p><b>load.off</b></p>
<p>Turn off the load immediately. Use with caution, everything on the UPS will lost power.</p>
<p><b>test.battery.start.quick</b></p>
<p>Perform a short battery test.</p>
<p><b>test.battery.start.deep</b></p>
<p>Perform a long battery test.</p>
<p><b>test.battery.stop</b></p>
<p>Stop a running battery test.</p> <h2>VARIABLES</h2>
<p>This driver supports some writable runtime variables (see <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8)):</p>
<p><b>ups.beeper.status</b></p>
<p>Enable or disable the UPS beeper, <b>disabled</b> or <b>enabled</b>.</p>

<p><br/>
<b>Note</b></p><p>The beeper can only be disabled completely, it cannot be temporally muted until the next alarm, but the option <b>muted</b> is also accepted for convenience, <b>muted</b> is treated as an alias of <b>disabled</b>.</p>
 <p><b>ups.delay.shutdown</b></p>
<p>Seconds to wait after shutdown with delay command. It’s the runtime equivalent of <b>offdelay</b>. See description of <b>offdelay</b>.</p>
<p><b>ups.delay.reboot</b></p>
<p>Seconds to wait before rebooting the UPS, it’s the runtime equivalent of <b>rebootdelay</b>. See description of <b>rebootdelay</b>.</p>
<p><b>ups.delay.start</b></p>
<p>Seconds to wait before restarting the load, it’s the runtime equivalent of <b>ondelay</b>. See description of <b>ondelay</b>.</p> <h2>KNOWN ISSUES AND BUGS</h2> <h3>Battery status has a non-fatal read failure</h3>
<p>It’s usually harmless and can be safely ignored. It’s only logged for informative purposes (<b>LOG_INFO</b>), not as a warning or error.</p> <h3>Data stale</h3>
<p>Under certain circumstances, some registers can return invalid values and trigger a &quot;data stale&quot; error. Once a data stale error has occurred, you should see error messages similar to the example below in the system log.</p>
 <pre>huawei-ups2000: register 2002 has invalid value a000,
upsd: Data for UPS [huawei] is stale - check driver
upsd: UPS [huawei] data is no longer stale</pre> <p>So far all known problems have been fixed by the author, but an unknown one cannot be ruled out. If you have encountered &quot;data stale&quot; problems during normal uses, please file a bug report with full logs attached.</p>
<p>Before troubleshooting or reporting a problem, it’s important to check your <b>dmesg</b> log for USB connect and disconnect events to avoid wasting time on the NUT driver when the actual problem is USB.</p>
<p>For example, if someone yanks the cable out of the USB port, or if a new USB device is plugged into a USB host/hub that is struggling to power its ports (common on single-board computers like Raspberry Pi), or if you have flaky cabling or EMI noise, due to all these and similar reasons the serial converter can get disconnected from USB, at least briefly.</p>
<p>This creates a permanent data stale situation, and the driver must be restarted (plugging the USB back won’t fix it, since the driver is still using the nonexistent serial device, if the system kernel initializes a new device driver instance internally).</p>
<p>These USB problems usually have nothing to do with NUT. If it’s the case, you should solve the underlying USB problem — check the cable, check the converter, try a powered USB hub, try a full-speed USB isolator, etc.</p> <h3>Serial port becomes unresponsive</h3>
<p>Some malformed commands are known to lock up the serial port (including USB, which is a USB-to-serial device). Upon receiving them, UPS2000 stops all serial communications. The result is a completely unresponsive UPS, regardless of what you do — restarting NUT, rebooting the computer — can not restore connectivity, as if someone has unplugged the RS-232 cable.</p>
<p>To recover, simply power cycle the UPS: Turn off the UPS output via the front panel, then unplug the UPS from line power. Wait for the LCD front screen to go black. Finally reconnect line power and restart your UPS.</p>
<p>That being said, a serial port lockup is unlikely to happen. To our best knowledge, this driver never sends malformed commands to the UPS (it was only a problem during early development). Furthermore, due to a CRC checksum, they’re unlikely to be accidentally generated.</p>
<p>Still, we recommend to power cycle your UPS after making a cabling change, especially after changing from RS-485/USB to RS-232, just to ensure the UPS selects the correct communication interface. Also, if you have discovered a reproducible serial port lockup problem, it can be a previously unknown bug, so please make sure to file a bug report.</p> <h3>USB chip (MaxLinear/Exar RX21V1410) is unsupported</h3>
<p>As previously stated, only RS-232 is supported on all systems. On most UPS units, the USB chip RX21V1410 is used, and it requires a device-specific driver <b>xr_serial</b>, which is only available on Linux 5.12 and newer kernels.</p>
<p>On an unsupported system, the USB device can still be recognized as a USB ACM device, but in reality, communication is impossible. It can only be fixed by implementing a driver for your system, nothing can be done within NUT. Please use the RS-232 port instead.</p>
<p>Alternatively, if your unit has a WCH CH341 chip (likely only found in units made after 2022), it should have better compatibility.</p>
<p>See the previous section <b>Cabling</b> for more information.</p>
<p>Finally, in the unlike scenario that you are using NUT on Microsoft Windows, you should be able to install the USB device driver following the steps in the Huawei UPS2000 (1 kVA-3 kVA) Modbus Protocol Development Guide.</p> <h2>AUTHOR</h2>
<p>Yifeng Li &lt;tomli@tomli.me&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>•The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>

<p>•Huawei UPS2000-A (1 kVA-3 kVA) User Manual: https://support.huawei.com/enterprise/en/doc/EDOC1000084260</p>

<p>•Huawei UPS2000 (1 kVA-3 kVA) Modbus Protocol Development Guide: https://support.huawei.com/enterprise/en/doc/EDOC1000110696</p>

<p>•libmodbus home page: http://libmodbus.org</p>
