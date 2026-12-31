---

title: "gpsmon(1)"
name: "gpsmon"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpsmon/"
description: "gpsmon – real-time GPS packet monitor and control utility"
---

<p>gpsmon – real-time GPS packet monitor and control utility</p> <h2>SYNOPSIS</h2>
<p>gpsmon [OPTIONS} [server[:port[:device]]]</p><p>gpsmon -h</p><p>gpsmon -V</p><h2>DESCRIPTION</h2>
<p><b>gpsmon</b> is a monitor that watches packets coming from a GPS and displays them along with diagnostic information. It supports commands that can be used to tweak GPS settings in various ways; some are device-independent, some vary with the GPS chipset type. It will behave sanely, just dumping packets, when connected to a GPS type it knows nothing about.</p>
<p><b>gpsmon</b> differs from a navigation client in that it mostly dumps raw data from the GPS, with only enough data-massaging to allow checks against expected output. It does not use <b>gpsd</b> to decode packets. There are many raw data types that <b>gpsd</b> knows about that <b>gpsmon</b> does not. In particular, this tool does not do any interpolation or modeling to derive climb/sink or error estimates. Nor does it discard altitude reports when the fix quality is too low.</p>
<p>The casual <b>gpsd</b> user will be better served by the <b>cgps</b> clients which display navigation data the same way for all GNSS receivers that <b>gpsd</b> supports. Such as <b>cgps</b> and <b>xgps</b>.</p>
<p>Unlike <b>gpsd</b>, <b>gpsmon</b> never writes control or probe strings to the device unless you explicitly tell it to. Thus, while it will auto-sync to binary packet types, it won’t automatically recognize a device shipping an extended NMEA protocol as anything other than a plain NMEA device. Use the <b>-t</b> option or the <b>t</b> to work around this.</p>
<p><b>gpsmon</b> is a designed to run in a terminal emulator with a minimum 25x80 size; the non-GUI interface is a design choice made to accommodate users operating in constrained environments and over telnet or ssh connections. If run in a larger window, the size of the packet-log window will be increased to fit.</p>
<p>After startup (without <b>-a</b> or <b>--nocurses</b>), the top part of the screen reports the contents of several especially interesting packet types. The &quot;PPS&quot; field, if nonempty, is the delta between the last 1PPS top of second and the system clock at that time.</p>
<p>The bottom half of the screen is a scrolling hex dump of all packets the GPS is issuing. If the packet type is textual, any trailing CR/LF is omitted. Dump lines beginning &quot;&gt;&gt;&gt;&quot; represent control packets sent to the GPS. Lines consisting of &quot;PPS&quot; surrounded by dashes, if present, indicate 1PPS and the start of the reporting cycle.</p>
<p>Unlike <b>gpsd</b>, <b>gpsmon</b> when run in direct mode does not do its own device probing. Thus, in particular, if you point it at a GPS with a native binary mode that happens to be emitting NMEA, it won’t identify the actual type unless the device emits a recognizable NMEA trigger sentence. The <b>-t</b>, <b>--type</b> option may help you.</p>
<p><b>gpsmon</b> does not require root privileges, except maybe to access the serial port in direct mode. It will run fine as root.</p> <h2>OPTIONS</h2>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>Print a usage message and exit.</p>
<p><b>-a</b>, <b>--nocurses</b></p>
<p>Enables a special debugging mode that does not use screen painting. Packets are dumped normally, any character typed suspends packet dumping and brings up a command prompt. This feature will mainly be of interest to GPSD developers.</p>
<p><b>-d LVL</b>, <b>--debug LVL</b></p>
<p>Enable packet-getter debugging output and is probably only useful to developers of the GPSD code. Consult the packet-getter source code for relevant values.</p>
<p><b>-l FILE</b>, <b>--logfile FILE</b></p>
<p>Set up logging to a specified file (FILE) to start immediately on device open. This may be useful is, for example, you want to capture the startup message from a device that displays firmware version information there.</p>
<p><b>-L</b>, <b>--list</b></p>
<p>Lists a table showing which GPS device types this <b>gpsmon</b> has built-in support for, and which generic commands can be applied to which GPS types, and then exits. Note that this does not list type-specific commands associated with individual GPS types.</p>
<p><b>-n</b>, <b>--nmea</b></p>
<p>Force <b>gpsmon</b> to request NMEA0183 packets instead of the raw data stream from <b>gpsd</b>.</p>
<p><b>-t TYPE</b>, <b>--type TYPE</b></p>
<p>Set a fallback type (TYPE). Give it a string that is a distinguishing prefix of exactly one driver type name; this will be used for mode, speed, and rate switching if the driver selected by the packet type lacks those capabilities. Most useful when the packet type is NMEA but the device is known to have a binary mode, such as SiRF binary.</p> <h2>ARGUMENTS</h2>
<p>This program may be run in either of two modes, as a client for the <b>gpsd</b> daemon (and its associated control socket) or directly connected to a specified serial device.</p>
<p>By default, clients collect data from the local <b>gpsd</b> daemon running on localhost, using the default GPSD port 2947. The optional argument to any client may override this behavior: <b>[server[:port[:device]]]</b></p>
<p>For further explanation, and examples, see the <b>ARGUMENTS</b> section in the <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1) man page</p>
<p>If instead the argument contains slashes but no colons will it be treated as a serial device for direct connection. In direct-connect mode <b>gpsmon</b> will hunt for a correct baud rate and lock on to it automatically.</p> <h2>COMMANDS</h2>
<p>The following device-independent commands are available while <b>gpsmon</b> is running:</p>
<p>i</p>
<p>(Direct mode only.) Enable/disable subtype probing and reinitialize the driver. In normal operation, <b>gpsmon</b> does not send configuration strings to the device (except for wakeup strings needed to get it to send data, if any). The command 'i1' causes it to send the same sequence of subtype probes that <b>gpsd</b> would. The command 'i0' turns off probing; 'i' alone toggles the bit. In either case, the current driver is re-selected; if the probe bit is enabled, probes will begin to be issued immediately.</p>
<p>Note that enabling probing might flip the device into another mode; in particular, it will flip a SiRF chip into binary mode as if you had used the &quot;n&quot; command. This is due to a limitation in the SiRF firmware that we can’t fix.</p>
<p>This command will generally do nothing after the first time you use it, because the device type will already have been discovered.</p>
<p>c</p>
<p>(Direct mode only.) Change cycle time. Follow it with a number interpreted as a cycle time in seconds. Most devices have a fixed cycle time of 1 second, so this command may fail with a message.</p>
<p>l</p>
<p>Toggle packet logging. If packet logging is on, it will be turned off and the log closed. If it is off, logging to the filename following the l will be enabled. Differs from simply capturing the data from the GPS device in that only whole packets are logged. The logfile is opened for append, so you can log more than one portion of the packet stream and they will be stitched together correctly.</p>
<p>n</p>
<p>(Direct mode only.) With an argument of 0, switch device to NMEA mode at current speed; with an argument of 1, change to binary (native) mode. With no argument, toggle the setting. Will show an error if the device doesn’t have such modes.</p>
<p>After you switch a dual-protocol GPS to NMEA mode with this command, it retains the information about the original type and its control capabilities. That is why the device type listed before the prompt doesn’t change.</p>
<p>q</p>
<p>Quit <b>gpsmon</b>. Control-C, or whatever your current interrupt character is, works as well.</p>
<p>s</p>
<p>(Direct mode only.) Change baud rate. Follow it with a number interpreted as bits per second, for example &quot;s9600&quot;. The speed number may optionally be followed by a colon and a wordlength-parity-stopbits specification in the traditional style, e.g 8N1 (the default), 7E1, etc. Some devices don’t support serial modes other than their default, so this command may fail with a message.</p>

