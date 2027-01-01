---
title: "gpscsv(1)"
name: "gpscsv"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpscsv/"
description: "gpscsv – dump the JSON output from gpsd as CSV"
---

<p>gpscsv – dump the JSON output from gpsd as CSV</p> <h2>SYNOPSIS</h2>
<p>gpscsv [OPTIONS] [host[:port[:device]]]</p><p>gpscsv -h</p><p>gpscsv -V</p><h2>DESCRIPTION</h2>
<p><b>gpscsv</b> is a simple Python program for reading <b>gpsd</b> JSON data streams and outputting them in Comma Separated Values (CSV) format. It takes input from a specified <b>gpsd</b> and reports to standard output. The program runs until the <b>gpsd</b> dies, &quot;<b>-n COUNT</b>&quot; messages are processed, &quot;<b>-x SECONDS</b>&quot; have passed, or it is interrupted by ^C or other means.</p>
<p><b>gpscsv</b> can only collect data that your <b>gpsd</b> is already sending. Use <b>gpspipe</b> to see what JSON message classes it is sending.</p>
<p>One good use of <b>gpscsv</b> is to create CSV files for use with the gnuplot program.</p>
<p><b>gpscsv</b> does not need root, but will run fine as root.</p> <h2>OPTIONS</h2>
<p>The program accepts the following options:</p>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>Show help information and exit.</p>
<p><b>-c MCLASS</b>, <b>--class MCLASS</b></p>
<p>Select the JSON class messages of type MCLASS. Overrides the default class of TPV. See the CLASSES section below for more information.</p>
<p><b>--cvt-isotime</b></p>
<p>Convert fields named &quot;time&quot; from ISO time to UNIX time.</p>
<p><b>-D LVL</b>, <b>--debug LVL</b></p>
<p>Set debug level to LVL. Default 0. Higher arguments than 0 produce more debug output.</p>
<p><b>--device DEVICE</b></p>
<p>The DEVICE on the <b>gpsd</b> to connect to. Defaults to all.</p>
<p><b>-f FIELDS</b>, <b>-fields FIELDS</b></p>
<p>The FIELDS from the JSON message to dump to the output. Set FIELD to empty ('') for all initially seen fields. Default varies by CLASS.</p>
<p><b>--file FILE</b></p>
<p>Read JSON from FILE instead of from <b>gpsd</b>.</p>
<p><b>--header HEADER</b></p>
<p>Set header style to HEADER. 0 for no header, 1 output fields as header, 2 send fields as a comment ('#'). Defaults to 1.</p>
<p><b>--host HOST</b></p>
<p>Connect to the <b>gpsd</b> on HOST. Defaults to localhost.</p>
<p><b>-n COUNT</b>, <b>--count COUNT</b></p>
<p>Exit after outputting COUNT records. Set COUNT to 0 to disable. Default is 0</p>
<p><b>--port PORT</b></p>
<p>Use PORT to connect to <b>gpsd</b>. Defaults to 2947.</p>
<p><b>--separator SEPARATOR</b></p>
<p>Use SEPARATOR as the field separator. Default separator is a comma (',').</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Show <b>gpscsv</b> version, and exit.</p>
<p><b>-x SECONDS</b>, <b>--seconds SECONDS</b></p>
<p>Exit after SECONDS number of seconds have passed. Set SECONDS to 0 to disable. Default is 0</p>
<p>All the above individual options may be specified multiple times, but t only the last one off each will be used.</p> <h2>CLASSES</h2>
<p>Some of the <b>gpsd</b> JSON message classes include sub-classes. <b>gpscsv</b> allows direct access to them using a meta-class (MCLASS).</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>MCLASS</b></td> <td style="vertical-align: top;"><b>Class</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">ALMANAC</td> <td style="vertical-align: top;">SUBFRAME</td> <td style="vertical-align: top;">ALMANAC from SUBFRAME JSON</td> </tr> <tr> <td style="vertical-align: top;">HEALTH</td> <td style="vertical-align: top;">SUBFRAME</td> <td style="vertical-align: top;">HEALTH from SUBFRAME JSON</td> </tr> <tr> <td style="vertical-align: top;">HEALTH2</td> <td style="vertical-align: top;">SUBFRAME</td> <td style="vertical-align: top;">HEALTH2 from SUBFRAME JSON</td> </tr> <tr> <td style="vertical-align: top;">IONO</td> <td style="vertical-align: top;">SUBFRAME</td> <td style="vertical-align: top;">IONO from SUBFRAME JSON</td> </tr> <tr> <td style="vertical-align: top;">NMCT</td> <td style="vertical-align: top;">SUBFRAME</td> <td style="vertical-align: top;">NMCT from SUBFRAME JSON</td> </tr> <tr> <td style="vertical-align: top;">SUBFRAME1</td> <td style="vertical-align: top;">SUBFRAME</td> <td style="vertical-align: top;">SUBFRAME1 (Ephemeris 1) from SUBFRAME JSON</td> </tr> <tr> <td style="vertical-align: top;">SUBFRAME2</td> <td style="vertical-align: top;">SUBFRAME</td> <td style="vertical-align: top;">SUBFRAME2 (Ephemeris 2) from SUBFRAME JSON</td> </tr> <tr> <td style="vertical-align: top;">SUBFRAME3</td> <td style="vertical-align: top;">SUBFRAME</td> <td style="vertical-align: top;">SUBFRAME3 (Ephemeris 3) from SUBFRAME JSON</td> </tr> <tr> <td style="vertical-align: top;">SAT</td> <td style="vertical-align: top;">SKY</td> <td style="vertical-align: top;">Individual satellites from SKY</td> </tr> <tr> <td style="vertical-align: top;">SKY</td> <td style="vertical-align: top;">SKY</td> <td style="vertical-align: top;">The basic parts of SKY JSON</td> </tr> <tr> <td style="vertical-align: top;">TPV</td> <td style="vertical-align: top;">TPV</td> <td style="vertical-align: top;">The basic parts of TPV JSON</td> </tr>
</table>
 <h2>ARGUMENTS</h2>
