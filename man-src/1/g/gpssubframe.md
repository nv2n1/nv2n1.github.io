---
title: "gpssubframe(1)"
name: "gpssubframe"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpssubframe/"
description: "gpssubframe – tool to dump subframe sentences from gpsd"
---

<p>gpssubframe – tool to dump subframe sentences from gpsd</p> <h2>SYNOPSIS</h2>
<p>gpssubframe [OPTIONS] [server[:port[:device]]]</p><p>gpssubframe -h</p><p>gpssubframe -V</p><h2>DESCRIPTION</h2>
<p><b>gpssubframe</b> is a tool to connect to <b>gpsd</b> and dump decoded subframe data to stdout. This is only useful if your GNSS receiver can output GPS subframe messages, and is configured to do so. A working knowledge of IS-GPS-200 is also required. Keep your copy close at hand.</p>
<p><b>gpssubframe</b> does not require root privileges, but will run fine as root. It can be run concurrently with other tools connecting to the local <b>gpsd</b> without causing problems.</p>
<p>The program will accumulate subframe messages and output them by GPS satellite number on exit. By default the program never exits unless the user selects the number of seconds to run or number of messages to capture.</p>
<p>By default <b>gpssubframe</b> connects to a <b>gpsd</b> running on the local host. Optionally a host, TCP/IP port number and remote device can be given.</p> <h2>OPTIONS</h2>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>-Print a usage message and exit.</p>
<p><b>-c COUNT</b>, <b>--count COUNT</b></p>
<p>Exit after COUNT subframe messages.</p>
<p><b>-D DEBUG</b>, <b>--debug DEBUG</b></p>
<p>Set level of debug. Must be integer. Default 0.</p>
<p><b>--desc</b></p>
<p>Print long descriptions.</p>
<p><b>--device DEVICE</b></p>
<p>Connect to device DEVICE on <b>gpsd</b> host.</p>
<p><b>-D LVL</b>, <b>--debug LVL</b></p>
<p>Set debug level to LVL.</p>
<p><b>--file FILE</b></p>
<p>Read gpsd JSON from FILE instead of from gpsd..</p>
<p><b>--host HOST</b></p>
<p>Connect to gpsd on host HOST.</p>
<p><b>--load LOADFILE</b></p>
<p>Load saved JSON Subframe, TPV, and RAW data trom LOADFILE.</p>
<p><b>-n COUNT</b>, <b>--count COUNT</b></p>
<p>Count of messages to parse. 0 to disable.</p>
<p><b>--port PORT</b></p>
<p>Connect to <b>gpsd</b> on port PORT.</p>
<p><b>--progress</b></p>
<p>Print progress reports as messages are received.</p>
<p><b>--satpos</b></p>
<p>Compute GPS satellite positions before exit. If <b>--time</b> is given, the positions will be calculated at the time. Otherwise if a RAW message was received, the measurement time in that message will be used. The last resort is to use the time from the last TPV message is used.</p>
<p><b>--save SAVEFILE</b></p>
<p>Save decoded Subframe data in SAVEFILE as JSON. If present, the last TPV and RAW JSON records will also be saved.</p>
<p><b>--test</b></p>
<p>Run <b>--satpos</b> selftest code.</p>
<p><b>--time SEC</b></p>
<p>Compute satellite position at time SEC in POSIX seconds.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print the program version, then exit.</p>
<p><b>-x SEC</b>, <b>--seconds SEC</b></p>
<p>Seconds of messages to parse. 0 to disable.</p> <h2>ARGUMENTS</h2>
<p>By default, clients collect data from the local <b>gpsd</b> daemon running on localhost, using the default GPSD port 2947. The optional argument to any client may override this behavior: <b>[server[:port[:device]]]</b></p>
<p>For further explanation, and examples, see the <b>ARGUMENTS</b> section in the <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1) man page</p> <h2>EXAMPLES</h2>
<p>First configure a u-blox 9-series to output subframe messages. Then have <b>gpssubframe</b> gather one complete set of subframes, then print the data organized by GPS satellite number. Be sure to replace <b>-P 22</b> with the correct protocol version for your receiver. Then calculate and print the known satellite positions as well as the azimuth, elevation, and range from the current position:</p>
 <pre>ubxtool -P 22 -e SFRBX
gpssubframe -x 750 --satpos</pre> <p>If staring at a blank screen for 12.5 minutes is too stressful, then enable progress messages:</p>
 <pre>gpssubframe -x 750 --satpos --progress</pre> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1), <b><a href="/docs/linux/man/1-gpsprof/">gpsprof</a></b>(1), <b><a href="/docs/linux/man/1-gpsfake/">gpsfake</a></b>(1).</p>
<p>IS-GPS-200 &quot;NAVSTAR GPS Space Segment/Navigation User Segment Interfaces&quot;</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2020 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Gary E. Miller</p>