<p><br/>
<b>Note</b></p><p>Use this command with caution. On USB and Bluetooth GPSs it is also <br/> possible for serial mode setting to fail either because the serial adaptor chip does not support non-8N1 modes or because the device firmware does not properly synchronize the serial adaptor chip with the UART on the GPS chipset when the speed changes. These failures can hang your device, possibly requiring a GPS power cycle or (in extreme cases) physically disconnecting the NVRAM backup battery.</p>
 <p>t</p>
<p>(Direct mode only.) Force a switch of monitoring type. Follow it with a string that is unique to the name of a <b>gpsd</b> driver with <b>gpsmon</b> support; <b>gpsmon</b> will switch to using that driver and display code. Will show an error message if there is no matching <b>gpsd</b> driver, or multiple matches, or the unique match has no display support in <b>gpsmon</b>.</p>
<p>x</p>
<p>(Direct mode only.) Send hex payload to device. Following the command letter you may type hex digit pairs; end with a newline. These will become the payload of a control packet shipped to the device. The packet will be wrapped with headers, trailers, and checksum appropriate for the current driver type. The first one or two bytes of the payload may be specially interpreted, see the description of the <b>-x</b> of gpsctl 1 .</p>
<p>X</p>
<p>(Direct mode only.) Send raw hex bytes to device. Following the command letter you may type hex digit pairs; end with a newline. These will be shipped to the device.</p>
<p>Ctrl-S</p>
<p>Freeze display, suspend scrolling in debug window.</p>
<p>Ctrl-Q</p>
<p>Unfreeze display, resume normal operation.</p> <h3>NMEA support</h3>
<p>(These remarks apply to not just generic NMEA devices but all extended NMEA devices for which <b>gpsmon</b> presently has support.)</p>
<p>All fields are raw data from the GPS except (a) the &quot;Cooked PVT&quot; window near top of screen, provided as a check and (b) the &quot;PPS offset&quot; field.</p>
<p>There are no device-specific commands. Which generic commands are available may vary by type: examine the output of <b>gpsmon -l</b> to learn more.</p> <h3>SiRF support</h3>
<p>Most information is raw from the GPS. Underlined fields are derived by translation from ECEF coordinates or application of leap-second and local time-zone offsets. 1PPS is the clock lag as usual.</p>
<p>The following commands are supported for SiRF GPSes only:</p>
<p>A</p>
<p>(Direct mode only.) Toggle reporting of 50BPS subframe data.</p>
<p>M</p>
<p>(Direct mode only.) Set (M1) or clear (M0) static navigation. The SiRF documentation says &quot;Static navigation is a position filter designed to be used with motor vehicles. When the vehicle’s velocity falls below a threshold, the position and heading are frozen, and velocity is set to zero. This condition will continue until the computed velocity rises above 1.2 times the threshold or until the computed position is at least a set distance from the frozen place. The threshold velocity and set distance may vary with software versions.&quot;</p>
<p>Non-static mode is designed for use with road navigation software, which often snaps the reported position to the nearest road within some uncertainty radius. You probably want to turn static navigation off for pedestrian use, as it is likely to report speed zero and position changing in large jumps.</p>
<p>P</p>
<p>(Direct mode only.) Toggle navigation-parameter display mode. Toggles between normal display and one that shows selected navigation parameters from MID 19, including the Static Navigation bit toggled by the 'M' command.</p>
<p>To interpret what you see, you will need a copy of the SiRF Binary Protocol Reference Manual.</p> <h3>u-blox support</h3>
<p>Most information is raw from the GPS. Underlined fields are derived by translation from ECEF coordinates. 1PPS is the clock lag as usual. There are no per-type special commands.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>The PPS Offset field will never be updated when running in client mode, even if you can see PPS events in the packet window. This limitation may be fixed in a future release.</p> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b>cgps</b>, (1)<b><a href="/docs/linux/man/1-gpsctl/">gpsctl</a></b>(1), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1), *<a href="/docs/linux/man/1-xgps/">xgps</a>(1)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2013 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Eric S. Raymond</p>