<p>By default, clients collect data from the local <b>gpsd</b> daemon running on localhost, using the default GPSD port 2947. The optional argument to any client may override this behavior: <b>[server[:port[:device]]]</b></p>
<p>For further explanation, and examples, see the <b>ARGUMENTS</b> section in the <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1) man page</p> <h2>EXAMPLES</h2>
<p>Some basic standalone examples:</p>
<p>Grab three cycles of TPV data:</p>
 <pre>$ gpscsv -c TPV -n 3
time,lat,lon,altHAE
2021-07-28T22:38:37.000Z,44.0688638,-121.3140643,1108.223
2021-07-26T22:38:37.000Z,44.068863833,-121.314064333,1108.3
2021-07-28T22:38:38.000Z,44.0688637,-121.314065,1108.363</pre> <p>Grab one set of satellite data:</p>
 <pre>$ gpscsv -c SAT -n 1
time,gnssid,svid,PRN,az,el,ss,used,health
2021-07-28T22:37:46.000Z,0,8,8,311.0,28.0,33.0,True,1
2021-07-28T22:37:46.000Z,0,10,10,290.0,74.0,50.0,True,1
2021-07-28T22:37:46.000Z,0,15,15,45.0,18.0,31.0,False,1
2021-07-28T22:37:46.000Z,0,16,16,244.0,7.0,23.0,True,1
2021-07-28T22:37:46.000Z,0,18,18,109.0,43.0,37.0,True,1
2021-07-28T22:37:46.000Z,0,23,23,49.0,62.0,38.0,True,1
2021-07-28T22:37:46.000Z,0,24,24,87.0,16.0,28.0,True,1
2021-07-28T22:37:46.000Z,0,27,27,280.0,52.0,42.0,True,1
2021-07-28T22:37:46.000Z,0,32,32,188.0,32.0,42.0,True,1
2021-07-28T22:37:46.000Z,5,3,195,305.0,6.0,13.0,False,1
2021-07-28T22:37:46.000Z,6,2,66,38.0,8.0,21.0,False,1
2021-07-28T22:37:46.000Z,6,3,67,34.0,60.0,32.0,True,1
2021-07-28T22:37:46.000Z,6,4,68,226.0,63.0,34.0,True,1
2021-07-28T22:37:46.000Z,6,5,69,220.0,12.0,32.0,True,1
2021-07-28T22:37:46.000Z,6,11,75,-999,4.0,0.0,False,2
2021-07-28T22:37:46.000Z,6,12,76,47.0,0.0,0.0,False,1
2021-07-28T22:37:46.000Z,6,17,81,142.0,8.0,31.0,True,1
2021-07-28T22:37:46.000Z,6,18,82,138.0,57.0,40.0,True,1
2021-07-28T22:37:46.000Z,6,19,83,333.0,70.0,29.0,True,1
2021-07-28T22:37:46.000Z,6,20,84,323.0,10.0,0.0,False,1</pre> <h3>Plot Examples</h3>
<p>Some plot examples, do them in exact order shown:</p>
<p>Grab 100 samples of time,lat,lon,altHAE:</p>
 <pre>  $ gpscsv -n 100 --cvt-isotime  &gt; tpv.dat</pre> <p>Grab 100 samples of time,epx,epy,epv,eph,sep</p>
 <pre>  $ gpscsv -n 100 --cvt-isotime -f time,epx,epy,epv,eph,sep &gt; ep.dat</pre> <p>Grab 100 samples of time,xdop,ydop,vdop,tdop,hdop,gdop,pdop</p>
 <pre>  $ gpscsv -n 100 --cvt-isotime -c SKY  &gt; sky.dat</pre> <p>Grab 100 samples of time,nSat,uSat</p>
 <pre>  $ gpscsv -n 100 --cvt-isotime -c SKY -f time,nSat,uSat  &gt; sat.dat</pre> <h3>Viewing CSV data with gnuplot</h3>
