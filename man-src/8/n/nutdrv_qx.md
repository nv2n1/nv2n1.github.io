---
title: "nutdrv_qx(8)"
name: "nutdrv_qx"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nutdrv_qx/"
description: "nutdrv_qx – Driver for Q* protocol serial and USB based UPS equipment"
---

<p>nutdrv_qx – Driver for Q* protocol serial and USB based UPS equipment</p> <h2>SYNOPSIS</h2>
<p>nutdrv_qx -h</p><p>nutdrv_qx -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the nutdrv_qx driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>The protocol originates from Mega System Technologies, Inc. in Taiwan and was used by numerous vendors, as well as evolved over time, growing both in features and nuance incompatibilities. NUT documentation usually refers to this large family of similar dialects as the <i>Megatec Q*</i> or <i>Megatec Qx</i> protocol family.</p>
<p>The <b>nutdrv_qx</b> driver is known to work with various UPSes from <i>Armac</i>, <i>Blazer</i>, <i>Energy Sistem</i>, <i>Fenton Technologies</i>, <i>General Electric</i>, <i>Gtec</i>, <i>Hunnox</i>, <i>Masterguard</i>, <i>Mustek</i>, <i>Powercool</i>, <i>Voltronic Power</i>, <i>SKE</i> (rebranded by many, many — have I said many? — others...</p>
<p>Long story short: if your UPS came with a software called <i>Viewpower</i>, chances are high that it works with this driver with one of the <i>voltronic*</i> protocols or with the <i>mecer</i> one), and many others.</p>

<p><br/>
<b>Note</b></p><p>Due to historical reasons, two important tunables of this driver are somewhat inconveniently named <b>protocol</b> (for the Qx dialect) and <b>subdriver</b> (for USB to serial link conversion). Other multi-dialect drivers refer to their dialect modules as <b>subdrivers</b>, and actually the modular source code of nutdrv_qx also does.</p>
 
<p><br/>
<b>Note</b></p><p>Due to the amount of supported Qx dialects, and the time it takes to query for relevant combinations of commands and wait for a reply or absence thereof, in order to detect hardware/firmware support of some particular way for the driver to communicate with the device, automatic nutdrv_qx driver initialization may take about a minute. It is recommended to store the detected and reported protocol and/or subdriver values into your <b>ups.conf</b>(5) file to speed up later driver start-ups and avoid possible service timeouts.</p>
 <p>The NUT compatibility table lists all the known supported models. Keep in mind, however, that other models not listed there may also be supported, but haven’t been tested or reported back.</p>
