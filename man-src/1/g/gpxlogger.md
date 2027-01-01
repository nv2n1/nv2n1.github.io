---

title: "gpxlogger(1)"
name: "gpxlogger"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpxlogger/"
description: "gpxlogger – Tool to connect to gpsd and generate a GPX file"
---

<p>gpxlogger – Tool to connect to gpsd and generate a GPX file</p> <h2>SYNOPSIS</h2>
<p>gpxlogger [OPTIONS] [server[:port[:device]]]</p><p>gpxlogger -h</p><p>gpxlogger -V</p><h2>DESCRIPTION</h2>
<p><b>gpslogger</b> program collects fixes from <b>gpsd</b> and logs them to standard output in GPX format, an XML profile for track logging. It does not need to run as root, but can run as root.</p>
<p>The output may be composed of multiple tracks. A new track is created if there’s no fix written for an interval specified by the <b>-i</b> or <b>--interval</b> option and defaulting to 5 seconds.</p>
<p><b>gpxlogger</b> can use any of the export methods that <b>gpsd</b> supports. For a list of these methods, use the <b>-l</b> or <b>--exports</b> option. To force a method, give the <b>-e</b>, <b>--export</b> option folloed by one of the colon-terminated method names from the <b>-l</b>, <b>--exports</b> table.</p> <h2>OPTIONS</h2>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>Print a summary of options and then exit.</p>
<p><b>-d</b>, <b>--daemonize</b></p>
<p>Run as a daemon in background. It requires the <b>-f, --output</b> option, which directs output to a specified logfile.</p>
<p><b>-D LVL</b>, <b>--debug LVL</b></p>
<p>Sets the debug level, it is primarily for troubleshooting. It enables various progress messages to standard error.</p>
<p><b>-e METHOD</b>, <b>--export METHOD</b></p>
<p>If D-Bus support is available on the host, GPSD is configured to use it, and <b>-e dbus</b>, or <b>--export dbus</b> is specified, this program listens to DBUS broadcasts from <b>gpsd</b> via org.gpsd.fix.</p><p>With <b>-e sockets</b>, or if sockets is the method defaulted to, you may give a [server[:port[:device]]] specification as arguments. See the <b>ARGUMENTS</b> section below for more details.</p>
<p>With <b>-e shm, --export shm</b> this program will listen to the local <b>gpsd</b> using shared memory.</p> <p><b>-f OUTFILE</b>, <b>--output OUTFILE</b></p>
<p>Output the GPX logg to file file OUTFILE, instead of to stdout.. You may use <a href="/docs/linux/man/3-strftime/">strftime</a>(3) options int OUTFILE.</p>
<p><b>-F INFILE</b>, <b>--filein INFILE</b></p>
<p>Read <b>gpsd</b> JSON from file INFILE, instead of from a <b>gpsd</b> daemon.</p>
<p><b>-g</b>, <b>--garmin</b></p>
<p>Enable Garmin extensions to GPX format. This allows depth to also be logged in the gpx output. Not compatible with Google maps.</p>
<p><b>-i SECONDS</b>, <b>--interval SECONDS</b></p>
<p>A new track is created if there’s no fix written for an interval of SECONDS. Defaulting to 5 seconds.</p>
<p><b>-l</b>, <b>--exports</b></p>
<p>List all possible options for <b>-e, --export</b>.</p>
<p><b>-m MINMOVE</b>, <b>--minmove MINMOVE</b></p>
<p>Sets a minimum move distance in meters (it may include a fractional decimal part). Motions shorter than this will not be logged.</p>
<p><b>-r</b>, <b>--reconnect</b></p>
<p>Retry when GPSd loses the fix. Without <b>-r</b>, <b>gpxlogger</b> would quit in this case.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Dump the package version and exit.</p> <h2>ARGUMENTS</h2>
<p>By default, clients collect data from the local <b>gpsd</b> daemon running on localhost, using the default GPSD port 2947. The optional argument to any client may override this behavior: <b>[server[:port[:device]]]</b></p>
<p>For further explanation, and examples, see the <b>ARGUMENTS</b> section in the <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1) man page</p> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p>

<p><br/>
<b>Note</b></p><p>spxlogger sends error messages to the system log, not to <br/> stderr.</p>
 <h2>EXAMPLES</h2>
<p>To daemonize, and output the gpx log to a date stamped filename:</p>
<p>$ gpxlogger -d -f &quot;out-%c.gpx&quot;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gps/">gps</a></b>(1)</p>
<p><b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3)</p>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2013 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHORS</h2>
<p>Amaury Jacquot</p>
<p>Petter Reinholdtsen</p>
<p>Chris Kuethe</p>
