---
title: "belkinunv(8)"
name: "belkinunv"
section: "8"
letter: "b"
url: "/docs/linux/man/8-belkinunv/"
description: "belkinunv – Driver for Belkin \"Universal UPS\" and compatible"
---

<p>belkinunv – Driver for Belkin &quot;Universal UPS&quot; and compatible</p> <h2>SYNOPSIS</h2>
<p>belkinunv -h</p><p>belkinunv -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the belkin driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><p>Note</p><p>This driver only supports serial connections. If your UPS has a USB port, please consult the Hardware Compatibility List (HCL) to see which of the USB drivers you should use.</p><h2>SUPPORTED HARDWARE</h2>
<p>The belkinunv driver is known to work with the Belkin Universal UPS models F6C800-UNV and F6C120-UNV, and is expected to work with other Belkin Universal UPS models. The driver only supports serial communication, not USB.</p>
<p>The Trust UPS and older Belkin units are not supported by this driver, and neither are the Belkin Home Office models (F6H500-SER and so forth). However, some Belkin models, such as the Regulator Pro, are supported by the <b><a href="/docs/linux/man/8-belkin/">belkin</a></b>(8) driver, and the Home Office models are supported using the <b><a href="/docs/linux/man/8-genericups/">genericups</a></b>(8) driver with upstype=7.</p> <h2>SOFT SHUTDOWN WORKAROUND</h2>
<p>One problem with the Belkin Universal UPS is that it cannot enter a soft shutdown (shut down the load until AC power returns) unless the batteries are completely depleted. Thus, one cannot just shut off the UPS after operating system shutdown; it will not come back on when the power comes back on. Therefore, the <b>belkinunv</b> driver should never be used with the <b>-k</b> option. Instead, the <b>-x wait</b> option is provided as a workaround.</p>
<p>When called with the <b>-x wait</b> option, <b>belkinunv</b> behaves as a standalone program (i.e., it does not fork into the background). It performs one simple task: it connects to the UPS, waits for AC power to return, and then exits with status 0.</p>
<p>This is meant to be used in a shutdown script as follows: during a shutdown, after all filesystems have been remounted read-only, and just before the system would normally be halted: check /etc/killpower (or similar) to see if this shutdown was caused by <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8), and if yes, call <b>belkinunv -x wait</b>. If AC power comes back on, <b>belkinunv</b> exits, and things should be arranged so that the system reboots in this case. If AC power does not come back on, the UPS will eventually run out of batteries, kill the computer’s power supply, and go into soft shutdown mode, which means everything will reboot properly when the power returns. In either case, a deadlock is avoided.</p>
<p>In addition, if an optional integer argument is given to the <b>-x wait</b> option, this causes <b>belkinunv</b> to wait not only for AC power to be present, but also for the battery charge to reach the given level. I use this as part of my startup scripts, to ensure that the batteries are sufficiently charged before the computer continues booting. This should be put very early in the startup script, before any filesystems are mounted read/write, and before any filesystem checks are performed.</p>
<p>Several other <b>-x</b> options are provided to fine-tune this behavior. See the options below for detailed descriptions. See the examples below for examples of how to use <b>belkinunv</b> in shutdown and startup scripts.</p> <h2>OPTIONS</h2>
<p>See also <b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8) for generic options. Never use the <b>-k</b> option with this driver; it does not work properly.</p>
<p><b>-x wait</b>[=<i>level</i>]</p>
<p>When this option is used, <b>belkinunv</b> does not fork into the background, but behaves as a standalone program. It connects to the UPS and waits until AC power is present. If <i>level</i> is specified, it also waits until the battery charge reaches at least the given level in percent. Then, and only then, <b>belkinunv</b> exits. In addition, while <b>belkinunv</b> runs in this mode, it displays a status line with information on the UPS status and battery level. This is intended for use in the computer’s shutdown and startup scripts, as described under Soft Shutdown Workaround above.</p>
<p><b>-x nohang</b></p>
<p>This option only has an effect when used in conjunction with the <b>-x wait</b> option. It causes <b>belkinunv</b> to exit if a connection with the UPS cannot be established or is lost, instead of retrying forever, which is the default behavior. The <b>-x nohang</b> option should be used in a startup script, to ensure the computer remains bootable even if the UPS has been disconnected during the power failure (for instance, you attached your computer to a generator, carried it to a neighbor’s house, or whatever).</p>
<p><b>-x flash</b></p>
<p>This option only has an effect when used in conjunction with the <b>-x wait</b> option. It causes the UPS load to be shut off for a short time (&quot;flashed&quot;) just after the AC power has returned and the requested battery level (if any) has been attained. This is useful if slaves are attached to this UPS; the flash will cause all of them to reboot. Note that, due to the design of the Belkin UPS hardware, the load shutdown lasts ca. 1—2 minutes; a shorter flash cannot be performed reliably. Also, the computers will reboot at the scheduled time, on battery power if necessary, even if AC power fails again in the meantime. This should not be a problem, as your startup scripts can catch this situation.</p>
<p><b>-x silent</b></p>
<p>This option only has an effect when used in conjunction with the <b>-x wait</b> option. It suppresses the status line which <b>belkinunv</b> would normally print.</p>
<p><b>-x dumbterm</b></p>
<p>This option only has an effect when used in conjunction with the <b>-x wait</b> option. It changes the way in which <b>belkinunv</b> prints its status line. Normally, terminal control sequences are used to overwrite the same line with new status information, each time the status is updated. This may not work on all terminals. If the <b>-x dumbterm</b> option is given, each status update is written on a new line.</p> <h2>VARIABLES</h2>
<p><b>battery.charge</b>, <b>battery.runtime</b></p>
<p>not supported by all hardware.</p>
<p><b>battery.voltage</b>, <b>battery.voltage.nominal</b>, <b>input.frequency</b>, <b>input.frequency.nominal</b></p>
<p>e.g. 60 for 60Hz</p>
<p><b>input.sensitivity</b></p>
<p>writable: normal/medium/low</p>
<p><b>input.transfer.high</b></p>
<p>writable: high transfer voltage point in V</p>
<p><b>input.transfer.low</b></p>
<p>writable: low transfer voltage point in V</p>
<p><b>input.voltage</b>, <b>input.voltage.maximum</b>, <b>input.voltage.minimum</b>, <b>input.voltage.nominal</b>, <b>output.frequency</b>, <b>output.voltage</b>, <b>ups.beeper.status</b></p>
<p>writable. Values: enabled/disabled/muted. This variable controls the state of the panel beeper. Enabled means sound when the alarm is present, disabled means never sound, and muted means the sound is temporarily disabled until the alarm would normally stop sounding. In the muted state, the beeper is automatically turned back on at the next event (AC failure, battery test, etc). Also, the beeper can’t be turned off during a critical event (low battery). Note that not all UPS models support the &quot;disabled&quot; state.</p>
<p><b>ups.firmware</b>, <b>ups.load</b>, <b>ups.model</b>, <b>ups.power.nominal</b></p>
<p>e.g. 800 for an 800VA system</p>
<p><b>ups.status</b></p>
<p>a list of flags; see the status flags below.</p>
<p><b>ups.temperature</b></p>
<p>not supported by all hardware.</p>
<p><b>ups.test.result</b>, <b>ups.delay.restart</b></p>
<p>time to restart (read only)</p>
<p><b>ups.delay.shutdown</b></p>
<p>time to shutdown (read only). This is always a multiple of 60 seconds.</p>
<p><b>ups.type</b></p>
<p>ONLINE/OFFLINE/LINEINT. This describes the basic layout of this UPS (for GUI clients which want to draw an animated picture of power flow). An offline UPS has a direct connection from AC input to AC output, and also a connection from AC input to the battery, and from the battery to AC output. An online UPS lacks the direct connection from AC input to AC output, whereas a line interactive UPS lacks the connection from AC input to the battery.</p> <h2>COMMANDS</h2>
<p><b>beeper.enable, beeper.disable, beeper.mute</b></p>
<p>Enable, disable or mute the panel beeper. Note that if the beeper is muted, it is automatically turned back on at the next event (AC failure, battery test, etc). Also, the beeper can’t be turned muted during a critical event (low battery).</p>
<p><b>reset.input.minmax</b></p>
<p>Reset the variables <b>input.voltage.minimum</b> and <b>input.voltage.maximum</b>.</p>
<p><b>shutdown.reboot</b></p>
<p>Shut down load immediately for about 1—2 minutes.</p>
<p><b>shutdown.reboot.graceful</b></p>
<p>After 40 second delay, shut down load for about 1—2 minutes.</p>
<p><b>shutdown.stayoff</b></p>
<p>Shut down load immediately and stay off. The only way it can be turned back on is by manually pressing the front panel button.</p>
<p><b>test.battery.start, test.battery.stop</b></p>
<p>Start/stop 10 second battery test.</p>
<p><b>test.failure.start, test.failure.stop</b></p>
<p>Start/stop &quot;deep&quot; battery test.</p> <h2>STATUS FLAGS</h2>
<p><b>OB</b></p>
<p>load is on battery, including during tests</p>
<p><b>OFF</b></p>
<p>load is off</p>
<p><b>OL</b></p>
<p>load is online</p>
<p><b>ACFAIL</b></p>
<p>AC failure. Note that this refers to the AC input, and thus it is not the same as &quot;OB&quot;. An AC failure can occur at any time, for instance, during a battery test, or when the UPS load is off.</p>
<p><b>OVER</b></p>
<p>overload</p>
<p><b>OVERHEAT</b></p>
<p>overheat</p>
<p><b>COMMFAULT</b></p>
<p>UPS fault</p>
<p><b>LB</b></p>
<p>low battery</p>
<p><b>CHRG</b></p>
<p>charging</p>
<p><b>DEPLETED</b></p>
<p>the battery is depleted. When the UPS raises this flag, it simultaneously switches off the load.</p>
<p><b>RB</b></p>
<p>replace battery</p> <h2>EXAMPLES</h2>
<p>Here is an example for how <b>belkinunv</b> should be used in a computer’s shutdown script. These commands should go in the very last part of the shutdown script, after all file systems have been mounted read-only, and just before the computer halts. Note that <b>belkinunv</b> must be installed in a directory which is still readable at that point.</p>
 <pre> # NEAR END OF SHUTDOWN SCRIPT:
 # if shutdown was caused by UPS, perform Belkin UPS workaround.
 if [ -f /etc/killpower ] || /usr/sbin/upsmon -K ; then
    echo &quot;Waiting for AC power, or for UPS batteries to run out...&quot;
    /usr/bin/belkinunv -x wait /dev/ttyS1
    # we get here if the power came back on. Reboot.
    echo &quot;Power is back. Rebooting...&quot;
    reboot
 fi</pre> <p>And here is an example of how to use <b>belkinunv</b> in the startup script. These commands should go near the beginning of the startup script, before any file systems are mounted read/write, and before any file system integrity checks are done.</p>
 <pre> # NEAR BEGINNING OF STARTUP SCRIPT:
 # if we are recovering from a power failure, wait for the UPS to
 # charge to a comfortable level before writing anything to disk
 if [ -f /etc/killpower ] || /usr/sbin/upsmon -K ; then
    echo &quot;Waiting for UPS battery charge to reach 60%...&quot;
    /usr/bin/belkinunv -x wait=60 -x nohang /dev/ttyS1
 fi</pre> <h2>EXIT STATUS</h2>
<p>When used normally, <b>belkinunv</b> forks into the background and its diagnostics are the same as for all NUT drivers, see <b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8).</p>
<p>When used with the <b>-x wait</b> option, the exit status is normally <b>0</b>. If the <b>-x nohang</b> option has also been specified, an exit status of <b>1</b> indicates that communication with the UPS was lost. If the <b>-x flash</b> option has been specified, an exit status of <b>2</b> indicates that the timed shutdown has failed.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver does not support any extra settings in <b>ups.conf</b>(5).</p> <h2>AUTHOR</h2>
<p>Peter Selinger &lt;selinger@users.sourceforge.net&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Other Belkin drivers:</h3>
<p><b><a href="/docs/linux/man/8-belkinunv/">belkinunv</a></b>(8), <b><a href="/docs/linux/man/8-blazer_ser/">blazer_ser</a></b>(8), <b><a href="/docs/linux/man/8-blazer_usb/">blazer_usb</a></b>(8), <b><a href="/docs/linux/man/8-usbhid-ups/">usbhid-ups</a></b>(8)</p> <h3>Internet resources:</h3>
<p>•The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>

<p>•The documentation for the protocol used by this UPS: belkin-universal-ups.html (replica on NUT site)</p>
