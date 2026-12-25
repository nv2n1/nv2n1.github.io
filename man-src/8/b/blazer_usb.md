---
title: "blazer_usb(8)"
name: "blazer_usb"
section: "8"
letter: "b"
url: "/docs/linux/man/8-blazer_usb/"
description: "blazer_usb – Driver for Megatec/Q1 protocol USB based UPS equipment"
---

<p>blazer_usb – Driver for Megatec/Q1 protocol USB based UPS equipment</p> <h2>SYNOPSIS</h2>
<p>blazer_usb -h</p><p>blazer_usb -a UPS_NAME [OPTIONS]</p><h2>NOTE</h2>
<p>This man page only documents the hardware-specific features of the blazer driver. For information about the core driver, see <b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8).</p> <h2>NOTE</h2>
<p>Please note that this driver is deprecated and will not receive new development. If it works for managing your devices — fine, but if you are running it to try setting up a new device, please consider the newer <b><a href="/docs/linux/man/8-nutdrv_qx/">nutdrv_qx</a></b>(8) instead, which should handle all <i>Q*</i> protocol variants for NUT.</p>
<p>Please do also report if your device works with this driver, but <b><a href="/docs/linux/man/8-nutdrv_qx/">nutdrv_qx</a></b>(8) would not actually support it with any subdriver!</p> <h2>SUPPORTED HARDWARE</h2>
<p>The blazer driver is known to work with various UPSes from Blazer, Energy Sistem, Fenton Technologies, General Electric, Mustek and many others. The NUT compatibility table lists all the known supported models. Keep in mind, however, that other models not listed there may also be supported, but haven’t been tested.</p>
<p>All devices with a serial interface (use the <b>blazer_ser</b> driver) and many with a USB interface (use the <b>blazer_usb</b> driver) are supported.</p> <h2>EXTRA ARGUMENTS</h2>
<p>You may need to override or provide defaults for some values, depending on the make and model of your UPS. The following are the ones that most likely will need changing (see <b>ups.conf</b>(5)):</p>
<p><b>default.battery.voltage.high =</b> <i>value</i></p>
<p>Maximum battery voltage that is reached after about 12 to 24 hours charging. If you want the driver to report a guesstimated <b>battery.charge</b>, you need to specify this (see BATTERY CHARGE GUESSTIMATION).</p>
<p><b>default.battery.voltage.low =</b> <i>value</i></p>
<p>Minimum battery voltage just before the UPS automatically shuts down. If you want the driver to report a guesstimated <b>battery.charge</b>, you need to specify this (see BATTERY CHARGE GUESSTIMATION).</p>
<p><b>default.battery.voltage.nominal =</b> <i>value</i>, <b>override.battery.voltage.nominal =</b> <i>value</i></p>
<p>Some devices show a wrong nominal battery voltage (or none at all), so you may need to override or set a default value.</p>
<p><b>override.battery.packs =</b> <i>value</i></p>
<p>Some devices report a part of the total battery voltage. For instance, if <b>battery.voltage.nominal</b> is 24 V, but it reports a <b>battery.voltage</b> of around 2 V, the number of <b>battery.packs</b> to correct this reading would be 12. The driver will attempt to detect this automatically, but if this fails somehow, you may want to override this value.</p>
<p><b>ondelay =</b> <i>value</i></p>
<p>Time to wait before switching on the UPS (minutes). Note that a value below 3 minutes, may cause earlier firmware versions to not switch on automatically, so it defaults to 3 minutes. The acceptable range is 0..9999 minutes.</p>
<p><b>offdelay =</b> <i>value</i></p>
<p>Time to wait before shutting down the UPS (seconds). This value is truncated to units of 6 seconds (less than 60 seconds) or 60 seconds (more than 60 seconds). Defaults to 30 seconds. The acceptable range is 12..600 seconds.</p>
<p><b>norating</b></p>
<p>Some UPSes will lock up if you attempt to read rating information from them. Setting this flag will make the driver skip this step.</p>
<p><b>novendor</b></p>
<p>Some UPSes will lock up if you attempt to read vendor information from them. Setting this flag will make the driver skip this step.</p>
<p><b>protocol =</b> <i>string</i></p>
<p>Skip autodetection of the protocol to use and only use the one specified. Supported values are <i>megatec</i>, <i>megatec/old</i>, <i>mustek</i> and <i>zinto</i>.</p>
<p><b>runtimecal =</b> <i>value,value,value,value</i></p>
<p>Parameter used in the (optional) runtime estimation. This takes two runtimes at different loads. Typically, this uses the runtime at full load and the runtime at half load. For instance, if your UPS has a rated runtime of 240 seconds at full load and 720 seconds at half load, you would enter</p> <pre>runtimecal = 240,100,720,50</pre> <p>The first load should always be higher than the second. If you have values available for loads other than 100 and 50 % respectively, you can use those too, but keep them spaced apart as far as reasonably possible. Just don’t get too close to no load (prediction of runtime depends more on idle load for the battery then).</p> <p><b>chargetime =</b> <i>value</i></p>
<p>The time needed to fully recharge the battery after being fully discharged. If not specified, the driver defaults to 43200 seconds (12 hours). Only used if <b>runtimecal</b> is also specified.</p>
<p><b>idleload =</b> <i>value</i></p>
<p>Minimum battery load used by the driver to estimate the runtime. If not specified, the driver defaults to 10%. Only used if <b>runtimecal</b> is also specified.</p> <h3>USB INTERFACE ONLY</h3>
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