<p>All devices with a serial interface and many with a USB interface are supported.</p> <h2>EXTRA ARGUMENTS</h2>
<p>You may need to override or provide defaults for some values, depending on the make and model of your UPS.</p>
<p>The following are the ones that most likely will need changing (see <b>ups.conf</b>(5)):</p>
<p><b>ondelay =</b> <i>value</i></p>
<p>Time to wait before switching on the UPS (seconds). This value is truncated to units of 60 seconds.</p><p>Note that a value below 3 minutes, may cause earlier firmware versions to not switch on automatically, so it defaults to 3 minutes (i.e. 180 seconds).</p>
<p>This option provides a default value for <b>ups.delay.start</b> that will then be used by the driver in the automatic shutdown sequence (i.e. calling the driver with the <b>-k</b> option, calling <b><a href="/docs/linux/man/8-upsdrvctl/">upsdrvctl</a></b>(8) with the <b>shutdown</b> option or when the FSD flag is set and <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) enters its shutdown sequence): however you can change this value ‘on the fly’ for the actual session, only for the use with instant commands, setting <b>ups.delay.start</b> with <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8).</p> <p><b>offdelay =</b> <i>value</i></p>
<p>Time to wait before shutting down the UPS (seconds). This value is truncated to units of 6 seconds (less than 60 seconds) or 60 seconds (more than 60 seconds). Defaults to 30 seconds.</p><p>This option provides a default value for <b>ups.delay.shutdown</b> that will then be used by the driver in the automatic shutdown sequence (i.e. calling the driver with the <b>-k</b> option, calling <b><a href="/docs/linux/man/8-upsdrvctl/">upsdrvctl</a></b>(8) with the <b>shutdown</b> option or when the FSD flag is set and <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) enters its shutdown sequence): however you can change this value &quot;on the fly&quot; for the actual session, only for the use with instant commands, setting <b>ups.delay.shutdown</b> with <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8).</p> <p><b>stayoff</b></p>
<p>If you set stayoff in <b>ups.conf</b>(5) when FSD arises the UPS will call a <b>shutdown.stayoff</b> shutting down after <b>ups.delay.shutdown</b> seconds and won’t return (see KNOWN PROBLEMS), otherwise (standard behaviour) the UPS will call <b>shutdown.return</b> shutting down after <b>ups.delay.shutdown</b> seconds and then turn on after <b>ups.delay.start</b> seconds (if mains meanwhile returned).</p>
<p><b>protocol =</b> <i>string</i></p>
<p>Skip autodetection of the protocol to use and only use the one specified. Supported values: <i>bestups</i>, <i>gtec</i>, <i>hunnox</i>, <i>innovart31</i>, <i>innovart33</i>, <i>masterguard</i>, <i>mecer</i>, <i>megatec</i>, <i>megatec/old</i>, <i>mustek</i>, <i>q1</i>, <i>q2</i>, <i>q6</i>, <i>voltronic</i>, <i>voltronic-axpert</i>, <i>voltronic-qs</i>, <i>voltronic-qs-hex</i> and <i>zinto</i>.</p><p>Run the driver program with the --help option to see the exact list of protocol values it would currently recognize.</p>
<p>Note that if you end up using the <i>q1</i> protocol, you may want to give a try to the <i>mecer</i>, <i>megatec</i> and <i>zinto</i> ones setting the <b>novendor</b>/<b>norating</b> flags (only one, or both).</p> <p><b>pollfreq =</b> <i>num</i></p>
<p>Set polling interval for full updates, in seconds, to reduce the message traffic. Between two polling requests, the driver will do <i>quick polls</i> dealing just with <b>ups.status</b> at an interval specified by the <b>pollinterval</b> driver option (details in <b>ups.conf</b>(5)). The default value is 30 (in seconds).</p>
<p>If your UPS doesn’t report either <b>battery.charge</b> or <b>battery.runtime</b> you may want to add the following ones in order to have guesstimated values:</p>
<p><b>default.battery.voltage.high =</b> <i>value</i></p>
<p>Maximum battery voltage that is reached after about 12 to 24 hours charging. If you want the driver to report a guesstimated <b>battery.charge</b>, you need to specify this (see BATTERY CHARGE GUESSTIMATION).</p>
<p><b>default.battery.voltage.low =</b> <i>value</i></p>
<p>Minimum battery voltage just before the UPS automatically shuts down. If you want the driver to report a guesstimated <b>battery.charge</b>, you need to specify this (see BATTERY CHARGE GUESSTIMATION).</p>
<p><b>default.battery.voltage.nominal =</b> <i>value</i>, <b>override.battery.voltage.nominal =</b> <i>value</i></p>
<p>Some devices show a wrong nominal battery voltage (or none at all), so you may need to override or set a default value.</p>
<p><b>override.battery.packs =</b> <i>value</i></p>
<p>Some devices &quot;natively&quot; report just a part of the total battery voltage (see also <b>battery_voltage_reports_one_pack</b> below).</p><p>For instance, if <b>battery.voltage.nominal</b> is 24 V, but it reports a <b>battery.voltage</b> of around 2 V, the number of <b>battery.packs</b> to correct this reading would be 12.</p>
<p>The driver will attempt to detect this number automatically, but if this fails somehow, you may want to override this value.</p>
<p>Note that this is primarily useful for &quot;guesstimation&quot; of battery.charge and/or battery.runtime (with runtimecal setting), if those readings are not provided by the device directly.</p> <p><b>battery_voltage_reports_one_pack</b></p>
<p>Some devices &quot;natively&quot; report just report a part of the total battery voltage (see also <b>override.battery.packs</b> above, if that value is not reported by the device or properly guessed by the driver otherwise).</p><p>If this flag is set, most of the subdrivers (except those which know about more complicated device-specific nuances, currently: <b>ablerex</b>, <b>masterguard</b> and <b>voltronic-qs-hex</b>) adjust their ultimately reported <b>battery.voltage</b> value as a multiple of <b>battery.packs</b> and &quot;native&quot; <b>battery.voltage</b>).</p>
<p>Note this is primarily useful for consistent diagnostics and graphing of the numbers, and should not impact the &quot;guesstimation&quot; of battery.charge and/or battery.runtime — so rather a cosmetic adjustment, than critical.</p> <p><b>runtimecal =</b> <i>value,value,value,value</i></p>
<p>Parameter used in the (optional) runtime estimation. This takes two runtimes at different loads. Typically, this uses the runtime at full load and the runtime at half load. For instance, if your UPS has a rated runtime of 240 seconds at full load and 720 seconds at half load, you would enter</p> <pre>runtimecal = 240,100,720,50</pre> <p>The first load should always be higher than the second. If you have values available for loads other than 100 and 50 % respectively, you can use those too, but keep them spaced apart as far as reasonably possible. Just don’t get too close to no load (prediction of runtime depends more on idle load for the battery then).</p> <p><b>chargetime =</b> <i>value</i></p>
<p>The time needed to fully recharge the battery after being fully discharged. If not specified, the driver defaults to 43200 seconds (12 hours). Only used if <b>runtimecal</b> is also specified.</p>
<p><b>idleload =</b> <i>value</i></p>
<p>Minimum battery load used by the driver to estimate the runtime. If not specified, the driver defaults to 10%. Only used if <b>runtimecal</b> is also specified.</p> <h3>BESTUPS, INNOVART31, INNOVART33, MECER, MEGATEC, MEGATEC/OLD, MUSTEK, Q1, Q2, Q6, VOLTRONIC-QS, VOLTRONIC-QS-HEX, ZINTO PROTOCOLS</h3>
<p><b>ignoresab</b></p>
<p>Some UPSes incorrectly report the ‘Shutdown Active’ bit as always on, consequently making the driver believe the UPS is nearing a shutdown (and, as a result, ups.status always contains FSD... and you know what this means). Setting this flag will make the driver ignore the ‘Shutdown Active’ bit.</p> <h3>MECER, MEGATEC, MEGATEC/OLD, MUSTEK, ZINTO PROTOCOLS</h3>
<p><b>ondelay</b></p>
<p>The acceptable range is 0..599940 seconds.</p>
<p><b>offdelay</b></p>
<p>The acceptable range is 12..600 seconds.</p>
<p><b>norating</b></p>
<p>Some UPSes will lock up if you attempt to read rating information from them. Setting this flag will make the driver skip this step.</p>
<p><b>novendor</b></p>
<p>Some UPSes will lock up if you attempt to read vendor information from them. Setting this flag will make the driver skip this step.</p> <h3>BESTUPS PROTOCOL</h3>
<p><b>ondelay</b></p>
<p>The acceptable range is 60..599940 seconds.</p>
<p><b>offdelay</b></p>
<p>The acceptable range is 12..5940 seconds.</p>
<p><b>pins_shutdown_mode =</b> <i>value</i></p>
<p>Set shutdown mode functionality of Pin 1 and Pin 7 on the UPS DB9 communication port (Per Best Power’s EPS-0059) to <i>value</i> [0..6].</p> <h3>MASTERGUARD PROTOCOL</h3>
<p><b>slave_addr =</b> <i>value</i></p>
<p>Make the claim function verify it’s talking to the specified <i>slave address</i> (<b>ups.id</b>). Safeguard against talking to the wrong one of several identical UPSes on the same USB bus. Note that when changing <b>ups.id</b> (through <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8)) the driver will continue to talk to the UPS with the new <i>slave address</i>, but won’t claim it again on restart until the <b>slave_addr</b> parameter is adjusted.</p> <h3>INNOVART31, INNOVART33, Q1, Q2, Q6 PROTOCOLS</h3>
<p><b>ondelay</b></p>
<p>The acceptable range is 0..599940 seconds.</p>
<p><b>offdelay</b></p>
<p>The acceptable range is 12..600 seconds.</p> <h3>Q2, Q6 PROTOCOLS</h3>
<p><b>nooutstats</b></p>
<p>Some UPSes don’t support WA command which returns output load stats. Using this flag will make the driver ignore these requests.</p> <h3>VOLTRONIC-QS, VOLTRONIC-QS-HEX PROTOCOLS</h3>
<p><b>ondelay</b></p>
<p>The acceptable range is 60..599940 seconds.</p>
<p><b>offdelay</b></p>
<p>The acceptable range is 12..540 seconds.</p> <h3>VOLTRONIC-AXPERT PROTOCOL</h3>
<p><br/>
<b>Note</b></p><p>This protocol is currently largely experimental, many features may be only exposed in specially configured builds of the NUT driver program.</p>
 <p><b>reset_to_default</b></p>
