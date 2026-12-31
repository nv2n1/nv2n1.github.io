---

title: "xgps(1)"
name: "xgps"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xgps/"
description: "xgps – X client for gpsd"
---

<p>xgps – X client for gpsd</p> <h2>SYNOPSIS</h2>
<p>xgps [OPTIONS] [service[:port[:device]]]</p><p>xgps -h</p><p>xgps -V</p><h2>DESCRIPTION</h2>
<p><b>xgps</b> is a simple sample client for gpsd with an X interface. It displays current GNSS position/time/velocity information and (for GNSS receivers that support the feature) the locations of accessible satellites.</p>
<p>In the sky view, satellites are color-coded to indicate quality of signal, consult the data display to the left for exact figures in dB. Diamond-shaped icons indicate GLONASS satellites, squares are used for SBAS (e.g. WAAS, EGNOS), circles indicate GPS, and down-, up-, right-, and left-pointing triangles, respectively, indicate Galileo, BeiDou, QZSS, and other systems' satellites (e.g. IMES, IRNSS, as well as unknown systems). Filled icons were used in the current fix, outline icons were not. Hovering over a symbol with the mouse pointer will temporarily display a small popup window with the satellite details from the Satellite List pane.</p>
<p><b>xgps</b> will run fine as a normal user, and fine as root. Running <b>xgps</b> under <b>sudo</b> will cause some loss of functionality.</p> <h2>OPTIONS</h2>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>Causes the client to emit a summary of its options and then exit.</p>
<p><b>-device DEVICE</b></p>
<p>The device on the host to connect to. The default is empty (any).</p>
<p><b>-D LVL</b>, <b>--debug LVL</b></p>
<p>Sets the debug level, it is primarily for use by GPSD developers. It enables various progress messages to standard error.</p>
<p><b>--host HOST</b></p>
<p>The host (server) to connect to. The default is localhost.</p>
<p><b>-l FMT</b>, <b>--llfmt FMT</b></p>
<p>Set the format of latitude and longitude reports. The value 'd' produces decimal degrees and is the default. The value 'm' produces degrees and decimal minutes. The value 's' produces degrees, minutes, and decimal seconds.</p>
<p><b>-p PORT</b>, <b>--port PORT</b></p>
<p>The port to connect to. The default is 2947.</p>
<p><b>-r DEG</b>, <b>--rotate DEG</b></p>
<p>Accepts an argument in degrees to rotate the skyview counterclockwise.</p>
<p><b>-c FORMAT</b>, <b>--const FORMAT</b></p>
<p>Display format of constellation. Can display abbreviated, full name, or full name &amp; flag where possible. NOTE: flags require a UTF-8 font with emoji flags</p>
<p><b>-V</b>, <b>--version</b></p>
<p>This option causes each client to dump the package version and exit.</p> <h2>ARGUMENTS</h2>
<p>By default, clients collect data from the local <b>gpsd</b> daemon running on localhost, using the default GPSD port 2947. The optional argument to any client may override this behavior: <b>[server[:port[:device]]]</b></p>
<p>For further explanation and examples, see the <b>ARGUMENTS</b> section in the <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1) man page</p> <h2>ENVIRONMENT</h2>
<p>The <b>XGPSOPTS&gt;</b> environment variable may be set to pass commonly used command line options to <b>xgps</b>. This is often used to set the <b>-u</b> option for locale-specific units. <b>XGPSOPTS</b> is processed before the CLI options.</p>
<p><b>xgps</b> also looks at other envitonment variables to figure out the units for display — imperial, nautical, or metric. Here are the variables and values checked:</p>
 <pre>    GPSD_UNITS one of:
              i          = miles/feet
              imperial   = miles/feet
              n          = knots/feet
              nautical   = knots/feet
              m          = km/meters
              metric     = km/meters
    LC_MEASUREMENT
              en_US      = miles/feet
              C          = miles/feet
              POSIX      = miles/feet
              [other]    = km/meters
    LANG
              en_US      = miles/feet
              C          = miles/feet
              POSIX      = miles/feet
              [other]    = km/meters</pre> <p>The <b>-u</b> or <b>--units</b> option overrides these preferences.</p>
<p>The <b>-u</b> option can be used to set the system units for display; follow the keyword with 'i' for 'imperial' for American units (International Feet in altitude and error estimates, miles per hour in speeds), 'n' for 'nautical' (feet in altitude and error estimates, knots in speed) or 'm' for 'metric' (meters in altitude and error estimates, kilometers per hour in speed).</p>
<p>Note: The USA Survey Foot is not supported.</p>
<p>The environment variable <b>GPSD_UNITS</b> is checked if no unit system is specified on the command line or in <b>XPGSOPTS</b> it may be set to 'i'. 'imperial', 'm', 'metric', or 'n', 'nautical'.</p>
<p><b>LC_MEASUREMENT</b> and then <b>LANG</b> are checked if no unit system has been specified on the command line, in <b>XPGSOPTS</b> or in <b>GPSD_UNITS</b>. If the value is 'C', 'POSIX', or begins with 'en_US', the unit system is set to imperial. The default if no system has been selected defaults to metric.</p> <h2>MENU OPTIONS</h2>
<p>File &gt; Connect</p>
<p>Try to open a new server connection, defaulting to the previous server.</p>
<p>File &gt; Disconnect</p>
<p>Use the 'disconnect' feature to sever the current server connection without exiting the software.</p>
<p>File &gt; Devices</p>
<p>This allows you to change which device XGPS reports data from, defaulting to all devices.</p>
<p>File &gt; Quit</p>
<p>Quit xgps.</p>
<p>View</p>
<p>Toggle the visibility of panels in the display; the panels are (from top to bottom) a satellite sky view, and data from Global Positioning Satellites, the (nautical) Automatic Identification System, attitude sensor, Inertal Mesaurement Units, noise statistics, and Real-Time Kinematic positioning. Xgps shows the satellite Skyview and GPS panels by default, the AIS panel hides until selected, and the attitude, IMU, noise, and RTK panels don’t automatically reveal themselves until appropriate data is received.</p>
<p>Units &gt; Imperial, Metric, Nautical</p>
<p>Select the unit set used for speed and altitude. This setting defaults to metric unless xgps detects an American, &quot;C&quot;, or &quot;POSIX&quot; setting for either the LANG or LC_MEASUREMENT environment variables (see above).</p>
<p>Units &gt; DD.dd, DD MM.mm, DD MM SS.ss</p>
<p>Set the angle format in degrees, degrees-minutes, or degrees-minutes seconds. The last unit is a floating point number and previous integers.</p>
<p>Units &gt; 30, 45, Off</p>
<p>Change the satellite scatter graphs banding defaults to 30 degrees.</p>
<p>Units &gt; Mag North Up, Track Up, True North Up</p>
<p>Change the orientation in the satellite scatter graph to your liking, defaulting to true north.</p>
<p>Help &gt; About</p>
<p>Show information about xgps.</p> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1), <b><a href="/docs/linux/man/1-xgpsspeed/">xgpsspeed</a></b>(1)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHORS</h2>
<p>Remco Treffcorn</p>
<p>Derrick Brashear</p>
<p>Russ Nelson</p>
<p>Eric S. Raymond</p>
