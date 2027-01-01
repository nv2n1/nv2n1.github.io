---

title: "lcdgps(1)"
name: "lcdgps"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lcdgps/"
description: "lcdgps – LCD client for gpsd"
---

<p>lcdgps – LCD client for gpsd</p> <h2>SYNOPSIS</h2>
<p>lcdgps [OPTIONS] [server[:port[:device]]]</p><p>lcdgps -h</p><p>lcdgps -V</p><h2>DESCRIPTION</h2>
<p><b>lcdgps</b> is a client that passes <b>gpsd</b> data to <b>lcdproc</b>, turning your car computer into a very expensive and nearly feature-free GPS receiver. Currently assumes a 4x40 LCD and writes data formatted to fit that size screen. Also displays 4- or 6-character Maidenhead grid square output.</p>
<p><b>lcdgps</b> does not require root privileges. It will also run fine as root. Running under sudo will cause loss of functionality.</p> <h2>OPTIONS</h2>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>Print a summary of options and then exit.</p>
<p><b>-s</b>, <b>--sleep</b></p>
<p>Sleep for 10 seconds before starting.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print the package version and exit.</p> <h2>ARGUMENTS</h2>
<p>By default, clients collect data from the local <b>gpsd</b> daemon running on localhost, using the default GPSD port 2947. The optional argument to any client may override this behavior: <b>[server[:port[:device]]]</b></p>
<p>For further explanation, and examples, see the <b>ARGUMENTS</b> section in the <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1) man page</p> <h2>ENVIRONMENT</h2>
<p>The environment variable <b>GPSD_UNITS</b> is checked if no unit system is specified on the command line. It may be set to 'i'. 'imperial', 'm', 'metric', or 'n', 'nautical'.</p>
<p>LC_MEASUREMENT and then LANG are checked if no unit system has been specified on the command line, or in GPSD_UNITS. If the value is 'C', 'POSIX', or begins with 'en_US' the unit system is set to imperial. The default if no system has been selected defaults to metric.</p> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cgps/">cgps</a></b>(1), <b><a href="/docs/linux/man/1-gegps/">gegps</a></b>(1), <b><a href="/docs/linux/man/1-gpsctl/">gpsctl</a></b>(1), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1), gpsprof*(1), <b><a href="/docs/linux/man/1-gpsfake/">gpsfake</a></b>(1), <b><a href="/docs/linux/man/1-gpscat/">gpscat</a></b>(1), <b><a href="/docs/linux/man/1-gpspipe/">gpspipe</a></b>(1), xgps*(1). <b><a href="/docs/linux/man/1-xgpsspeed/">xgpsspeed</a></b>(1)</p>
<p><b><a href="/docs/linux/man/3-libgps/">libgps</a></b>(3), <b><a href="/docs/linux/man/3-libgpsmm/">libgpsmm</a></b>(3)</p>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2013 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p>