<p>Reset capability options and their limits to safe default values</p>
<p><b>bypass_alarm</b></p>
<p>Alarm (BEEP!) at Bypass Mode [enabled/disabled]</p>
<p><b>battery_alarm</b></p>
<p>Alarm (BEEP!) at Battery Mode [enabled/disabled]</p> <h3>VOLTRONIC PROTOCOL</h3>
<p>The following options are supported only by the <i>voltronic</i> protocol. Not all of them are available on all the UPSes supported by this protocol.</p>
<p><b>ondelay</b></p>
<p>The acceptable range is 0..599940 seconds.</p>
<p><b>offdelay</b></p>
<p>The acceptable range is 12..5940 seconds.</p>
<p><b>battery_number =</b> <i>value</i></p>
<p>Set number of batteries that make a pack to <i>value</i> [1..9]. This setting will change the charge and runtime estimation reported by the UPS.</p>
<p><b>output_phase_angle =</b> <i>value</i></p>
<p>Changes output phase angle to the provided value [000, 120, 180, 240]°.</p>
<p><b>UPS CAPABILITY SETTINGS</b> <br/>
</p> <p><b>reset_to_default</b></p>
<p>Reset capability options and their voltage and frequency limits to safe default values. (<b>Doable only when the UPS is in Standby Mode</b>)</p><p>Note that setting this option will reset also <b>ups.start.auto</b>, <b>battery.protection</b>, <b>battery.energysave</b>, <b>ups.start.battery</b>, <b>outlet.0.switchable</b>, <b>input.transfer.high</b>, <b>input.transfer.low</b>, <b>input.frequency.high</b> and <b>input.frequency.low</b>.</p> <p>These UPSes can be fine-tuned to suit your needs enabling or disabling the following options (the driver should tell you which one the UPS is capable of on startup: the settable ones will be reported either are <i>enabled</i> or <i>disabled</i> in the logs):</p>
<p><b>alarm_control =</b> <i>string</i></p>
<p>Enable or disable alarm (BEEP!) [enabled/disabled]. Settable also ‘on the fly’ with <b>beeper.enable</b> and <b>beeper.disable</b> instant commands.</p>
<p><b>bypass_alarm =</b> <i>string</i></p>
<p>Enable or disable alarm (BEEP!) at Bypass Mode [enabled/disabled].</p>
<p><b>battery_alarm =</b> <i>string</i></p>
<p>Enable or disable alarm (BEEP!) at Battery Mode [enabled/disabled].</p>
<p><b>bypass_when_off =</b> <i>string</i></p>
<p>Enable or disable bypass when the UPS is Off [enabled/disabled]. If enabled, AC will directly provide power to connected devices when the UPS is off.</p>
<p><b>bypass_forbidding =</b> <i>string</i></p>
<p>Enable or disable Bypass Forbidding [enabled/disabled]. If enabled, the UPS will not transfer to bypass mode under any condition.</p>
<p><b>converter_mode =</b> <i>string</i></p>
<p>Enable or disable Converter Mode [enabled/disabled]. When input frequency is within 40 Hz to 70 Hz, the UPS can be set at a constant output frequency, 50 Hz or 60 Hz. The UPS will still charge battery under this mode.</p>
<p><b>eco_mode =</b> <i>string</i></p>
<p>Enable or disable ECO Mode [enabled/disabled]. When input voltage/frequency are within acceptable range, the UPS will bypass voltage to output for energy saving. PFC and INVERTER are still active at this mode. Settable also &quot;on the fly&quot; with <b>bypass.start</b> and <b>bypass.stop</b> instant commands.</p>
<p><b>advanced_eco_mode =</b> <i>string</i></p>
<p>Enable or disable Advanced ECO Mode [enabled/disabled]. When input voltage/frequency are within acceptable range, the UPS will bypass voltage to output for energy saving. PFC and INVERTER are off at this mode.</p>
<p><b>battery_open_status_check =</b> <i>string</i></p>
<p>Enable or disable Battery Open Status Check [enabled/disabled]. If enabled, when the UPS is turned on, it will check if the battery is connected or not.</p>
<p><b>site_fault_detection =</b> <i>string</i></p>
<p>Enable or disable site fault detection [enabled/disabled]. If enabled, the UPS will beep when the input neutral and hot wires are reversed.</p>
<p><b>constant_phase_angle =</b> <i>string</i></p>
<p>Enable or disable Constant Phase Angle Function (output and input phase angles are not equal) [enabled/disabled].</p>
<p><b>limited_runtime_on_battery =</b> <i>string</i></p>
<p>Enable or disable limited runtime on battery mode [enabled/disabled].</p> <p><b>BYPASS MODE VOLTAGE/FREQUENCY LIMITS</b> <br/>
</p> <p>Variables to fine-tune voltage and frequency limits for Bypass mode. These limits are reset to safe default values by <b>reset_to_default</b>.</p>
<p>If AC voltage and frequency are within acceptable range, Bypass mode will be used (If the UPS is capable of and it’s enabled).</p>
<p>Since these values are device-specific, if your UPS support them, you will get their settable limits printed in the logs on startup.</p>
<p><b>max_bypass_volt =</b> <i>value</i></p>
<p>Maximum voltage for Bypass Mode (V).</p>
<p><b>min_bypass_volt =</b> <i>value</i></p>
<p>Minimum voltage for Bypass Mode (V).</p>
<p><b>max_bypass_freq =</b> <i>value</i></p>
<p>Maximum frequency for Bypass Mode (Hz).</p>
<p><b>min_bypass_freq =</b> <i>value</i></p>
<p>Minimum frequency for Bypass Mode (Hz).</p> <p><b>OPTIONS SPECIFIC FOR P31 UPSES</b> <br/>
</p> <p>The following options are available only on P31 UPSes.</p>
<p><b>work_range_type =</b> <i>string</i></p>
<p>Device grid working range for P31 UPSes [Appliance/UPS].</p> <p><b>TESTING</b> <br/>
</p> <p>This protocol comes with a couple of functions that are not enabled by default because of the lack of knowledge of some part of the communication protocol used by these UPSes by your friendly neighborhood developer. Since these functions are supposed to be queries to the UPS for some kind of information, they <i>should</i> not make your UPS go boom. So if you are brave enough to risk your UPS and attached devices' life to help the developers, this will be very appreciated. <b>Do it at your own risk</b>.</p>
<p><b>testing</b></p>
<p>If invoked the driver will exec also commands that still need testing.</p> <h3>SERIAL INTERFACE ONLY</h3>
<p><b>cablepower =</b> <i>string</i></p>
<p>By default the driver will set DTR and clear RTS (<i>normal</i>). If you find that your UPS isn’t detected or the communication with the UPS is unreliable, you may try if clear DTR and set RTS (<i>reverse</i>), set DTR and RTS (<i>both</i>) or clear DTR and RTS (<i>none</i>) improves this situation.</p> <h3>USB INTERFACE ONLY</h3>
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
<p>Select a serial-over-USB subdriver to use. You have a choice between <b>ablerex</b>, <b>armac</b>, <b>cypress</b>, <b>fabula</b>, <b>fuji</b>, <b>gtec</b>, <b>hunnox</b>, <b>ippon</b>, <b>krauler</b>, <b>phoenix</b>, <b>phoenixtec</b>, <b>sgs</b> and <b>snr</b>.</p><p>Run the driver program with the --help option to see the exact list of subdriver values it would currently recognize.</p>

