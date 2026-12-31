---

title: "gegps(1)"
name: "gegps"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gegps/"
description: "gegps – Google Earth client for gpsd"
---

<p>gegps – Google Earth client for gpsd</p> <h2>SYNOPSIS</h2>
<p>gegps [OPTIONS] [server[:port[:device]]]</p><p>gegps -h</p><p>gegps -V</p><h2>DESCRIPTION</h2>
<p><b>gegps</b> program collects fixes from gpsd and feeds them to a running instance of Google Earth for live location tracking.</p> <h2>OPTIONS</h2>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>Print a summary of options and then exit.</p>
<p><b>-d DIR</b>, <b>--kmldir DIR</b></p>
<p>Specify the location of the Google Earth installation directory. If not specified, it defaults to the current directory.</p>
<p><b>-D LVL</b>, <b>--debug LVL</b></p>
<p>Sets the debug level; it is primarily for use by GPSD developers. It enables various progress messages to standard error.</p>
<p><b>--device DEVICE</b></p>
<p>Connect to device DEVICE on gpsd host.</p>
<p><b>--host HOST</b></p>
<p>Connect to gpsd on host HOST.</p>
<p><b>-i</b>, <b>--initialize</b></p>
<p>If you have the free (non-subscription) version, start by running with the <b>-i</b> option to drop a clue in the Google Earth installation directory, as 'Open_in_Google_Earth_RT_GPS.kml', then open that file in Places (File &gt; Open...). Run <b>gegps</b> in the normal way after that.</p>
<p><b>--port PORT</b></p>
<p>Connect to gpsd on port PORT.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print the package version and exit.</p>
<p><b>gegps</b> does not require root privileges, it should be run as the same user that your Google Earth client is running as.</p> <h2>ARGUMENTS</h2>
<p>By default, clients collect data from the local <b>gpsd</b> daemon running on localhost, using the default GPSD port 2947. The optional argument to any client may override this behavior: <b>[server[:port[:device]]]</b></p>
<p>For further explanation, and examples, see the <b>ARGUMENTS</b> section in the <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1) man page</p> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpsctl/">gpsctl</a></b>(1), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1), <b><a href="/docs/linux/man/1-gpsprof/">gpsprof</a></b>(1), fake*(1), <b><a href="/docs/linux/man/1-gpscat/">gpscat</a></b>(1), <b>gps*gpspipe</b>(1), <b><a href="/docs/linux/man/1-xgps/">xgps</a></b>(1). <b><a href="/docs/linux/man/1-xgpsspeed/">xgpsspeed</a></b>(1)</p>
<p><b><a href="/docs/linux/man/3-libgps/">libgps</a></b>(3), <b><a href="/docs/linux/man/3-libgpsmm/">libgpsmm</a></b>(3)</p>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2013 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p>
