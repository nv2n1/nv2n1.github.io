---

title: "xgpsspeed(1)"
name: "xgpsspeed"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xgpsspeed/"
description: "xgpsspeed – X speedometer for gpsd"
---

<p>xgpsspeed – X speedometer for gpsd</p> <h2>SYNOPSIS</h2>
<p>xgpsspeed [OPTIONS] [service[:port[:device]]]</p><p>xgpsspeed -h</p><p>xgpsspeed -V</p><h2>DESCRIPTION</h2>
<p><b>xgpsspeed</b> is a speedometer that uses position information from gpsd.</p>
<p>The default display mode is a speed and track presentation modeled after a marine navigation display; for backward compatibility the <b>--nautical</b> option forces this mode. The <b>--landspeed</b> option produces a simple speedometer.</p>
<p>The <b>--speedunits</b> option can be used to set the speed units for display; follow the keyword with &quot;knots&quot; for nautical miles per hour, &quot;kmh&quot; for kilometers per hour, or &quot;mph&quot; for miles per hour. The default is miles per hour.</p>
<p>In the nautical mode only, <b>--maxspeed</b> sets the maximum on the speedometer.</p>
<p><b>xgpsspeed</b> will run fine as a normal user, and fine as root. Running <b>xgpsspeed</b> under <b>sudo</b> will cause some loss of functionality.</p> <h2>OPTIONS</h2>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>Causes the client to emit a summary of its options and then exit.</p>
<p><b>-device DEVICE</b></p>
<p>The device on the host to connect to. The default is empty (any).</p>
<p><b>-D LVL</b>, <b>--debug LVL</b></p>
<p>Sets the debug level, it is primarily for use by GPSD developers. It enables various progress messages to standard error.</p>
<p><b>--host HOST</b></p>
<p>The host (server) to connect to. The default is localhost.</p>
<p><b>-p PORT</b>, <b>--port PORT</b></p>
<p>The port to connect to. The default is 2947.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>This option causes each client to dump the package version and exit.</p> <h2>ARGUMENTS</h2>
<p>By default, clients collect data from the local <b>gpsd</b> daemon running on localhost, using the default GPSD port 2947. The optional argument to any client may override this behavior: <b>[server[:port[:device]]]</b></p>
<p>For further explanation, and examples, see the <b>ARGUMENTS</b> section in the <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1) man page</p> <h2>ENVIRONMENT</h2>
<p>The environment variable <b>GPSD_UNITS</b> is checked if no unit system is specified on the command line. It may be set to 'i'. 'imperial', 'm', 'metric', or 'n', 'nautical'.</p>
<p><b>LC_MEASUREMENT</b> and then <b>LANG</b> are checked if no unit system has been specified on the command line, or in <b>GPSD_UNITS</b>. If the value is 'C', 'POSIX', or begins with 'en_US' the unit system is set to imperial. The default if no system has been selected defaults to metric.</p> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1), <b><a href="/docs/linux/man/1-xgps/">xgps</a></b>(1)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2013 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHORS</h2>
<p>Chen Wei</p>
<p>Robin Wittler</p>