<p><br/>
<b>Note</b>
<br/>
When using this option, it is mandatory to also specify the <b>vendorid</b> and <b>productid</b> matching parameters.</p> <p><b>langid_fix =</b> <i>value</i></p>
<p>Apply the language ID workaround to the <b>krauler</b> subdriver. This is mandatory for some devices to work (LDLC, Dynamix and others). You must provide <b>value</b> (0x409 or 0x4095), according to your device entry in NUT hardware compatibility list (HCL).</p>
<p><b>noscanlangid</b></p>
<p>If this flag is set, don’t autoscan valid range for langid.</p>
<p><b>IMPLEMENTATION NOTES</b> <br/>
</p> <p><b></b><i>armac</i><b> subdriver</b></p>
<p>The Armac communication subdriver reproduces a communication protocol used by an old release of &quot;PowerManagerII&quot; software, which doesn’t seem to be Armac specific: its banner is &quot;2004 Richcomm Technologies, Inc. Dec 27 2005 ver 1.1.&quot; Maybe other Richcomm UPSes would work with this — maybe better than with the older standalone richcomm_usb driver.</p>
<p><b></b><i>fabula</i><b> subdriver</b></p>
<p>This subdriver, meant to be used with the <i>megatec</i> protocol, does <b>not</b> support the various <b>test.battery</b> commands. Plus, the <b>shutdown.return</b> command ignores the values set in <i>ups.delay.start</i>/<b>ondelay</b> and makes the UPS turn on the load as soon as power is back.</p>
<p><b></b><i>gtec</i><b> subdriver</b></p>
<p>Currently, the Gtec specific support is only known to work with USB devices (tested with a Gtec ZP120N), and was not seen with Serial port.</p><p>This mode is not automatically detected, and should be enabled manually in your <i>ups.conf</i>, e.g.:</p>
 <pre>[gtec-ups]
    driver = &quot;nutdrv_qx&quot;
    port = &quot;auto&quot;
    subdriver = &quot;gtec&quot;
    protocol = &quot;gtec&quot;</pre> <p>Other subdrivers and protocol implementations (including <b><a href="/docs/linux/man/8-blazer_usb/">blazer_usb</a></b>(8)) sort of work, but both have two problems:</p>

<p>•They use the simple &quot;Q1&quot; query, which doesn’t report the result of the latest battery test.</p>
<p>•For some reason the UPS reports normal battery voltage even when the battery is completely disconnected. So you won’t know the battery is dead until a power failure.</p>

