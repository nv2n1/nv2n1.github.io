---

title: "gpsprof(1)"
name: "gpsprof"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpsprof/"
description: "gpsprof – profile a GPS and gpsd, plotting latency information"
---

<p>gpsprof – profile a GPS and gpsd, plotting latency information</p> <h2>SYNOPSIS</h2>
<p>gpsprof [OPTIONS] [server[:port[:device]]]</p><p>gpsprof -h</p><p>gpsprof -V</p><h2>DESCRIPTION</h2>
<p><b>gpsprof</b> performs accuracy, latency, skyview, and time drift profiling on a GPS. It emits to standard output a GNUPLOT program that draws one of several illustrative graphs. It can also be told to emit the raw profile data.</p>
<p>Information from the default spatial plot it provides can be useful for characterizing position accuracy of a GPS.</p>
<p><b>gpsprof</b> uses instrumentation built into gpsd. It can read data from a local or remote running gpsd. Or it can read data from a saved logfile.</p>
<p><b>gpsprof</b> is designed to be lightweight and use minimal host resources. No graphics subsystem needs to be installed on the host running <b>gpsprof</b>. Simply copy the resultant plot file to another host to be rendered with <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a>(1)</b>.</p>
<p><b>gpsprof</b> does not require root privileges, but it will run fine as root.</p> <h2>OPTIONS</h2>
<p>The <b>-f, --formatter</b> option sets the plot type. Currently the following plot types are defined:</p>
<p><b>space</b></p>
<p>Generate a scatterplot of fixes and plot probable error circles. This data is only meaningful if the GPS is held stationary while <b>gpsprof</b> is running. Various statistics about the fixes are listed at the bottom. This is the default plot type.</p>
<p><b>polar</b></p>
<p>Generate a heat map of reported satellite Signal to Noise Ratio (SNR) using polar coordinates. A colored dot is plotted for each satellite seen by the GPS. The color of dot corresponds to the SNR of the satellite. The dots are plotted by azimuth and elevation. North, azimuth 0 degrees, is at the top of the plot. Directly overhead, elevation of 90 degrees, is plotted at the center. Useful for analyzing the quality of the skyview as seen by the GPS.</p>
<p><b>polarunused</b></p>
<p>Similar to the polar plot, but only unused satellites are plotted. Useful for seeing which parts of the antenna skyview are obstructed, degraded, below the GPS elevation mask, or otherwise rejected.</p>
<p><b>polarused</b></p>
<p>Similar to the polar plot, but only satellites used to compute fixes are plotted. Useful for seeing which parts of the antenna skyview are being used in fixes.</p>
<p><b>time</b></p>
<p>Plot delta of system clock (NTP corrected time) against GPS time as reported in PPS messages. The X axis is sample time in seconds from the start of the plot. The Y axis is the system clock delta from GPS time.</p>
<p><b>instrumented</b></p>
<p>Plot instrumented profile. Plots various components of the total latency between the GPS’s fix time and when the client receives the fix.</p>
<p>For purposes of the description, below, start-of-reporting-cycle (SORC) is when a device’s reporting cycle begins. This time is detected by watching to see when data availability follows a long enough amount of quiet time that we can be sure we’ve seen the gap at the end of the sensor’s previous report-transmission cycle. Detecting this gap requires a device running at 9600bps or faster.</p>
<p>Similarly, EORC is end-of-reporting-cycle; when the daemon has seen the last sentence it needs in the reporting cycle and ready to ship a fix to the client.</p>
<p>The components of the instrumented plot are as follows:</p>
<p><b>Fix latency</b></p>
<p>Delta between GPS time and SORC.</p>
<p><b>RS232 time</b></p>
<p>RS232 transmission time for data shipped during the cycle (computed from character volume and baud rate).</p>
<p><b>Analysis time</b></p>
<p>EORC, minus SORC, minus RS232 time. The amount of real time the daemon spent on computation rather than I/O.</p>
<p><b>Reception time</b></p>
<p>Shipping time from the daemon to when it was received by <b>gpsprof</b>.</p>
<p>Because of RS232 buffering effects, the profiler sometimes generates reports of ridiculously high latencies right at the beginning of a session. The -m option lets you set a latency threshold, in multiples of the cycle time, above which reports are discarded.</p>
<p><b>uninstrumented</b></p>
<p>Plot total latency without instrumentation. Useful mainly as a check that the instrumentation is not producing significant distortion. The X axis is sample time in seconds from the start of the plot. The Y axis is latency in seconds. It only plots times for reports that contain fixes; staircase-like artifacts in the plot are created when elapsed time from reports without fixes is lumped in.</p>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>Print a usage message and exit.</p>
<p><b>-d FILE</b>, <b>--dumpfile FILE</b></p>
<p>Dump the plot data, without attached <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a>(1)</b> code, to a specified file for post-analysis.</p>
<p><b>-d LVL</b>, <b>--debug LVL</b></p>
<p>Sets debug level.</p>
<p><b>-l FILE</b>, <b>--logfile FILE</b></p>
<p>Dump the raw JSON reports collected from the device to the specified FILE.</p>
<p><b>-n SEC</b>, <b>--wait SEC</b></p>
<p>Sets the number of seconds to sample. The default is 100. Most GPS are configured to emit one fix per second, so 100 samples would then span 100 seconds.</p>
<p><b>-r</b>, <b>--redo</b></p>
<p>Replot from a JSON logfile (such as <b>-l, logfile</b> produces) on standard input. Both <b>-n, --wait</b> and <b>-l, --logfile</b> options are ignored when this one is selected.</p>
<p><b>-S STR</b>, <b>--subtitle STR</b></p>
<p>Sets a text string to be included in the plot as a subtitle. This will be below the title.</p>
<p><b>-t STR</b>, <b>--title STR</b></p>
<p>Sets a text string to be the plot title. This will replace the default title.</p>
<p><b>-T TERM</b>, <b>--terminal TERM</b></p>
<p>Specify the terminal type setting in the <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a>(1)</b> code. Typical usage is &quot;<b>-T png</b>&quot;, or &quot;<b>-T pngcairo</b>&quot; telling <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a>(1)</b> to write a PNG file. The default terminal is &quot;x11&quot;.</p><p>Different installations of <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a>(1)</b> will support different terminal types. Different terminal types may work better for you than other ones. &quot;<b>-T png</b>&quot; will generate PNG images. Use &quot;<b>-T jpeg</b>&quot; to generate JPEG images. &quot;<b>-T pngcairo</b>&quot; often works best, but is not supported by some distributions. The same terminal type may work very differently on different distributions.</p>
<p>To see which terminal types your copy of <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a>(1)</b> supports:</p>  <pre>gnuplot -e &quot;set terminal&quot;</pre> <h2>ARGUMENTS</h2>
<p>By default, clients collect data from the local <b>gpsd</b> daemon running on localhost, using the default GPSD port 2947. The optional argument to any client may override this behavior: <b>[server[:port[:device]]]</b></p>
<p>For further explanation, and examples, see the <b>ARGUMENTS</b> section in the <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1) man page</p> <h2>SIGNALS</h2>
<p>Sending SIGUSR1 to a running instance causes it to write a completion message to standard error and resume processing. The first number in the startup message is the process ID to signal.</p> <h2>EXAMPLES</h2>
<p>To display the graph, use <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a>(1)</b> . Thus, for example, to display the default spatial scatter plot on your x11 display, do this:</p>
 <pre>gpsprof | gnuplot -p</pre> <p>To generate an image file:</p>
 <pre>gpsprof -T png | gnuplot &gt; image.png</pre> <p>To generate a polar plot, and save the GPS data for further plots:</p>
 <pre>gpsprof -f polar -T jpeg -l polar.json | gnuplot &gt; polar.png</pre> <p>Then to make the matching polarused and polarunused plots and pngs from the just saved the GPS data:</p>
 <pre>gpsprof -f polarused -T jpeg -r &lt; polar.json &gt; polarused.plot
