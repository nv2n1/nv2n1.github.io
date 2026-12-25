---
title: "dummy-ups(8)"
name: "dummy-ups"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dummy-ups/"
description: "dummy-ups – Driver for multi-purpose UPS emulation or relay"
---

<p>dummy-ups – Driver for multi-purpose UPS emulation or relay</p> <h2>SYNOPSIS</h2>
<p>dummy-ups -h</p><p>dummy-ups -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the specific features of the dummy-ups driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>DESCRIPTION</h2>
<p>This program is a multi-purpose UPS emulation tool. Its general behavior depends on the running mode: &quot;dummy&quot; (&quot;dummy-once&quot; or &quot;dummy-loop&quot;), or &quot;repeater&quot;.</p> <h3>Dummy Mode</h3>
<p>In this mode, <b>dummy-ups</b> looks like a standard NUT device driver to <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) and allows one to change any value for testing purposes.</p>
<p>It is both interactive, controllable through the <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8) and <b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8) commands (or equivalent graphical tool), and batchable through script files.</p>
<p>It can be configured, launched and used as any other &quot;real&quot; NUT driver. This mode is mostly useful for development and testing purposes.</p>

<p><br/>
<b>Note</b></p><p>See below about the differences of dummy-once vs. dummy-loop modes — the former may be more suitable for &quot;interactive&quot; uses and tests.</p>
 <h3>Repeater Mode</h3>
<p>In this mode, <b>dummy-ups</b> acts as a NUT client, simply forwarding data.</p>
<p>This can be useful for supervision purposes. This mode can also allow some load sharing between several upsd instances communicating with ultimate NUT clients, with a &quot;central&quot; one using a point-to-point communication with the actual UPS or ePDU device.</p>
<p>This arrangement can also help with networked UPSes, whose network management cards can be overwhelmed with a whole farm of servers directly polling SNMP or other networked protocols every few seconds.</p> <h2>IMPLEMENTATION</h2>
<p>The port specification in ups.conf depends on the running mode, and allows the driver to select the right mode of operation.</p>
<p>Since NUT v2.8.0, the mode specification in ups.conf allows users to override the mode of operation which would be otherwise guessed by the driver.</p> <h3>Dummy Mode</h3>
<p>In this context, port in the ups.conf block specifies a &quot;definition file&quot; name for the <b>dummy-ups</b> to read data from. This can either be an absolute or a relative path name. In the latter case the NUT sysconfig directory (i.e. /etc/nut, /usr/local/ups/etc, ...) is prepended.</p>

<p><br/>
<b>Note</b></p><p>The &quot;sysconfig&quot; location is built-in according to configure script arguments, but can be tuned at run time by NUT_CONFPATH environment variable. See the tests/NIT/nit.sh script in NUT sources, which heavily relies on this driver, for more examples.</p>
 <p>Since NUT v2.8.0 two aspects of this mode are differentiated:</p>

<p>•dummy-once reads the specified file once to the end (interrupting for TIMER lines, etc.) and does not re-process it until the filesystem timestamp of the data file is changed; this reduces run-time stress if you test with a lot of dummy devices, and allows use/test cases to upsrw variables into the driver instance — and they remain in memory until the driver is restarted (or the file is touched or modified);</p><p>Since NUT v2.8.0 dummy-once is assigned by default to files with a *.dev naming pattern.</p> 
<p>•dummy-loop reads the specified file again and again, with a short sleep between the processing cycles; for sequence files using a TIMER keyword (see below), or for use/test cases which modify file contents with external means, this allows an impression of a device whose state changes over time.</p><p>Before NUT v2.8.0 this was the only aspect, so a simple dummy mode value maps to this behavior for backwards compatibility.</p>
<p>Since NUT v2.8.0 dummy-loop is assigned by default to files with a *.seq naming pattern, and dummy is assigned by default to files with other naming patterns that the driver could not classify.</p> 
<p><br/>
<b>Note</b></p><p>Said defaulting based on filename pattern can break third-party test scripts which earlier expected *.dev files to work as a looping sequence with a TIMER keywords to change values slowly. Now such files should get processed to the end once.</p>
<p>Specify mode=dummy-loop driver option or rename the data file used in the port option for legacy behavior.</p>
<p>Use/Test-cases which modified such files content externally should not be impacted.</p>
 <p>For instance:</p>
 <pre>        [dummy1]
                driver = dummy-ups
                port = evolution500.seq
                desc = &quot;dummy-ups in dummy-loop mode&quot;
        [dummy2]
                driver = dummy-ups
                port = epdu-managed.dev
                desc = &quot;dummy-ups in dummy-once mode&quot;</pre> <p>This definition file, specified by the port argument in the example above, is generally named something.dev or something.seq. It contains a list of all valid variables and associated values (you can later use upsrw only to modify values of these variables), and has the same format as an <b><a href="/docs/linux/man/8-upsc/">upsc</a></b>(8) data dump (&lt;varname&gt;: &lt;value&gt;). This means you can easily create definition files from an existing UPS using upsc &gt; file.dev.</p>