<p>•This driver sends the more advanced &quot;Q4&quot; request instead. Here the answer includes status letters with more information than the Q1 binary flags, including battery status.</p> 
<p>•USB reply is read in 8-byte chunks, which causes the UPS to disconnect from USB. The UPS reconnects in a second, but it still breaks the initialization of nutdrv_qx, where the query is sent twice in a short time (unlike blazer_usb).</p>
<p>•The solution is simple: read the whole reply at once.</p> <p><b></b><i>hunnox</i><b> subdriver</b></p>
<p>This protocol subdriver is closely related to <i>fabula</i> one, with a few tweaks for devices not directly supported by that driver.</p>
<p><b></b><i>fuji</i><b> subdriver</b></p>
<p>This subdriver, meant to be used with the <i>megatec</i> protocol, does <b>not</b> support the <b>shutdown.stayoff</b> and <b>load.off</b> commands. Plus, the <b>shutdown.return</b> command ignores the values set in <i>ups.delay.start</i>/<b>ondelay</b> and makes the UPS turn on the load as soon as power is back.</p>
<p><b></b><i>krauler</i><b> subdriver</b></p>
<p>This subdriver, meant to be used with the <i>megatec</i> protocol, does <b>not</b> support the shutdown commands, i.e.: <b>shutdown.return</b>, <b>shutdown.stayoff</b> and <b>load.off</b>.</p>
<p><b></b><i>snr</i><b> subdriver</b></p>
<p>This subdriver, meant to be used with the <i>megatec</i> protocol, does <b>not</b> support the shutdown commands, i.e.: <b>shutdown.return</b>, <b>shutdown.stayoff</b> and <b>load.off</b>.</p> <h2>UPS COMMANDS</h2>
<p>This driver supports some instant commands (see <b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8)):</p>
<p><b>beeper.toggle</b></p>
<p>Toggle the UPS beeper. (Not available on some hardware)</p>
<p><b>load.on</b></p>
<p>Turn on the load immediately. (Not available on some hardware)</p>
<p><b>load.off</b></p>
<p>Turn off the load immediately (see KNOWN PROBLEMS).</p>
<p><b>shutdown.return</b></p>
<p>Turn off the load and return when power is back. Uses the timers defined by <b>ups.delay.start</b> and <b>ups.delay.shutdown</b>.</p>
<p><b>shutdown.stayoff</b></p>
<p>Turn off the load and remain off (see KNOWN PROBLEMS). Uses the timer defined by <b>ups.delay.shutdown</b>.</p>
<p><b>shutdown.stop</b></p>
<p>Stop a shutdown in progress.</p>
<p><b>test.battery.start.deep</b></p>
<p>Perform a long battery test. (Not available on some hardware)</p>
<p><b>test.battery.start.quick</b></p>
<p>Perform a quick (10 second) battery test.</p>
<p><b>test.battery.stop</b></p>
<p>Stop a running battery test. (Not available on some hardware)</p> <h3>BESTUPS, INNOVART31, INNOVART33, MECER, MEGATEC, MEGATEC/OLD, MUSTEK, Q1, Q2, Q6, ZINTO PROTOCOLS</h3>
<p><b>test.battery.start</b> <i>value</i></p>
<p>Perform a battery test for the duration of <i>value</i> seconds (truncated to 60 seconds) [60..5940].</p> <h3>MASTERGUARD PROTOCOL</h3>
<p><b>beeper.enable</b></p>
<p>Enable the UPS beeper.</p>
<p><b>beeper.disable</b></p>
<p>Disable the UPS beeper.</p>
<p><b>test.battery.start</b> <i>value</i></p>
<p>Perform a battery test for the duration of <i>value</i> seconds (truncated to 60 seconds) [0..5940]. This value is truncated to units of 6 seconds (less than 60 seconds) or 60 seconds (more than 60 seconds).</p>
<p><b>bypass.start</b></p>
<p>Put the UPS in bypass mode</p>
<p><b>bypass.stop</b></p>
<p>Take the UPS in normal mode</p>
<p><b>VOLTRONIC POWER P98 UNITS (WITH MECER PROTOCOL)</b> <br/>
</p> <p><b>test.battery.start</b> <i>value</i></p>
<p>Perform a battery test for the duration of <i>value</i> seconds (truncated to 60 seconds) [12..5940]. This value is truncated to units of 6 seconds (less than 60 seconds) or 60 seconds (more than 60 seconds).</p> <h3>VOLTRONIC PROTOCOL</h3>
<p>The following instant commands are available for the <i>voltronic</i> protocol. Not all of them are available on all the UPSes supported by this protocol.</p>
<p><b>beeper.enable</b></p>
<p>Enable the UPS beeper.</p>
<p><b>beeper.disable</b></p>
<p>Disable the UPS beeper.</p>
<p><b>test.battery.start</b> <i>value</i></p>
<p>Perform a battery test for the duration of <i>value</i> seconds [12..5940]. This value is truncated to units of 6 seconds (less than 60 seconds) or 60 seconds (more than 60 seconds).</p>
<p><b>outlet.1.load.off</b></p>
<p>Turn off outlet 1 load immediately.</p>
<p><b>outlet.1.load.on</b></p>
<p>Turn on outlet 1 load immediately.</p>
<p><b>outlet.2.load.off</b></p>
<p>Turn off outlet 2 load immediately.</p>
<p><b>outlet.2.load.on</b></p>
<p>Turn on outlet 2 load immediately.</p>
<p><b>outlet.3.load.off</b></p>
<p>Turn off outlet 3 load immediately.</p>
<p><b>outlet.3.load.on</b></p>
<p>Turn on outlet 3 load immediately.</p>
<p><b>outlet.4.load.off</b></p>
<p>Turn off outlet 4 load immediately.</p>
<p><b>outlet.4.load.on</b></p>
<p>Turn on outlet 4 load immediately.</p>
<p><b>bypass.start</b></p>
<p>Put the UPS in ECO Mode.</p>
<p><b>bypass.stop</b></p>
<p>Take the UPS out of ECO Mode.</p> <h2>BATTERY CHARGE GUESSTIMATION</h2>
<p>Due to popular demand, this driver will report a guesstimated <b>battery.charge</b> and optionally <b>battery.runtime</b>, provided you specified a couple of the EXTRA ARGUMENTS listed above.</p>
<p>If you specify both <b>battery.voltage.high</b> and <b>battery.voltage.low</b> in <b>ups.conf</b>(5), but don’t enter <b>runtimecal</b>, it will guesstimate the state of charge by looking at the battery voltage alone. This is not reliable under load, as this only gives reasonably accurate readings if you disconnect the load, let the battery rest for a couple of minutes and then measure the open cell voltage. This just isn’t practical if the power went out and the UPS is providing power for your systems.</p>
 <pre>                     battery.voltage - battery.voltage.low
battery.charge =  ------------------------------------------ x 100 %
                  battery.voltage.high - battery.voltage.low</pre> <p>There is a way to get better readings without disconnecting the load but this requires one to keep track on how much (and how fast) current is going in and out of the battery. If you specified the <b>runtimecal</b>, the driver will attempt to do this. Note however, that this heavily relies on the values you enter and that the UPS must be able to report the load as well. There are quite a couple of devices that report 0 % (or any other fixed value) at all times, in which case this obviously doesn’t work.</p>
