---

title: "cgps(1)"
name: "cgps"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cgps/"
description: "cgps – curses terminal client for gpsd"
---

<p>cgps – curses terminal client for gpsd</p> <h2>SYNOPSIS</h2>
<p>cgps [OPTIONS] [server[:port[:device]]]</p><p>cgps -h</p><p>cgps -V</p><h2>DESCRIPTION</h2>
<p><b>cgps</b> is an ncurses based <b>gpsd</b> client. It is able to run on a serial terminal or terminal emulator. It resembles <b><a href="/docs/linux/man/1-xgps/">xgps</a></b>(1), but without the pictorial satellite display and does not require X or other windowing system.</p>
<p><b>cgps</b> does not require root privileges. It will also run fine as root. Running under sudo will cause loss of functionality.</p>
<p>None of the error estimates provided by <b>gpsd</b>, and displayed by <b>cgps</b>, should be taken as anything other than &quot;goodness&quot; levels. GNSS receiver manufactures often do not document the basis for their estimates. Those that do document their estimates are inconsistent about what they mean.</p> <h2>OPTIONS</h2>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>Print a summary of options and then exit.</p>
<p><b>-D LVL</b>, <b>--debug LVL</b></p>
<p>Sets the debug level; it is primarily for use by GPSD developers. It enables various progress messages to standard error.</p>
<p><b>-i</b>, <b>--imu</b></p>
<p>Show IMU instead of fix and satellite data.</p>
<p><b>-l FMT</b>, <b>--llfmt FMT</b></p>
<p>Sets the format of latitude and longitude reports. The value 'd' produces decimal degrees and is the default. The value 'm' produces degrees and decimal minutes. The value 's' produces degrees, minutes, and decimal seconds.</p>
<p><b>-m</b>, <b>--magtrack</b></p>
<p>Display tracks as magnetic, not true.</p>
<p><b>-m</b>, <b>--magtrack</b></p>
<p>Display your magnetic track (as opposed to your true track). This is a calculated value, not a measured value. Magnetic variation is always potentially subject to large errors, but is usually better than two degrees.</p>
<p><b>-s</b>, <b>--silent</b></p>
<p>Prevents <b>cgps</b> from displaying the raw data coming from the daemon. This display can also be toggled with the s command.</p>
<p><b>-u UNITS</b>, <b>--units UNITS</b></p>
<p>Set the system units for display; follow the keyword with 'i' for 'imperial' for American units (International Feet in altitude and error estimates, miles per hour in speeds), 'n' for 'nautical' (feet in altitude and error estimates, knots in speed) or 'm' for 'metric' (meters in altitude and error estimates, kilometers per hour in speeds).</p><p>Note: The USA Survey Foot is not supported.</p> <p><b>-V</b>, <b>--version</b></p>
<p>Print the package version and exit.</p> <h2>ARGUMENTS</h2>
<p>By default, clients collect data from the local <b>gpsd</b> daemon running on localhost, using the default GPSD port 2947. The optional argument to any client may override this behavior: <b>[server[:port[:device]]]</b></p>
<p>For further explanation, and examples, see the <b>ARGUMENTS</b> section in the <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1) man page</p> <h2>COMMANDS</h2>
<p><b>cgps</b> terminates when you send it a SIGHUP or SIGINT; given default terminal settings this will happen when you type Ctrl-C at it.</p>
<p><b>cgps</b> will accept a few single letter commands while running:</p>
<p><b>c</b></p>
<p>Clear the bottom window.</p>
<p><b>d</b></p>
<p>Show lat/lon dd.dddddddd, dd mm.mmmmmm and dd mm ss.ssss</p>
<p><b>h</b></p>
<p>Popup a help window.</p>
<p><b>i</b></p>
<p>Use imperial units.</p>
<p><b>m</b></p>
<p>Use metric units.</p>
<p><b>n</b></p>
<p>Use nautical units.</p>
<p><b>q</b></p>
<p>Clear screen and exit</p>
<p><b>s</b></p>
<p>Toggle showing raw JSON data in the bottom window.</p>
<p><b>t</b></p>
<p>Toggle true/magnetic track.</p> <h2>ENVIRONMENT</h2>
<p>The environment variable <b>GPSD_UNITS</b> is checked if no unit system is specified on the command line. It may be set to 'i'. 'imperial', 'm', 'metric', or 'n', 'nautical'.</p>
<p>LC_MEASUREMENT and then LANG are checked if no unit system has been specified on the command line, or in GPSD_UNITS. If the value is 'C', 'POSIX', or begins with 'en_US' the unit system is set to imperial. The default if no system has been selected defaults to metric.</p> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p>
<p><b>2</b></p>
<p>failure: terminal too small</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gegps/">gegps</a></b>(1), <b><a href="/docs/linux/man/1-gpsctl/">gpsctl</a></b>(1), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1), gpsprof*(1), <b><a href="/docs/linux/man/1-gpsfake/">gpsfake</a></b>(1), <b><a href="/docs/linux/man/1-gpscat/">gpscat</a></b>(1), <b><a href="/docs/linux/man/1-gpspipe/">gpspipe</a></b>(1), <b><a href="/docs/linux/man/1-xgps/">xgps</a></b>(1). <b><a href="/docs/linux/man/1-xgpsspeed/">xgpsspeed</a></b>(1)</p>
<p><b><a href="/docs/linux/man/3-libgps/">libgps</a></b>(3), <b><a href="/docs/linux/man/3-libgpsmm/">libgpsmm</a></b>(3)</p>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2013 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p>
