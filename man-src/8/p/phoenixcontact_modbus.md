---
title: "phoenixcontact_modbus(8)"
name: "phoenixcontact_modbus"
section: "8"
letter: "p"
url: "/docs/linux/man/8-phoenixcontact_modbus/"
description: "phoenixcontact_modbus – Driver for Phoenix Contact"
---

<p>phoenixcontact_modbus – Driver for Phoenix Contact</p> <h2>SYNOPSIS</h2>
<p>phoenixcontact_modbus -h</p><p>phoenixcontact_modbus -a DEVICE_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the phoenixcontact_modbus driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver should support the PhoenixContact QUINT-UPS industrial DC UPS, model 2320461 and all compatible models. More information about this UPS can be found among Internet resources below.</p>
<p>phoenixcontact_modbus uses the libmodbus project, for Modbus implementation.</p> <h2>HOW TO CONFIGURE THE UPS</h2>
<p>Note: this UPS and its manual refers to Low-Batt as &quot;Shutdown Event&quot;.</p>
<p>You need the &quot;IFS-RS232-DATACABLE&quot; to communicate with the UPS in Linux as the IFS-USB cable doesn’t seem to be supported. FYI communication parameters are: 115200,E,8,1.</p>
<p>You also need the UPS-CONF Windows software (free; download from their site), to configure the UPS signals and timers.</p>

<p>1.Run the UPS-CONF</p>

<p>2.Go to Settings→Time Setting</p>

<p>3.Choose &quot;state of charge shutdown delay&quot;</p>

<p>4.Choose Remote starts PC-Shutdown in Mains and Battery mode</p>

<p>5.On the PC-Shutdown enter the maximum value (5 minutes)</p>

<p>6.On the PC-Restart delay enter the time you want the UPS to leave the output power off before restarting (e.g. 60 seconds), after mains power is restored.</p>

<p>7.On the UPS, turn the screw to the &quot;PC-MODE&quot; position</p>
<p>Configuring the above way ensures that:</p>

<p>•When power is lost, UPS constantly calculates remaining battery time</p>

<p>•When remaining battery time is less than 5 minutes (PC-Shutdown setting), it will raise the &quot;Shutdown&quot; event (seen as LOW-BATT in NUT)</p>

<p>•From that moment even if input power is restored, the UPS will cut the output power to its load after 5 minutes</p>

<p>•When the input power is restored, the UPS will restore output power after 60 seconds (PC-RESTART delay setting).</p>
<p>Meaning of settings:</p>

<p>•PC-Shutdown: How long before output cutoff the UPS will raise the &quot;shutdown event&quot; signal. Max value for this is 5 minutes. So PC should be able to shutdown within 5 minutes.</p>

<p>•PC-Restart: How long to delay output power after power is restored. Max is 60 seconds.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver doesn’t support any optional settings.</p> <h2>INSTALLATION</h2>
<p>This driver may be not built by default. You can build it by installing libmodbus and running configure --with-modbus=yes.</p>
<p>You also need to give proper permissions on the local serial device file (/dev/ttyS0 for example) to allow the NUT user to access it.</p> <h2>INSTANT COMMANDS</h2>
<p>This driver doesn’t support any instant commands.</p> <h2>CONFIGURABLE VARIABLES</h2>
<p>The following variables can be set in the NUT configuration as default.* values to override or monitor UPS behavior using the phoenixcontact_modbus driver.</p>

<p><br/>
<b>Note</b></p><p>As of NUT v2.8.4, there is currently no support for run-time setting of these values (e.g. with <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8)). Currently they are only considered once, during driver initialization.</p>
 <p><b>battery.energysave.delay</b>=<i>num</i></p>
<p>Time after entering battery mode before PC shutdown signal is triggered by the UPS (in seconds).</p>
<p><b>ups.timer.shutdown</b>=<i>num</i></p>
<p>Time allowed for PC to shutdown (in seconds). Maximum is 300 seconds.</p>
<p><b>ups.timer.start</b>=<i>num</i></p>
<p>Duration for which output power remains turned off before rebooting the PC system back on (in seconds).</p>
<p><b>ups.delay.start</b>=<i>num</i></p>
<p>Delay before switching back to mains after power is restored (in seconds). The mains voltage must be within the threshold for this time, to initiate automatic PC restart.</p>
<p><b>experimental.ups.mode.selector</b>=<i>num</i></p>
<p>UPS operating mode. For example, 9 corresponds to PC-Mode (vendor-defined).</p>
<p><b>experimental.battery.warning_soh</b>=<i>num</i></p>
<p>Battery warning threshold for State of Health, in percent.</p>
<p><b>input.voltage.low.critical</b>=<i>num</i></p>
<p>Threshold voltage (in V) below which the UPS will switch to battery mode.</p>
<p><b>input.voltage.high.critical</b>=<i>num</i></p>
<p>Voltage threshold (in V) above which the UPS will consider mains power restored (see also below).</p> <h2>AUTHORS</h2>
<p>•Spiros Ioannou &lt;sivann@gmail.com&gt;</p>

<p>•Ricardo Rodriguez &lt;rikyrod2001@gmail.com&gt;</p>

<p>•Ulfat Hasangarayev &lt;ulfathasangarayev@gmail.com&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>•The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>

<p>•libmodbus home page: http://libmodbus.org</p>

<p>•More information about PhoenixContact QUINT-UPS industrial DC UPS, model 2320461 UPS series can be found here: https://www.phoenixcontact.com/online/portal/us?uri=pxc-oc-itemdetail:pid=2320461</p>