<p>The driver also has no way of determining the degradation of the battery capacity over time, so you’ll have to deal with this yourself (by adjusting the values in <b>runtimecal</b>). Also note that the driver guesses the initial state of charge based on the battery voltage, so this may be less than 100 %, even when you are certain that they are full. There is just no way to reliably measure this between 0 and 100 % full charge.</p>
<p>This is better than nothing (but not by much). If any of the above calculations is giving you incorrect readings, you are the one that put in the values in <b>ups.conf</b>(5), so don’t complain with the author. If you need something better, buy a UPS that reports <b>battery.charge</b> and <b>battery.runtime</b> all by itself without the help of a NUT driver.</p> <h2>NOTES FOR THE PREVIOUS USER OF MEGATEC DRIVERS</h2>
<p>The <b>nutdrv_qx</b> driver having replaced the megatec ones, some configuration changes may be required by users switching to <b>nutdrv_qx</b>.</p>
<p>Part of this, the following megatec options, in <b>ups.conf</b>(5), have to be changed:</p>
<p><b>battvolts</b></p>
<p>You need to use <i>default.battery.voltage.high</i> and <i>default.battery.voltage.low</i></p>
<p><b>dtr</b> and <b>rts</b></p>
<p>You need to use <i>cablepower</i></p>
<p><b>ignoreoff</b></p>
<p>This parameter can simply be discarded, since it was a wrong understanding of the specification.</p> <h2>NOTES FOR THE PREVIOUS USER OF BLAZER DRIVERS</h2>
<p>The <b>nutdrv_qx</b> driver having replaced the blazer ones, some configuration changes may be required by users switching to <b>nutdrv_qx</b>.</p>
<p>Part of this, the following blazer options, in <b>ups.conf</b>(5), have to be changed:</p>
<p><b>ondelay</b></p>
<p>While the previous blazer drivers expected minutes, the new <b>nutdrv_qx</b> driver wants seconds.</p>
<p>The following instant command has also been changed:</p>
<p><b>test.battery.start</b> <i>value</i></p>
<p>While the old blazer drivers expected a <i>value</i> in minutes, the <b>nutdrv_qx</b> driver wants a <i>value</i> in seconds.</p> <h2>NOTES FOR THE PREVIOUS USER OF BESTUPS DRIVER</h2>
<p>The <b>nutdrv_qx</b> driver having replaced the bestups one, some configuration changes may be required by users switching to <b>nutdrv_qx</b>.</p>
<p>Part of this, the following bestups options, in <b>ups.conf</b>(5), are no longer supported by this driver:</p>
<p><b>nombattvolt</b>, <b>battvoltmult</b></p>
<p>See BATTERY CHARGE GUESSTIMATION.</p>
<p><b>ID</b></p>
<p>Discarded.</p> <h2>NOTES FOR THE PREVIOUS USER OF VOLTRONIC DRIVERS</h2>
<p>The <b>nutdrv_qx</b> driver having replaced the voltronic ones, some configuration changes may be required by users switching to <b>nutdrv_qx</b>.</p>
<p>Part of this, the following voltronic options, in <b>ups.conf</b>(5), have to be changed:</p>
<p><b>ondelay</b></p>
<p>While the previous voltronic drivers expected minutes, the new <b>nutdrv_qx</b> driver wants seconds. It no longer defaults to 0 minutes but to 3 minutes (i.e. 180 seconds) for compatibility with the users switching from the old blazer drivers.</p>
<p><b>battnumb</b></p>
<p>This option has been renamed to <b>battery_number</b>.</p>
<p>The following options are no longer supported by this driver, you can now change them more conveniently &quot;on the fly&quot; calling <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8) with the appropriate NUT variable — provided that your UPS supports them.</p>
<table> <tr> <td style="vertical-align: top;"><b>battpacks</b></td> <td style="vertical-align: top;">→ <b>battery.packs</b> Set number of battery packs in parallel [1..99]. This setting will change the charge and runtime estimation reported by the UPS.</td> </tr> <tr> <td style="vertical-align: top;"><b>battlow</b></td> <td style="vertical-align: top;">→ <b>battery.voltage.low</b> Set minimum battery voltage just before the UPS automatically shuts down. This setting will change the charge and runtime estimation reported by the UPS.</td> </tr> <tr> <td style="vertical-align: top;"><b>auto_reboot</b></td> <td style="vertical-align: top;">→ <b>ups.start.auto</b> Enable or disable auto reboot [enabled/disabled]. If enabled, the UPS will auto recover when AC power returns.</td> </tr> <tr> <td style="vertical-align: top;"><b>battery_protection</b></td> <td style="vertical-align: top;">→ <b>battery.protection</b> Enable or disable battery deep discharge protection [enabled/disabled].</td> </tr> <tr> <td style="vertical-align: top;"><b>energy_saving</b></td> <td style="vertical-align: top;">→ <b>battery.energysave</b> Enable or disable Green power function [enabled/disabled]. If enabled, for energy saving, the UPS will auto off when there is no load.</td> </tr> <tr> <td style="vertical-align: top;"><b>cold_start</b></td> <td style="vertical-align: top;">→ <b>ups.start.battery</b> Enable or disable Cold Start [enabled/disabled]. If enabled, the UPS can be turned on also if AC is not connected to the UPS.</td> </tr> <tr> <td style="vertical-align: top;"><b>outlet_control</b></td> <td style="vertical-align: top;">→ <b>outlet.0.switchable</b> Enable or disable programmable outlets control at battery mode [enabled/disabled]. If enabled, the UPS will cut off programmable outlets after backup time (set through <b>outlet.</b>{<b>1</b>,<b>2</b>,<b>3</b>,<b>4</b>}<b>.delay.shutdown</b>) arrives. If disabled, the UPS will provide continuous power to programmable outlets until the battery is running out.</td> </tr> <tr> <td style="vertical-align: top;"><b>max_eco_volt</b></td> <td style="vertical-align: top;">→ <b>input.transfer.high</b> Maximum voltage for ECO Mode (V). If AC voltage is within acceptable range, ECO mode will be used (If the UPS is capable of and it’s enabled).</td> </tr> <tr> <td style="vertical-align: top;"><b>min_eco_volt</b></td> <td style="vertical-align: top;">→ <b>input.transfer.low</b> Minimum voltage for ECO Mode (V). If AC voltage is within acceptable range, ECO mode will be used (If the UPS is capable of and it’s enabled).</td> </tr> <tr> <td style="vertical-align: top;"><b>max_eco_freq</b></td> <td style="vertical-align: top;">→ <b>input.frequency.high</b> Maximum frequency for ECO Mode (Hz). If AC frequency is within acceptable range, ECO mode will be used (If the UPS is capable of and it’s enabled).</td> </tr> <tr> <td style="vertical-align: top;"><b>min_eco_freq</b></td> <td style="vertical-align: top;">→ <b>input.frequency.low</b> Minimum frequency for ECO Mode (Hz). If AC frequency is within acceptable range, ECO mode will be used (If the UPS is capable of and it’s enabled).</td> </tr> <tr> <td style="vertical-align: top;"><b>outlet1_delay</b></td> <td style="vertical-align: top;">→ <b>outlet.1.delay.shutdown</b> Delay time before programmable outlet 1 shuts down the load when on battery mode [0..59940] (seconds).</td> </tr> <tr> <td style="vertical-align: top;"><b>outlet2_delay</b></td> <td style="vertical-align: top;">→ <b>outlet.2.delay.shutdown</b> Delay time before programmable outlet 2 shuts down the load when on battery mode [0..59940] (seconds).</td> </tr> <tr> <td style="vertical-align: top;"><b>outlet3_delay</b></td> <td style="vertical-align: top;">→ <b>outlet.3.delay.shutdown</b> Delay time before programmable outlet 3 shuts down the load when on battery mode [0..59940] (seconds).</td> </tr> <tr> <td style="vertical-align: top;"><b>outlet4_delay</b></td> <td style="vertical-align: top;">→ <b>outlet.4.delay.shutdown</b> Delay time before programmable outlet 4 shuts down the load when on battery mode [0..59940] (seconds).</td> </tr> <tr> <td style="vertical-align: top;"><b>batt_type</b></td> <td style="vertical-align: top;">→ <b>battery.type</b> Battery type (for P31 UPSes only) [Li/Flooded/AGM].</td> </tr>
</table>
 <h2>KNOWN PROBLEMS</h2>