<p>Note that the Network UPS project provides an extensive DDL (Devices Dumps Library) with files which can be used for modelling real devices. Entries for the DDL library are best prepared with the tools/nut-ddl-dump.sh script from NUT sources instead of plain upsc, to provide some additional data points from other NUT clients as well.</p>
<p>The file can also be empty, in which case only a basic set of data is available: device.*, driver.*, ups.mfr, ups.model, ups.status as filled by the driver itself.</p>
<p>Some sample definition files are available in the data directory of the NUT source tree, and generally in the &quot;sysconfig&quot; or &quot;share&quot; directory of your system distribution.</p>
<p>Since <b>dummy-ups</b> will usually loop on reading this file, you can dynamically modify it with some external process to &quot;interact&quot; with the driver. This will avoid message spam into your system log files, if you are using NUT default configuration.</p>

<p><br/>
<b>Note</b></p><p>By default since NUT v2.8.0, it will not loop on files in dummy-once mode, e.g. those with a .dev extension, unless their timestamp changes.</p>
 <p>You can also use the TIMER &lt;seconds&gt; instruction to create scheduled event sequences (such files are traditionally named with the .seq extension). For example, the following sequence will loop on switching ups.status between &quot;OL&quot;, &quot;OB&quot; and &quot;OB LB&quot; every minute:</p>
 <pre>ups.status: OL
TIMER 60
ups.status: OB
TIMER 60
ups.status: OB LB
TIMER 60</pre> <p>It is wise to end the script for dummy-loop mode with a TIMER keyword. Otherwise dummy-ups will directly go back to the beginning of the file and, in particular, forget any values you could have just set with upsrw.</p>
<p>Note that to avoid CPU overload with an infinite loop, the driver &quot;sleeps&quot; a bit between file-reading cycles (currently this delay is hardcoded to one second), independently of (and/or in addition to) any TIMER keywords and possibly the common pollinterval setting.</p>
<p>Another, more recently introduced instruction is ALARM, which allows the simulation of UPS alarms in much the same way they would be raised by real driver implementations. Modern drivers decouple alarm states from the ups.status variable, and raising ALARM by setting it as a status token is discouraged in favor of using modern, common functions for raising alarms within the driver code.</p>
<p>The ALARM instruction is intended to simulate this behavior as closely as possible. The value following an ALARM instruction is treated as the alarm message and is eventually published as the ups.alarm variable, with the ALARM token also set in ups.status by internal driver mechanisms, rather than by directly manipulating the variable. Multiple ALARM instructions will have their messages combined into the ups.alarm variable, just as would happen with real driver logic.</p>
<p>Conversely, any ALARM instruction on its own will clear active alarm states. See below for an example of setting and resetting alarms:</p>
 <pre>ALARM [UPS too warm to charge]
