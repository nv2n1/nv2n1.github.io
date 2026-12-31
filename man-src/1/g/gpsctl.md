---

title: "gpsctl(1)"
name: "gpsctl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpsctl/"
description: "gpsctl – control the modes of a GNSS receiver"
---

<p>gpsctl – control the modes of a GNSS receiver</p> <h2>SYNOPSIS</h2>
<p>gpsctl [OPTIONS] [serial-port]</p><p>gpsctl -h</p><p>gpsctl -V</p><h2>DESCRIPTION</h2>
<p><b>gpsctl</b> can switch a dual-mode GNSS receiver between NMEA and vendor-binary modes. It can also be used to set the device baud rate. Note: Not all devices have these capabilities.</p>
<p>If you have only one GNSS receiver attached to your machine, and <b>gpsd</b> is running, it is not necessary to specify the device; <b>gpsctl</b> does its work through <b>gpsd</b>, which will locate it for you.</p>
<p>When <b>gpsd</b> is running, <b>gpsctl</b> may be run as any user, or as root.</p>
<p>When <b>gpsd</b> is not running, the device specification is required, and you will need to be running as root or be a member of the device’s owning group in order to have write access to the device. On many Unix variants the owning group will be named 'dialout'.</p>
<p>Running under <b>sudo</b> will cause some loss of functionality.</p> <h2>OPTIONS</h2>
<p>The program accepts the following options:</p>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>Display program usage and exit.</p>
<p><b>-b</b>, <b>--binary</b></p>
<p>Put the GNSS receiver into native (binary) mode.</p>
<p><b>-c RATE</b>, <b>--rate RATE</b></p>
<p>Change the receivers’s cycle time. Units are seconds. Note, most receivers have a fixed cycle time of 1 second.</p>
<p><b>-D LVL</b>, <b>--debug LVL</b></p>
<p>Set level of debug messages.</p>
<p><b>-e</b>, <b>--echo</b></p>
<p>Generate the packet from any other arguments specified and ship it to standard output instead of the device. This switch can be used with the <b>-t</b> option without specifying a device. Note: the packet data for a binary prototype will be raw, not ASCII-ized in any way.</p>
<p><b>-f</b>, <b>--force</b></p>
<p>Force low-level, direct, access (not through the daemon).</p>
<p><b>-l</b>, <b>--list</b></p>
<p>List a table showing which option switches can be applied to which device types, and exit.</p>
<p><b>-n</b>, <b>--nmea</b></p>
<p>Put the GNSS receiver into NMEA mode.</p>
<p><b>-r</b>, <b>--reset</b></p>
<p>Reset the GNSS receiver. Device port and type must be specified.</p>
<p><b>-R</b>, <b>--rmshm</b></p>
<p>Remove the GPSD shared-memory segment used for SHM export. This option will normally only be of interest to GPSD developers.</p>
<p><b>-s SPEED</b>, <b>--speed SPEED</b></p>
<p>Set the baud rate at which the receiver emits packets.</p>
<p>Use the <b>-s</b> option with caution. On USB and Bluetooth GPSes it is also possible for serial mode setting to fail either because the serial adaptor chip does not support non-8N1 modes or because the device firmware does not properly synchronize the serial adaptor chip with the UART on the GPS chipset when the speed changes. These failures can hang your device, possibly requiring a GPS power cycle or (in extreme cases) physically disconnecting the NVRAM backup battery.</p>
<p><b>-t TYPE</b>, <b>--type TYPE</b></p>
<p>Force the device type.</p>
<p><b>-T TIMEOUT</b>, <b>--timeout TIMEOUT</b></p>
<p>Change the sampling timeout. Defaults to 8 seconds, which should always be sufficient to get an identifying packet from a device emitting at the normal rate of 1 per second.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display program version and exit.</p>
<p><b>-x STR</b>, <b>--ship STR</b></p>
<p>Send the specified control string to the GNSS receiver. C-style backslash escapes in the string are decoded. Use \xNN for hex, \e will be replaced with ESC.</p> <pre>In normal mode, through _gpsd_, the decoded string is passed through,
unchanged top _gpsd_ which in turns sends it to the receiver.  Headers,
checksums, and suffffices must be provided.</pre>  <pre>In low-level, (direct) mode *gpsctl* will provide packet headers and
trailers and checksum as appropriate for binary packet types, and
whatever checksum and trailer is required for text packet types.</pre>  <pre>You must include the leading $ for NMEA packets.</pre>  <pre>When sending to a UBX, Allystar or CASIC device, the first two bytes
of the string supplied will become the message class and type, and the
remainder the payload.</pre>  <pre>When sending to a Navcom NCT or Trimble TSIP device, the first byte is
interpreted as the command ID and the rest as payload.</pre>  <pre>When sending to a Zodiac device, the first two bytes are used as a
message ID of type little-endian short, and the remainder as payload
in byte pairs interpreted as little-endian short.</pre>  <pre>For all other supported binary GPSes (notably including SiRF) the
string is taken as the entire message payload and wrapped with
appropriate header, trailer and checksum bytes.</pre> <p>The argument of the forcing option, <b>-t</b>, should be a string which is contained in exactly one of the known driver names; for a list, do <b>gpsctl -l</b>.</p>
<p>Forcing the device type behaves somewhat differently depending on whether this tool is going through the daemon or not. In high-level mode, if the device that daemon selects for you doesn’t match the driver you specified, <b>gpsctl</b> exits with a warning. (This may be useful in scripts.)</p>
<p>In low-level mode, if the device identifies as a Generic NMEA, use the selected driver instead. This will be useful if you have a GPS device of known type that is in NMEA mode and not responding to probes. (This option was originally implemented for talking to SiRFStar I chips, which don’t respond to the normal SiRF ID probe.)</p>
<p>If no options are given, the program will display a message identifying the GPS type of the selected device and exit.</p>
<p>Reset (<b>-r</b>) operations must stand alone; others can be combined. gpsctl will execute multiple options in this order: mode change (-b or -n) first, speed changes (-s) second, cycle rate (-c) third and control strings (-x) last.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>By setting the environment variable <b>GPSD_SHM_KEY</b>, you can control the key value used to designate the shared-memory segment removed with the -R option. This will be useful mainly when isolating test instances of <b>gpsd</b> from production ones.</p> <h2>EXAMPLES</h2>
<p><b>gpsctl /dev/ttyUSB0</b></p>
<p>Attempt to identify the device on USB serial device 0. Time out after the default number of seconds. Adding the <b>-f</b> will force low-level access and suppress the normal complaint when this tool can’t find a GPSD to work through.</p>
<p><b>gpsctl -f -n -s 9600 /dev/ttyUSB0</b></p>
<p>Use low-level operations (not going through a <b>gpsd</b> instance) to switch a GPS to NMEA mode at 9600bps. The tool will identify the GPS type itself.</p>
<p><b>gpsctl -x '\xb5\x62\x0a\x04\x00\x00\x0e\x34'</b></p>
<p>Send a request for UBX-MON-VER to a <i>gpsd</i> connected GNSS receiver.</p> <h2>BUGS</h2>
<p>SiRF GPSes can only be identified by the success of an attempt to flip them into SiRF binary mode. Thus, the process of probing one of these running in NMEA will change its behavior.</p>
<p>Baud rate and mode changes work in direct mode but are not reliable in client mode. This will be fixed in a future release.</p> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b>gpsdctl</b>(1), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1), <b>ubxtool</b>(1), <b>zerk</b>(1)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Eric S. Raymond</p>