<p>Some UPS commands aren’t supported by all models. In most cases, the driver will send a message to the system log when the user tries to execute an unsupported command. Unfortunately, some models don’t even provide a way for the driver to check for this, so the unsupported commands will silently fail.</p>
<p>Both the <b>load.off</b> and <b>shutdown.stayoff</b> instant commands are meant to turn the load off indefinitely. However, some UPS models don’t allow this.</p>
<p>Some models report a bogus value for the beeper status (will always be <i>enabled</i> or <i>disabled</i>). So, the <b>beeper.toggle</b> command may appear to have no effect in the status reported by the driver when, in fact, it is working fine.</p>
<p>The temperature and load value is known to be bogus in some models.</p> <h3>MASTERGUARD UNITS</h3>
<p>The driver is supposed to support both &quot;new&quot; A series (A700/1000/2000/3000 and their -19 cousins) and E series (E60/100/200) but was tested only on A due to lack of E hardware.</p>
<p>VOLTRONIC-AXPERT UNITS</p>
 <pre>This protocol supports Voltronic Power Axpert inverters, based on P30 protocol
(used e.g. in photovoltaic equipment, often paired with an UPS charged by the
solar panels).
The code is currently largely experimental, with data point and command names
not aligned with concepts that are part of NUT standard vocabulary (this many
of them are prefixed with `experimental.` namespace). In fact,  many features
may be only exposed in specially configured builds of the NUT driver program.
VOLTRONIC-QS UNITS</pre> <p>Both <b>load.off</b> and <b>shutdown.stayoff</b> instant commands are known to work as expected (i.e. turn the load off indefinitely) only if mains is present, otherwise, as soon as mains returns the load will be powered.</p>
<p>After issuing a <b>shutdown.return</b> instant command, the UPS won’t wait <b>ondelay</b> before powering on the load, provided the following conditions are met:</p>

<p>•if the load has been previously (no matter how long before) powered off through <b>load.off</b>/<b>shutdown.stayoff</b> <i>and</i> powered on through <b>load.on</b>/<b>shutdown.stop</b> <i>and</i></p>

<p>•if AC wasn’t cut after issuing the <b>load.off</b>/<b>shutdown.stayoff</b> (i.e. the UPS didn’t turn itself off) <i>and</i></p>

