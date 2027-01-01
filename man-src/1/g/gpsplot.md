---
title: "gpsplot(1)"
name: "gpsplot"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpsplot/"
description: "gpsplot – tool to dynamically dump plot data from gpsd"
---

<p>gpsplot – tool to dynamically dump plot data from gpsd</p> <h2>SYNOPSIS</h2>
<p>gpsplot [OPTIONS] [server[:port[:device]]]</p><p>gpsplot -h</p><p>gpsplot -V</p><h2>DESCRIPTION</h2>
<p><b>gpsplot</b> is a tool to connect to <b>gpsd</b> and dynamically plot data to the users screen. Plot types include scatterplots and stripcharts.</p>
<p>Plotting requires the Python Matplotlib module, and its many dependencies be installed on the display host. If the display host is not the <b>gpsd</b> host, then Matplotlib is not required to be on the <b>gpsd</b> host.</p>
<p><b>gpslot</b> does not require root privileges, but can be run as root. Running under sudo will cause some loss of functionality. It can be run concurrently with other tools connecting to the local <b>gpsd</b> without causing problems.</p> <h2>OPTIONS</h2>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>Print a usage message and exit.</p>
<p><b>-b BACKEND</b>, <b>--backend BACKEND</b></p>
<p>Set the Matplotlib interactive backend to BACKEND.</p>
<p><b>-B</b>, <b>--backends</b></p>
<p>Print available Matplotlib interactive backends, then exit. The Matplotlib backends vary wildly in how fst they run and how good they look. Try them all to see for yourself.</p>
<p><b>-d LVL</b>, <b>--debug LVL</b></p>
<p>Set debug level to LVL.</p>
<p><b>--device DEVICE</b></p>
<p>The DEVICE on the <b>gpsd</b> to connect to. Defaults to all.</p>
<p><b>--exit</b></p>
<p>Exit after --count, --file, or --file completes.</p>
<p><b>--fields FIELDS</b></p>
<p>The code for the fields to plot. FIELDS is one of: llh (lat/lon/altHAE) or llm (lat/lon/altMSL).</p>
<p><b>--file FILE</b></p>
<p>Read JSON from FILE instead of from <b>gpsd</b>..</p>
<p><b>--host HOST</b></p>
<p>Connect to the <b>gpsd</b> on HOST (server). Defaults to localhost.</p>
<p><b>--image IMAGE.EXT</b></p>
<p>Save plot as IMAGE.EXT. EXT determines image type (.jpg, .png, etc.). Which EXT are supported is installation dependent.</p>
<p><b>-n COUNT</b>, <b>--count COUNT</b></p>
<p>Stop after COUNT plot messages. 0 to disable. Default 0',</p>
<p><b>--plottype PLOTTYPE</b></p>
<p>The type of plot to make. PLOTTYPE is one of 'scatterplot' or 'stripchart'.</p>
<p><b>-p PORT</b>, <b>--port PORT</b></p>
<p>Use PORT to connect to <b>gpsd</b>. Defaults to 2947.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print the program version and exit.</p>
<p><b>-x SECONDS</b>, <b>--seconds SECONDS</b></p>
<p>Stop after SECONDS. 0 to disable. Default 0',</p> <h2>ARGUMENTS</h2>
<p>By default, clients collect data from the local <b>gpsd</b> daemon running on localhost, using the default GPSD port 2947. The optional argument to any client may override this behavior: <b>[server[:port[:device]]]</b></p>
<p>For further explanation, and examples, see the <b>ARGUMENTS</b> section in the <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1) man page</p> <h2>ENVIRONMENT</h2>
<p>You can set the environment variable <b>MPLBACKEND</b> to your desired Matplotlib backend. This save you from using <b>-b BACKEND</b> every time you run <b>gpsplot</b>.</p> <h2>EXAMPLES</h2>
<p>Generate a scatterplot of Latitude, Longitude and the Altitude above Mean Sea Level (altMSL). Stop after 60 seconds:</p>
 <pre>gpsplot --seconds 60 --fields llm</pre> <p>Generate a scatterplot of Latitude, Longitude and the Height Above Ellipsoid (altHAE). Stop after 60 fixes:</p>
 <pre>gpsplot --count 60 --plottype stripchart</pre> <p>Use the <b>WXAgg</b> backend to repeat the last experiment to see if it is faster or looks better to you.</p>
 <pre>export MPLBACKEND=WX
gpsplot --count 60 --plottype stripchart</pre> <p>Generate a scatterplot locally of Latitude, Longitude and altMSL from a remote <b>gpsd</b> instance at host &quot;example.com&quot; and the remote device &quot;/dev/ttyS0&quot;. Collect 60 fixes, Stop, save the plot as &quot;save.jpg, and exit:</p>
 <pre>gpsplot --count 60 --exit --fields llm --image save.jpg example.com::/dev/ttyS0</pre> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b><a href="/docs/linux/man/1-gpsprof/">gpsprof</a></b>(1), <b><a href="/docs/linux/man/1-gpsfake/">gpsfake</a></b>(1).</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2020 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Gary E. Miller</p>