gnuplot &lt; polarused.plot &gt; polarused.png
gpsprof -f polarunused -T jpeg -r &lt; polar.json &gt; polarunused.plot
gnuplot &lt; polarunused.plot  &gt; polarunused.png</pre> <p>You can split the pieces up, so you do not need to run the entire chain at once. To allow tweaking settings without recollecting all the data. Like this:</p>
 <pre>gpspipe -w -x 3600 ::/dev/ttyS0 &gt; MY.raw
gpsdecode  &lt; MY.raw &gt; MY.json
gpsprof -r -T pngcairo -t &quot;MY Title&quot; &lt; MY.json &gt; MY.plt
gnuplot MY.plt &gt; MY.png
display MY.png</pre> <p>The <b>gpspipe</b> saves one hour of raw data from the local <b>gpsd</b> device /dev/ttyS0 into MY.raw. It will take one hour to complete.</p>
<p>The <b>gpsdecode</b> converts the raw data in MY.raw into a <b>gpsd</b> JSON file called MY.json.</p>
<p>The <b>gpsprof</b> reads MY.json and creates a <b>gnuplot</b> program in MY.plt.</p>
<p>The <b>gnuplot</b> executes the program in MY.plt and creates the image file MY.png.</p>
<p>The <b>display</b> program paints MY.png on your desktop.</p> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b><a href="/docs/linux/man/1-display/">display</a></b>(1), <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a></b>(1), <b><a href="/docs/linux/man/1-gpsctl/">gpsctl</a></b>(1), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1), <b><a href="/docs/linux/man/3-libgps/">libgps</a></b>(3), <b><a href="/docs/linux/man/3-libgpsmm/">libgpsmm</a></b>(3), <b><a href="/docs/linux/man/1-gpsprof/">gpsprof</a></b>(1), <b><a href="/docs/linux/man/1-gpsfake/">gpsfake</a></b>(1).</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2013 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Eric S. Raymond</p>
