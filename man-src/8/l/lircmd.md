---
title: "lircmd(8)"
name: "lircmd"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lircmd/"
description: "lircmd – Translate infrared signals into mouse events."
---

<p><b>lircmd</b> - Translate infrared signals into mouse events.</p> <h2>SYNOPSIS</h2>
<pre><code>lircmd [options] [config-file]</code></pre><h2>DESCRIPTION</h2>
<p><b>lircmd</b> reads decoded buttonpress events from a <b><a href="/docs/linux/man/8-lircd/">lircd</a>(8)</b> output socket and converts them to mouse events. These events are made available either on the lircmd output socket (by default <i>/var/run/lirc/lircmd</i> ) or, using the <i>--uinput</i> option, on a /dev/input device like <i>/dev/input/event12</i> .</p>
<p>This daemon can simulate a MouseSystems, IntelliMouse or IMPS/2 type mouse. The function depends on a configuration file, by default <i>/etc/lirc/lircmd.conf</i> . This file determines which button from which remote causes a mouse move or a mouse button click. Special button which activates or deactivates the mouse mode can also be defined.</p>
<p>The normal usage is to configure X11 to use the events produced by lircmd as an input source. See SEE ALSO.</p>
<p>Using the <i>--uinput</i> option the user device created by the kernel has a dynamic name which typically changes after a reboot. The lirc distribution contains a udev rule which, if installed, creates a fixed link named <i>/dev/lircmd</i> which always can be used.</p>
<p>By default, using the <i>--uinput</i> option requires <b>lircmd</b> to run as root since the <i>/dev/uinput</i> device can be accessed only by root. The lirc distribution contains example udev rules and <b>lircd-setup(8)</b> configurations which can be used to make the device accessible by other users. In this way, <b>lircmd</b> can be run as a regular user.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display help message.</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>Display version.</dd> 
<dt><b>-n</b> <b>--nodaemon</b></dt> 
<dd>Don't fork to background.</dd> 
<dt><b>-s</b> <b>--socket</b> &lt;<i>socket path</i>&gt;</dt> 
<dd>Use alternate lircd socket path (the lircmd input source). Defaults to the <i>output</i> key in the <i>[lircd]</i> section of the <i>lirc_options.conf</i> config file, falling back to /var/run/lirc/lircd.</dd> 
<dt><b>-O</b> <b>--options-file</b>=<i>file</i></dt> 
<dd>Alternative default options file, usually defaults to /etc/lirc/lirc_options.conf.</dd> 
<dt><b>-u</b> <b>--uinput</b></dt> 
<dd>On Linux systems the --uinput option will enable automatic generation of Linux input events. lircmd will open /dev/input/uinput and inject the simulated mouse events into the Linux kernel rather than creating the /dev/lircm device. The kernel makes these events available to other applications on a /dev/input device, just like any other kernel input device.</dd> 
<dt><b>-D</b> <b>--loglevel</b>=[<i>level</i>]</dt> 
<dd>Determine the amount of logging information. [level] can be a symbolic syslog level: 'error','warning, 'info', 'notice' or 'debug'. lircd also defines three additional levels 'trace', 'trace1' and 'trace2' which gives even more messages ('trace2' bringing the most). However, in the log these messages are marked as 'debug'.  </dd>
</dl> <h2>SOCKET PROTOCOL</h2>
<p>The socket protocol contains undocumented parts. The data on the output socket is</p>
<dl> 
<dt><b>MouseSystems</b></dt> 
<dd>5 byte packets:</dd>
</dl> <ul> <li>Byte 1: Button information.</li> <li>Byte 2: X-axis change.</li> <li>Byte 3: Y-axis change.</li> <li>Byte 4 and 5: 0.</li>
</ul> <dl> 
<dt><b>IMPS/2</b></dt> 
<dd>4 byte packets. Please refer to the lircmd source code for details.</dd> 
<dt><b>IntelliMouse</b></dt> 
<dd>4 byte packets. Please refer to the lircmd source code for details.  </dd>
</dl> <h2>FILES</h2>
<p><b>lircmd</b> will use syslogd to output error messages. It depends on your system configuration where they will show up.</p>
<p>The options file is by default /etc/lirc/lirc_options.conf; <b>lircmd</b> handles the values under the [lircmd] section in this file. The location can be changed using the -O/--options-file command-line option or using the environment variable LIRC_OPTIONS_PATH. The values here are used as defaults for any option not present on command line.</p> <h2>DAEMONS</h2>
<p><b>lircmd</b> is a daemon. It should be started in some system-dependent init script. Besides the systemd setup which is installed by default there are also example scripts for other distros and init systems in the contrib directory. <b>lircmd</b> has to be started after lircd as it connects to the socket lircd provides.</p>
 <h2>BUGS</h2>
<p>Since the device name used when registrating the <i>--uinput</i> device is fixed, only one instance of <b>lircmd</b> using this option can run on a given system.</p>
<p>The socket protocol is a documentation-wise mess.</p>
 <h2>SEE ALSO</h2>
<p><b>http://lirc.org/html/configure.html#lircmd.conf</b> <br/> <b><a href="/docs/linux/man/8-lircd/">lircd</a>(8)</b> <br/> <b>lircd-setup(8)</b></p>