<p>Start gnuplot in interactive mode:</p>
 <pre>  $ gnuplot</pre> <p>Some gnuplot housekeeping:</p>
 <pre>  # this are csv files
  gnuplot&gt; set datafile separator ','
  # use the first line as title
  gnuplot&gt; set key autotitle columnhead
  # X axis is UNIT time in seconds.
  gnuplot&gt; set xdata time
  gnuplot&gt; set timefmt &quot;%s&quot;</pre> <p>Now to plot time vs latitude, using <b>tpv.dat</b> from above:</p>
 <pre>  gnuplot&gt; plot 'tpv.dat' using 1:2</pre> <p>Then to plot longitude and altHAE, in separate plots:</p>
 <pre>  gnuplot&gt; plot 'tpv.dat' using 1:3
  gnuplot&gt; plot 'tpv.dat' using 1:4</pre> <p>Put both latitude and longitude on one plot:</p>
 <pre>  gnuplot&gt; set y2tics
  gnuplot&gt; plot 'tpv.dat' using 1:2, '' using 1:3 axes x1y2</pre> <p>Plot epx, epy, epv, eph, and sep in one plot, using <b>ep.dat</b> from above:</p>
 <pre>  gnuplot&gt; plot 'ep.dat' using 1:2, '' using 1:3, \
           '' using 1:4, '' using 1:5, '' using 1:6</pre> <p>Plot all the DOPs on one plot, from <b>sky.dat</b> above:</p>
 <pre>  gnuplot&gt; plot 'sky.dat' using 1:2, '' using 1:3, '' using 1:4, \
           '' using 1:5, '' using 1:6, '' using 1:7, '' using 1:8</pre> <p>Plot nSat and uSat together:</p>
 <pre>  gnuplot&gt; plot 'sat.dat' using 1:2, '' using 1:3</pre> <p>Lat/lon scatter plot:</p>
 <pre>  # x is no longer time
  gnuplot&gt; set xdata
  gnuplot&gt; plot 'tpv.dat' using 3:2 title 'fix'</pre> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpspipe/">gpspipe</a></b>(1), <b><a href="/docs/linux/man/5-gpsd_json/">gpsd_json</a></b>(5), <b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a></b>(1)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2020 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Gary E. Miller</p>
