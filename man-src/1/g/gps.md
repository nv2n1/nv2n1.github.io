---

title: "gps(1)"
name: "gps"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gps/"
description: "gps – Overview of gpsd clients and helpers"
---

<p>gps – Overview of gpsd clients and helpers</p> <h2>SYNOPSIS</h2>
<p>Clients:</p><p>cgps [OPTIONS] [server[:port[:device]]]</p><p>gegps [OPTIONS] [server[:port[:device]]]</p><p>gps2udp [OPTIONS] [server[:port[:device]]]</p><p>gpscsv [OPTIONS] [server[:port[:device]]]</p><p>gpspipe [OPTIONS] [server[:port[:device]]]</p><p>gpsplot [OPTIONS] [server[:port[:device]]]</p><p>gpsprof [OPTIONS] [server[:port[:device]]]</p><p>gpsrinex [OPTIONS] [server[:port[:device]]]</p><p>gpssubframe [OPTIONS] [server[:port[:device]]]</p><p>gpxlogger [OPTIONS] [server[:port[:device]]]</p><p>lcdgps [OPTIONS] [server[:port[:device]]]</p><p>ubxtool [OPTIONS] [server[:port[:device]]]</p><p>xgps [OPTIONS] [server[:port[:device]]]</p><p>xgpsspeed [OPTIONS] [server[:port[:device]]]</p><p>zerk [OPTIONS] [server[:port[:device]]]</p><p>Helpers:</p><p>gpscat [OPTIONS] file-or-serial-port</p><p>gpsctl [OPTIONS]</p><p>gpsdctl action device</p><p>gpsdecode [OPTIONS]</p><p>gpsdebuginfo</p><p>gpsfake [OPTIONS]</p><p>gpsinit [OPTIONS]</p><p>ntpshmmon [OPTIONS]</p><p>ppscheck [OPTIONS] device</p><h2>DESCRIPTION</h2>
<p><b>gpsd</b> is a daemon for managing GPS receivers, GNSS receivers, AIS receivers, and more. Over time it has agglomerated a number of diverse clients that communicate with <b>gpsd</b> for various tasks.</p> <h3>CLIENTS</h3>
<p>Each of the <b>gpsd</b> clients connects to a <b>gpsd</b> daemon to use the data in various ways. See the sections ARGUMENTS and OPTIONS for more information on the clients.</p>
<p><b>cgps</b></p>
<p>curses terminal client for gpsd</p>
<p><b>gegps</b></p>
<p>Google Earth client for gpsd</p>
<p><b>gps</b></p>
<p>Overview of gpsd clients and helpers</p>
<p><b>gpscsv</b></p>
<p>dump the JSON output from gpsd as CSV</p>
<p><b>gpsdecode</b></p>
<p>decode GPS, RTCM or AIS streams into a readable format</p>
<p><b>gpspipe</b></p>
<p>tool to connect to gpsd and retrieve sentences</p>
<p><b>gpsplot</b></p>
<p>tool to dynamically dump plot data from gpsd</p>
<p><b>gpsprof</b></p>
<p>profile a GPS and gpsd, plotting latency information</p>
<p><b>gpsrinex</b></p>
<p>Read data from gpsd convert to RINEX3 and save to a file.</p>
<p><b>gpssubframe</b></p>
<p>tool to dump subframe sentences from gpsd</p>
<p><b>gpxlogger</b></p>
<p>Tool to connect to gpsd and generate a GPX file</p>
<p><b>lcdgps</b></p>
<p>LCD client for gpsd</p>
<p><b>xgps</b></p>
<p>X client for gpsd</p>
<p><b>xgpsspeed</b></p>
<p>X speedometer for gpsd</p> <h3>HELPERS</h3>
<p>The <b>gpsd</b> helpers can be used for administration of <b>gpsd</b> systems.</p>
<p><b>gps2udp</b></p>
<p>feed the take from gpsd to one or more aggregation sites</p>
<p><b>gpscat</b></p>
<p>dump the output from a GPS</p>
<p><b>gpsctl</b></p>
<p>control the modes of a GNSS receiver</p>
<p><b>gpsdctl</b></p>
<p>tool for sending commands to gpsd over its control socket</p>
<p><b>gpsdebuginfo</b></p>
<p>Generate a gpsd debug dump of your host.</p>
<p><b>gpsfake</b></p>
<p>test harness for gpsd, simulating a GNSS receiver</p>
<p><b>gpsinit</b></p>
<p>initialize CAN kernel modules for GPSD</p>
<p><b>ntploggps</b></p>
<p>log gpsd data</p>
<p><b>ntpshmmon</b></p>
<p>capture samples from gpsd or other ntpd refclock sources</p> <h3>LIBRARIES</h3>
<p>Programmers can find additional information on the <b>gpsd</b> here:</p>
<p><b>gpsd_json</b></p>
<p>gpsd request/response protocol</p>
<p><b>libgps</b></p>
<p>C service library for communicating with the GPS daemon</p>
<p><b>libgpsmm</b></p>
<p>C++ and QT class wrappers for the GPS daemon</p>
<p><b>libQgpsmm</b></p>
<p>C++ and QT class wrappers for the GPS daemon</p> <h2>OPTIONS</h2>
<p>The <b>gpsd</b> clients share a few common options:</p>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>Print a summary of options and then exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print the package version and exit.</p> <h2>ARGUMENTS</h2>
<p>By default, clients collect data from the local <b>gpsd</b> daemon running on localhost, using the default GPSD port 2947. The optional argument to any client may override this behavior:</p>
<p><b>[server[:port[:device]]]</b></p>
<p><b>server</b></p>
<p>The optional host name, IPv4 address, or IPv6 address of the <b>gpsd</b> daemon to connect to. If the server specification contains square brackets, the part inside them is taken as an IPv6 address and port/device suffixes are only parsed after the trailing bracket. The default is localhost.</p>
<p><b>port</b></p>
<p>The optional TCP port of the daemon to connect to. The default is 2947.</p>
<p><b>device</b></p>
<p>The optional device name to be watched.</p>
<p>Some possible cases look like this:</p>
<p>example.com</p>
<p>Connect to the default port 2497 on example.com, trying both IPv4 and IPv6.</p>
<p>example.com:2317</p>
<p>Look at port 2317 on example.com, trying both IPv4 and IPv6.</p>
<p>localhost::/dev/ttyS1</p>
<p>Look at the default port, 2947, of localhost, trying both IPv4 and IPv6 and watching output from serial device 1.</p>
<p>71.162.241.5:2317:/dev/ttyS3</p>
<p>Look at port 2317 at the specified IPv4 address, collecting data from attached serial device 3.</p>
<p>[FEDC:BA98:7654:3210:FEDC:BA98:7654:3210]:2317:/dev/ttyS5</p>
<p>Look at port 2317 at the specified IPv6 address, collecting data from attached serial device 5.</p> <h2>ENVIRONMENT</h2>
<p>Most of the <b>gpsd</b> clients check for the environment variables <b>GPSD_UNITS</b>, <b>LC_MEASUREMENT</b>, and <b>LANG</b>. Maybe more.</p>
<p><b>GPSD_UNITS</b> is checked if no unit system is specified on the command line. It may be set to 'i'. 'imperial', 'm', 'metric', or 'n', 'nautical'.</p>
<p><b>LC_MEASUREMENT</b> and then <b>LANG</b> are checked if no unit system has been specified on the command line, or in <b>GPSD_UNITS</b>. If the value is 'C', 'POSIX', or begins with 'en_US' the unit system is set to imperial. The default if no system has been selected is metric.</p> <h2>RETURN VALUES</h2>
<p>The <b>gpsd</b> clients return simple success or failure codes:</p>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gegps/">gegps</a></b>(1), <b><a href="/docs/linux/man/1-gpsctl/">gpsctl</a></b>(1), <b>gpsdebuginfo</b>(1), <b><a href="/docs/linux/man/1-gpsprof/">gpsprof</a></b>(1), <b><a href="/docs/linux/man/1-gpsfake/">gpsfake</a></b>(1), <b><a href="/docs/linux/man/1-gpscat/">gpscat</a></b>(1), <b><a href="/docs/linux/man/1-gpspipe/">gpspipe</a></b>(1), <b><a href="/docs/linux/man/1-xgps/">xgps</a></b>(1). <b><a href="/docs/linux/man/1-xgpsspeed/">xgpsspeed</a></b>(1)</p>
<p><b><a href="/docs/linux/man/3-libgps/">libgps</a></b>(3), <b><a href="/docs/linux/man/3-libgpsmm/">libgpsmm</a></b>(3)</p>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2013 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p>