<p>•https://libusb.sourceforge.io/api-1.0/group__libusb__lib.html</p> <p><b>subdriver =</b> <i>string</i></p>
<p>Select a serial-over-USB subdriver to use. You have a choice between <b>phoenix</b>, <b>ippon</b>, <b>cypress</b>, and <b>krauler</b>. When using this option, it is mandatory to also specify the <b>vendorid</b> and <b>productid</b>.</p>
<p><b>langid_fix =</b> <i>value</i></p>
<p>Apply the language ID workaround to the krauler subdriver. This is mandatory for some devices to work (LDLC, Dynamix and others). You must to provide <b>value</b> (0x409 or 0x4095), according to your device entry in NUT hardware compatibility list (HCL).</p> <h2>UPS COMMANDS</h2>
<p>This driver supports some instant commands (see <b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8)):</p>
<p><b>beeper.toggle</b></p>
<p>Toggle the UPS beeper. (Not available on some hardware.)</p>
<p><b>load.on</b></p>
<p>Turn on the load immediately.</p>
<p><b>load.off</b></p>
<p>Turn off the load immediately (see KNOWN PROBLEMS).</p>
<p><b>shutdown.return</b></p>
<p>Turn off the load and return when power is back. Uses the timers defined by <b>ondelay</b> and <b>offdelay</b>.</p>
<p><b>shutdown.stayoff</b></p>
<p>Turn off the load and remain off (see KNOWN PROBLEMS). Uses the timer defined by <b>offdelay</b>.</p>
<p><b>shutdown.stop</b></p>
<p>Stop a shutdown in progress.</p>
<p><b>test.battery.start.deep</b></p>
<p>Perform a long battery test (Not available on some hardware.)</p>
<p><b>test.battery.start.quick</b></p>
<p>Perform a (10 second) battery test.</p>
<p><b>test.battery.start</b> <i>value</i></p>
<p>Perform a battery test for the duration of <i>value</i> minutes.</p>
<p><b>test.battery.stop</b></p>
<p>Stop a running battery test (not available on some hardware.)</p> <h2>BATTERY CHARGE GUESSTIMATION</h2>
<p>Due to popular demand, this driver will report a guesstimated <b>battery.charge</b> value and optionally <b>battery.runtime</b>, provided you specified a couple of the EXTRA ARGUMENTS listed above.</p>
<p>If you specify both <b>battery.voltage.high</b> and <b>battery.voltage.low</b> in <b>ups.conf</b>(5), but don’t enter <b>runtimecal</b>, it will guesstimate the state of charge by looking at the battery voltage alone. This is not reliable under load, as this only gives reasonably accurate readings if you disconnect the load, let the battery rest for a couple of minutes and then measure the open cell voltage. This just isn’t practical if the power went out and the UPS is providing power for your systems.</p>
 <pre>                     battery.voltage - battery.voltage.low
