---

title: "gpspipe(1)"
name: "gpspipe"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpspipe/"
description: "gpspipe – tool to connect to gpsd and retrieve sentences"
---

<p>gpspipe – tool to connect to gpsd and retrieve sentences</p> <h2>SYNOPSIS</h2>
<p>gpspipe [OPTIONS] [server[:port[:device]]]</p><p>gpspipe -h</p><p>gpspipe -V</p><h2>DESCRIPTION</h2>
<p><b>gpspipe</b> is a tool to connect to <b>gpsd</b> and output the received sentences to stdout. This makes the program useful as a pipe from <b>gpsd</b> to another program or file.</p>
<p><b>gpspipe</b> does not require root privileges, and can be run concurrently with other tools connecting to the local <b>gpsd</b> without causing problems.</p>
<p>The output will consist of one or both of the raw NMEA or native <b>gpsd</b> sentences. Each line can be optionally time stamped. There is also an option to exit gracefully after a given count of packets.</p>
<p><b>gpspipe</b> may be run as a daemon, but requires the <b>-o, --output</b> flag for writing the output to a file.</p> <h2>OPTIONS</h2>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>Print a usage message and exit.</p>
<p><b>-2</b>, <b>--split24</b></p>
<p><b>-2</b> sets the split24 flag on AIS reports.</p>
<p><b>-B</b>, <b>--nobuffer</b></p>
<p>Do not buffer the output.</p>
<p><b>-d</b>, <b>--daemonize</b></p>
<p>Run as a daemon.</p>
<p><b>-D LVL</b>, <b>--debug LVL</b></p>
<p>Set debug level to LVL.</p>
<p><b>-l</b>, <b>--sleep</b></p>
<p>Sleep for ten seconds before attempting to connect to <b>gpsd</b>. This is very useful when running as a daemon, giving <b>gpsd</b> time to start before attempting a connection.</p>
<p><b>-n COUNT</b>, <b>--count COUNT</b></p>
<p>Exit after COUNT messages are output.</p>
<p><b>-o FILE</b>, <b>--output FILE</b></p>
<p>Cause the collected data to be written to the specified file. Use of this option is mandatory if <b>gpspipe</b> is run as a daemon.</p>
<p><b>-p</b>, <b>--profile</b></p>
<p>Dump profiling information in JSON.</p>
<p><b>-P</b>, <b>--pps</b></p>
<p>Enables dumping of PPS drift JSON in NMEA and raw modes.</p>
<p><b>-r</b>, <b>--nmea</b></p>
<p>Cause NMEA sentences to be output. This may be NMEA, pseudo NMEA built from binary data, or some combination of both.</p>
<p><b>-R</b>, <b>--raw</b></p>
<p>Causes super-raw (gps binary) data to be output. This will forward exactly what the device sent.</p>
<p><b>-s DEV</b>, <b>--serial DEV</b></p>
<p>Cause the collected data to be written to the specified serial device (DEV) with settings 4800 8N1. Thus <b>gpspipe</b> can be used with <b>-s, --serial</b> and <b>-r, --nmea</b> options to emulate a serial port hardwired to a GPS that <b>gpsd</b> is managing.</p>
<p><b>-S</b>, <b>--scaled</b></p>
<p>Set the scaled flag. This is for AIS and SUBFRAME data only. Scaled data will be output in the JSON, instead of raw data in the JSON.</p>
<p><b>-t</b>, <b>--timestamp</b></p>
<p>Add a UTC timestamp to each sentence output.</p>
<p><b>-T FMT</b>, <b>--timefmt FMT</b></p>
<p>Set the format of the timestamp. See <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) for the available placeholders. Setting this option implies <b>-t</b> (<b>--timestamp</b>). Default setting is &quot;%F %T&quot;</p>
<p><b>-u</b>, <b>--usec</b></p>
<p>Use usec resolution time stamp, implies <b>-t</b> (<b>--timestamp</b>). Use twice (<b>-uu</b>) to output sec.usec.</p>
<p><b>-v</b>, <b>--spinner</b></p>
<p>Show a spinning activity indicator on stderr. This is useful if stdout is redirected into a file or a pipe. By default the spinner is advanced with every messages written; specifying <b>-v</b>, or <b>--spinner</b>, more than once will double the number of messages required to rotate the spinner.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print the program version and exit.</p>
<p><b>-w</b>, <b>--json</b></p>
<p>Cause native <b>gpsd</b> JSON sentences to be output.</p>
<p><b>-x SEC</b>, <b>--seconds SEC</b></p>
<p>Exit after delay of SEC seconds.</p>
<p><b>-Z</b>, <b>--zulu</b></p>
<p>Set the timestamp format iso8601: implies <b>-t</b>.</p>
<p>At least one of <b>-R</b>, <b>-r</b> or <b>-w</b> must be specified.</p>
<p>You must use <b>-o</b> if you use <b>-d</b>.</p> <h2>ARGUMENTS</h2>
<p>By default, clients collect data from the local <b>gpsd</b> daemon running on localhost, using the default GPSD port 2947. The optional argument to any client may override this behavior: <b>[server[:port[:device]]]</b></p>
<p>For further explanation, and examples, see the <b>ARGUMENTS</b> section in the <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1) man page</p> <h2>EXAMPLES</h2>
<p>When <b>gpsd</b> is running, this example will send one hundred raw NMEA sentences to standard output, then exit:</p>
 <pre>$ gpspipe -r -n 100</pre> <p>When <b>gpsd</b> is running, this example will wait at most 5 seconds for a TPV message, print it to stdout, then exit:</p>
 <pre>$ gpspipe -x 5 -w|sed -n '/TPV/{p;q}'</pre> <p>Use <b>gpspipe</b> and <b>socat</b> to serve NMEA from the local <b>gpsd</b> on tcp port 2948:</p>
 <pre>$ socat EXEC:'gpspipe -r' TCP-LISTEN:2948,reuseaddr,fork</pre> <p>The paranoid may wish to have <b>socat</b> run as user 'nobody' and only accept connections from the local network. Using the <b>-B</b> option to <b>gpspipe</b> will reduce latency and jitter The &quot;su=nobody&quot; means this must be run as root:</p>
 <pre># socat EXEC:'gpspipe -rB' \
   TCP-LISTEN:2948,reuseaddr,fork,su=nobody,range=192.168.0.0/24</pre> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1), <b><a href="/docs/linux/man/1-gpsfake/">gpsfake</a></b>(1), <b><a href="/docs/linux/man/1-socat/">socat</a></b>(1).</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2013 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Gary E. Miller</p>