<p>•if there’s a power outage after issuing the <b>shutdown.return</b> command</p>
<p>In this case, as soon as mains returns the load will be powered.</p> <h3>VOLTRONIC-QS-HEX UNITS</h3>
<p><b>shutdown.return</b>, <b>load.off</b>, and <b>shutdown.stayoff</b> instant commands are known to work as expected only if mains is present, otherwise, as soon as mains returns the load will be powered.</p> <h2>UPS WARNINGS (VOLTRONIC PROTOCOL)</h2>
<p>The UPSes supported by <i>voltronic</i> protocol report warnings through a 64bit flag (bit1bit2...bit63bit64) where 1 means that a warning arose, while 0 means no warning. Since more than one warning at a time can be signaled, and because of the limited space in the ups.alarm variable, if the length of the warnings exceeds that of ups.alarms variable, they will be reported as bits. If you want to know the explanation of that bit you can either watch the log or see the next table (unlisted bits equal to unknown warnings).</p>
<p><b>Table 1. UPS Warnings for <i>voltronic</i> UPSes</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>#</b></td> <td style="vertical-align: top;"><b>Corresponding Warning</b></td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">Battery disconnected</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Neutral not connected</td> </tr> <tr> <td style="vertical-align: top;">3</td> <td style="vertical-align: top;">Site fault</td> </tr> <tr> <td style="vertical-align: top;">4</td> <td style="vertical-align: top;">Phase sequence incorrect</td> </tr> <tr> <td style="vertical-align: top;">5</td> <td style="vertical-align: top;">Phase sequence incorrect in bypass</td> </tr> <tr> <td style="vertical-align: top;">6</td> <td style="vertical-align: top;">Input frequency unstable in bypass</td> </tr> <tr> <td style="vertical-align: top;">7</td> <td style="vertical-align: top;">Battery overcharged</td> </tr> <tr> <td style="vertical-align: top;">8</td> <td style="vertical-align: top;">Low battery</td> </tr> <tr> <td style="vertical-align: top;">9</td> <td style="vertical-align: top;">Overload alarm</td> </tr> <tr> <td style="vertical-align: top;">10</td> <td style="vertical-align: top;">Fan alarm</td> </tr> <tr> <td style="vertical-align: top;">11</td> <td style="vertical-align: top;">EPO enabled</td> </tr> <tr> <td style="vertical-align: top;">12</td> <td style="vertical-align: top;">Unable to turn on UPS</td> </tr> <tr> <td style="vertical-align: top;">13</td> <td style="vertical-align: top;">Over temperature alarm</td> </tr> <tr> <td style="vertical-align: top;">14</td> <td style="vertical-align: top;">Charger alarm</td> </tr> <tr> <td style="vertical-align: top;">15</td> <td style="vertical-align: top;">Remote auto shutdown</td> </tr> <tr> <td style="vertical-align: top;">16</td> <td style="vertical-align: top;">L1 input fuse not working</td> </tr> <tr> <td style="vertical-align: top;">17</td> <td style="vertical-align: top;">L2 input fuse not working</td> </tr> <tr> <td style="vertical-align: top;">18</td> <td style="vertical-align: top;">L3 input fuse not working</td> </tr> <tr> <td style="vertical-align: top;">19</td> <td style="vertical-align: top;">Positive PFC abnormal in L1</td> </tr> <tr> <td style="vertical-align: top;">20</td> <td style="vertical-align: top;">Negative PFC abnormal in L1</td> </tr> <tr> <td style="vertical-align: top;">21</td> <td style="vertical-align: top;">Positive PFC abnormal in L2</td> </tr> <tr> <td style="vertical-align: top;">22</td> <td style="vertical-align: top;">Negative PFC abnormal in L2</td> </tr> <tr> <td style="vertical-align: top;">23</td> <td style="vertical-align: top;">Positive PFC abnormal in L3</td> </tr> <tr> <td style="vertical-align: top;">24</td> <td style="vertical-align: top;">Negative PFC abnormal in L3</td> </tr> <tr> <td style="vertical-align: top;">25</td> <td style="vertical-align: top;">Abnormal in CAN-bus communication</td> </tr> <tr> <td style="vertical-align: top;">26</td> <td style="vertical-align: top;">Abnormal in synchronous signal circuit</td> </tr> <tr> <td style="vertical-align: top;">27</td> <td style="vertical-align: top;">Abnormal in synchronous pulse signal circuit</td> </tr> <tr> <td style="vertical-align: top;">28</td> <td style="vertical-align: top;">Abnormal in host signal circuit</td> </tr> <tr> <td style="vertical-align: top;">29</td> <td style="vertical-align: top;">Male connector of parallel cable not connected well</td> </tr> <tr> <td style="vertical-align: top;">30</td> <td style="vertical-align: top;">Female connector of parallel cable not connected well</td> </tr> <tr> <td style="vertical-align: top;">31</td> <td style="vertical-align: top;">Parallel cable not connected well</td> </tr> <tr> <td style="vertical-align: top;">32</td> <td style="vertical-align: top;">Battery connection not consistent in parallel systems</td> </tr> <tr> <td style="vertical-align: top;">33</td> <td style="vertical-align: top;">AC connection not consistent in parallel systems</td> </tr> <tr> <td style="vertical-align: top;">34</td> <td style="vertical-align: top;">Bypass connection not consistent in parallel systems</td> </tr> <tr> <td style="vertical-align: top;">35</td> <td style="vertical-align: top;">UPS model types not consistent in parallel systems</td> </tr> <tr> <td style="vertical-align: top;">36</td> <td style="vertical-align: top;">Capacity of UPSs not consistent in parallel systems</td> </tr> <tr> <td style="vertical-align: top;">37</td> <td style="vertical-align: top;">Auto restart setting not consistent in parallel systems</td> </tr> <tr> <td style="vertical-align: top;">38</td> <td style="vertical-align: top;">Battery cell over charge</td> </tr> <tr> <td style="vertical-align: top;">39</td> <td style="vertical-align: top;">Battery protection setting not consistent in parallel systems</td> </tr> <tr> <td style="vertical-align: top;">40</td> <td style="vertical-align: top;">Battery detection setting not consistent in parallel systems</td> </tr> <tr> <td style="vertical-align: top;">41</td> <td style="vertical-align: top;">Bypass not allowed setting not consistent in parallel systems</td> </tr> <tr> <td style="vertical-align: top;">42</td> <td style="vertical-align: top;">Converter setting not consistent in parallel systems</td> </tr> <tr> <td style="vertical-align: top;">43</td> <td style="vertical-align: top;">High loss point for frequency in bypass mode not consistent in parallel systems</td> </tr> <tr> <td style="vertical-align: top;">44</td> <td style="vertical-align: top;">Low loss point for frequency in bypass mode not consistent in parallel systems</td> </tr> <tr> <td style="vertical-align: top;">45</td> <td style="vertical-align: top;">High loss point for voltage in bypass mode not consistent in parallel systems</td> </tr> <tr> <td style="vertical-align: top;">46</td> <td style="vertical-align: top;">Low loss point for voltage in bypass mode not consistent in parallel systems</td> </tr> <tr> <td style="vertical-align: top;">47</td> <td style="vertical-align: top;">High loss point for frequency in AC mode not consistent in parallel systems</td> </tr> <tr> <td style="vertical-align: top;">48</td> <td style="vertical-align: top;">Low loss point for frequency in AC mode not consistent in parallel systems</td> </tr> <tr> <td style="vertical-align: top;">49</td> <td style="vertical-align: top;">High loss point for voltage in AC mode not consistent in parallel systems</td> </tr> <tr> <td style="vertical-align: top;">50</td> <td style="vertical-align: top;">Low loss point for voltage in AC mode not consistent in parallel systems</td> </tr> <tr> <td style="vertical-align: top;">51</td> <td style="vertical-align: top;">Warning for locking in bypass mode after 3 consecutive overloads within 30 min</td> </tr> <tr> <td style="vertical-align: top;">52</td> <td style="vertical-align: top;">Warning for three-phase AC input current unbalance</td> </tr> <tr> <td style="vertical-align: top;">53</td> <td style="vertical-align: top;">Warning for a three-phase input current unbalance detected in battery mode</td> </tr> <tr> <td style="vertical-align: top;">54</td> <td style="vertical-align: top;">Warning for Inverter inter-current unbalance</td> </tr> <tr> <td style="vertical-align: top;">55</td> <td style="vertical-align: top;">Programmable outlets cut off pre-alarm</td> </tr> <tr> <td style="vertical-align: top;">56</td> <td style="vertical-align: top;">Warning for Battery replace</td> </tr> <tr> <td style="vertical-align: top;">57</td> <td style="vertical-align: top;">Abnormal warning on input phase angle</td> </tr> <tr> <td style="vertical-align: top;">58</td> <td style="vertical-align: top;">Warning!! Cover of maintain switch is open</td> </tr> <tr> <td style="vertical-align: top;">62</td> <td style="vertical-align: top;">EEPROM operation error</td> </tr>
</table>
 <h2>AUTHORS</h2>
<p>•
<br/>
Daniele Pezzini &lt;hyouko@gmail.com&gt;</p>

<p>•Arnaud Quette &lt;arnaud.quette@gmail.com&gt;</p>

<p>•John Stamp &lt;kinsayder@hotmail.com&gt;</p>

<p>•Peter Selinger &lt;selinger@users.sourceforge.net&gt;</p>

<p>•Arjen de Korte &lt;adkorte-guest@alioth.debian.org&gt;</p>

<p>•Alexander Gordeev &lt;lasaine@lvk.cs.msu.su&gt;</p>

<p>•Edgar Fuß &lt;ef@math.uni-bonn.de&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-blazer_ser/">blazer_ser</a></b>(8), <b><a href="/docs/linux/man/8-blazer_usb/">blazer_usb</a></b>(8), <b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8), <b>ups.conf</b>(5), <b><a href="/docs/linux/man/8-upsc/">upsc</a></b>(8), <b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8), <b><a href="/docs/linux/man/8-upsdrvctl/">upsdrvctl</a></b>(8), <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8), <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8)</p> <h3>Internet Resources:</h3>
<p>•The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>

<p>•The NUT HCL: https://www.networkupstools.org/stable-hcl.html</p>