ALARM [UPS circuit is overheating]
TIMER 5
ALARM
TIMER 5
ALARM [UPS too cold to charge]</pre> <h3>Repeater Mode</h3>
<p>In this context, port in the ups.conf block is the name of the target UPS, using the NUT format, i.e.:</p>
 <pre>&lt;upsname&gt;@&lt;hostname&gt;[:&lt;port&gt;]</pre> <p>For instance:</p>
 <pre>[repeater]
        driver = dummy-ups
        port = ups1@remotehost
        desc = &quot;dummy-ups in repeater mode&quot;</pre> <p>Unlike UPS specifications in the rest of NUT, the @hostname portion is not optional — it is the @ character which enables Repeater Mode. To refer to an UPS on the same host as <b>dummy-ups</b>, use port = upsname@localhost.</p>
<p>Note that to avoid CPU overload with an infinite loop, the driver &quot;sleeps&quot; a bit between data-requesting cycles (currently this delay is hardcoded to one second), so propagation of data updates available to a remote upsd may lag by this much.</p>
<p>Beware that any error encountered at repeater mode startup (e.g. when not all target UPS to be repeated or their upsd instances are connectable yet) will by default cause the <b>dummy-ups</b> driver to terminate prematurely. This behaviour can be changed by setting the repeater_disable_strict_start flag, making such errors non-fatal.</p> <h2>INTERACTION</h2>
<p>Once the driver is loaded in dummy mode, you can change any variables, except those of the driver.* and server.* collections. You can do this by either editing the definition file, or use the <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8) and <b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8) commands.</p>
<p>Note that in simulation mode, new variables can be added on the fly, but only by adding these to the definition file (and waiting for it to be re-read). That is, the driver should not allow to define a new variable via upsrw.</p>
<p>Conversely, if you need to remove a variable (such as transient ones, like ups.alarm), simply update these by setting an empty value. As a result, they will get removed from the data.</p>
<p>In repeater mode, the driver acts according to the capabilities of the UPS, and so supports the same instant commands and settable values.</p> <h2>BACKGROUND</h2>
<p>Dummy Mode was originally written in one evening to replace the previous <i>dummycons</i> testing driver, which was too limited, and required a terminal for interaction.</p>
<p><b>dummy-ups</b> is useful for NUT client development, and other testing purposes.</p>
<p>It also helps the NUT Quality Assurance effort, by automating some tests on the NUT framework and the NIT (NUT Integration Test suite). See the tests/NIT/nit.sh script in NUT sources, which heavily relies on this driver, for more examples.</p>
<p>It now offers a repeater mode. This will help in building the Meta UPS approach, which allows one to build a virtual device, composed of several other devices (either UPS, PDUs), or perhaps represent the same device which supports several communication protocols and different media (Serial, USB, SNMP...)</p> <h2>BUGS</h2>
<p>Instant commands are not yet supported in Dummy Mode, and data need name/value checking enforcement, as well as boundaries or enumeration definition.</p> <h2>CAVEATS</h2>
<p>If you use service management frameworks like systemd or SMF to manage the dependencies between driver instances and the data server, and some of these drivers are dummy-ups in repeater mode representing data from another driver running on the same system, then you may have to set up special dependencies (e.g. with systemd &quot;drop-in&quot; snippet files) to allow your nut-server to start after the &quot;real&quot; device drivers and before such repeater drivers (without a responding server, they would fail to start anyway). This may also need special care in upsd.conf and/or ups.conf files to not block the system start-up for too long while the repeater driver has not started.</p> <h2>AUTHOR</h2>
<p>Arnaud Quette</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8), <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8), <b>ups.conf</b>(5), <b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Clone drivers:</h3>
<p>The &quot;repeater&quot; mode of <i>dummy-ups</i> driver is in some ways similar to the <i>clone</i> and <i>clone-outlet</i> drivers, which sit on top of another driver socket (or named Windows pipe) locally, and allow users to group clients to a particular outlet of a device and deal with this output as if it were a normal UPS. Notably, in this mode the <i>dummy-ups</i> driver is a client to the networked NUT protocol and can relay information of local or remotely served devices, and requires a running NUT data server <i>upsd</i> to represent the &quot;real&quot; device for this to work.</p>
<p><b><a href="/docs/linux/man/8-clone/">clone</a></b>(8), <b>clone-outlet</b>(8)</p> <h3>Internet Resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