battery.charge =  ------------------------------------------ x 100 %
                  battery.voltage.high - battery.voltage.low</pre> <p>There is a way to get better readings without disconnecting the load, but this requires one to keep track on how much (and how fast) current is going in- and out of the battery. If you specified the <b>runtimecal</b>, the driver will attempt to do this. Note however, that this heavily relies on the values you enter and that the UPS must be able to report the load as well. There are quite a couple of devices that report 0% (or any other fixed value) at all times, in which case this obviously doesn’t work.</p>
<p>The driver also has no way of determining the degradation of the battery capacity over time, so you’ll have to deal with this yourself (by adjusting the values in <b>runtimecal</b>). Also note that the driver guesses the initial state of charge based on the battery voltage, so this may be less than 100%, even when you are certain that they are full. There is just no way to reliably measure this between 0 and 100% full charge.</p>
<p>This is better than nothing (but not by much). If any of the above calculations are giving you incorrect readings, remember that you are the one who put in the values in <b>ups.conf</b>(5), so don’t complain to the author. If you need something better, consider buy an UPS that reports <b>battery.charge</b> and <b>battery.runtime</b> all by itself without the help of a NUT driver.</p> <h2>NOTES FOR THE PREVIOUS USER OF MEGATEC DRIVERS</h2>
<p>The blazer drivers having replaced the megatec ones, some configuration changes may be required by users switching to blazer.</p>
<p>Part of this, the following megatec options, in ups.conf, have to be changed:</p>
<p><b>battvolts</b></p>
<p>You need to use <i>default.battery.voltage.high</i> and <i>default.battery.voltage.low</i></p>
<p><b>dtr and rts</b></p>
<p>You need to use <i>cablepower</i></p>
<p><b>ignoreoff</b></p>
<p>This parameter can simply be discarded, since it was a wrong understanding of the specification.</p> <h2>KNOWN PROBLEMS</h2>
<p>Some UPS commands aren’t supported by all models. In most cases, the driver will send a message to the system log when the user tries to execute an unsupported command. Unfortunately, some models don’t even provide a way for the driver to check for this, so the unsupported commands will silently fail.</p>
<p>Both the <b>load.off</b> and <b>shutdown.stayoff</b> instant commands are meant to turn the load off indefinitely. However, some UPS models don’t allow this.</p>
<p>Some models report a bogus value for the beeper status (will always be <i>enabled</i> or <i>disabled</i>). So, the <b>beeper.toggle</b> command may appear to have no effect in the status reported by the driver when, in fact, it is working fine.</p>
<p>The temperature and load value is known to be bogus in some models.</p> <h2>AUTHORS</h2>
<p>•Arjen de Korte &lt;adkorte-guest at alioth.debian.org&gt;</p>

<p>•Alexander Gordeev &lt;lasaine at lvk.cs.msu.su&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-blazer_ser/">blazer_ser</a></b>(8), <b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8), <b><a href="/docs/linux/man/8-upsc/">upsc</a></b>(8), <b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8), <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8)</p> <h3>Internet Resources:</h3>
<p>•The NUT (Network UPS Tools) home page: https://www.networkupstools.org/</p>

<p>•The NUT HCL: https://www.networkupstools.org/stable-hcl.html</p>
