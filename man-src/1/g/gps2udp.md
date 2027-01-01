---

title: "gps2udp(1)"
name: "gps2udp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gps2udp/"
description: "gps2udp – feed the take from gpsd to one or more aggregation sites"
---

<p>gps2udp – feed the take from gpsd to one or more aggregation sites</p> <h2>SYNOPSIS</h2>
<p>gps2udp [OPTIONS] [server[:port[:device]]]</p><p>gps2udp -h</p><p>gps2udp -V</p><h2>DESCRIPTION</h2>
<p><b>gps2udp</b> is a tool to connect to <b>gpsd</b> and output the received sentences to one or many UDP host:port destinations. This makes the program useful for feeding AIS information from <b>gpsd</b> to aishub, marinetraffic, shipfinder,...</p>
<p><b>gps2udp</b> does not require root privileges, but can run as root. It can be run concurrently with other tools connecting to the local <b>gpsd</b> without causing problems.</p>
<p>The output will consist of one or both of NMEA (<b>-n</b> option) or JSON (<b>-j</b> option) <b>gpsd</b> sentences. The output is sent to one or many destinations host through a UDP network socket (<b>-u HOST:PORT</b> options) .</p>
<p>Optionally a server, TCP/IP port number and remote device can be given. If omitted, <b>gps2udp</b> connects to localhost on the default port (2947) and watches all devices opened by <b>gpsd</b>.</p>
<p><b>gps2udp</b> may be run as a daemon (<b>-b</b> option).</p>
<p><b>gps2udp</b> is designed to run smoothly in background; it reconnects automatically to <b>gpsd</b> whenever it is restarted. For debugging purporses, there is an option to exit gracefully after a given count of packets (<b>-c</b> option).</p> <h2>OPTIONS</h2>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>-Print a usage message and exit.</p>
<p><b>-a</b>, <b>--ais</b></p>
<p>Send only AIS messages.</p>
<p><b>-b</b>, <b>--daemon</b></p>
<p>Causes <b>gps2udp</b> to run as a daemon.</p>
<p><b>-c COUNT</b>, <b>--count COUNT</b></p>
<p>Exit after COUNT sentences are sent.</p>
<p><b>-d LVL</b>, <b>--debug LVL</b></p>
<p>Set debug level to LVL. LVL = 0 prints nothing. LVL = 1 prints sent packet on stdout. LVL = 2 prints ignored packets.</p>
<p><b>-j</b>, <b>--json</b></p>
<p>Causes JSON sentences to be output.</p>
<p><b>-n</b>, <b>--nmea</b></p>
<p>Causes NMEA sentences to be output.</p>
<p><b>-t</b>, <b>--tpv</b></p>
<p>Only output TPV sentences. Implies --json.</p>
<p><b>-u HOST:PORT</b>, <b>--udp HOST:PORT</b></p>
<p>UDP destination for output sentences (up to five destinations).</p>
<p><b>-v</b>, <b>-V</b>, <b>--version</b></p>
<p>Prints the program version, then exit. -v is deprecated December 2020.</p> <h2>ARGUMENTS</h2>
<p>By default, clients collect data from the local <b>gpsd</b> daemon running on localhost, using the default GPSD port 2947. The optional argument to any client may override this behavior: <b>[server[:port[:device]]]</b></p>
<p>For further explanation, and examples, see the <b>ARGUMENTS</b> section in the <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1) man page</p> <h2>EXAMPLES</h2>
<p>With a running <b>gpsd</b> accessible on the network this will collect data from localhost:gpsd display them on stdout and send a copy to test aishub in NMEA format.</p>
 <pre>gps2udp -d 1 -n -u data.aishub.net:2222</pre> <p>This will collect data from a remote <b>gpsd</b> located on fridu.net host, will filter AIS messages and send them to 3 destinations (aishub, marinetraffic, shipfinder) in NMEA format, while running in background mode</p>
 <pre>gps2udp -a -n -b -u data.aishub.net:2222 -u 5.9.207.224:5321 \
   -u 109.200.19.151:4001 fridu.net:2947</pre> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2013 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Fulup Ar Foll</p>
