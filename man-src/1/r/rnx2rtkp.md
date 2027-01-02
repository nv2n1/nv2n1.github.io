---
title: "rnx2rtkp(1)"
name: "rnx2rtkp"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rnx2rtkp/"
description: "rnx2rtkp – read message log files and computer receiver positions"
---

<p>rnx2rtkp – read message log files and computer receiver positions</p> <h2>SYNOPSIS</h2>
<pre><code>rnx2rtkp [option ...] file file [...]</code></pre><h2>DESCRIPTION</h2>
<p>Read RINEX OBS/NAV/GNAV/HNAV/CLK, SP3, SBAS message log files and compute receiver (rover) positions and output position solutions. The first RINEX OBS file shall contain receiver (rover) observations. For the relative mode, the second RINEX OBS file shall contain reference (base station) receiver observations. At least one RINEX NAV/GNAV/HNAV file shall be included in input files. To use SP3 precise ephemeris, specify the path in the files. The extension of the SP3 file shall be .sp3 or .eph. All of the input file paths can include wild-cards (*). To avoid command line deployment of wild-cards, use &quot;...&quot; for paths with wild-cards. Command line options are as follows ([]:default). With -k option, the processing options are input from the configuration file. In this case, command line options precede options in the configuration file.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-?</dt> 
<dd>print help</dd> 
<dt>-k file</dt> 
<dd>input options from configuration file [off]</dd> 
<dt>-o file</dt> 
<dd>set output file [stdout]</dd> 
<dt>-ts ds ts</dt> 
<dd>start day/time (ds=y/m/d ts=h:m:s) [obs start time]</dd> 
<dt>-te de te</dt> 
<dd>end day/time (de=y/m/d te=h:m:s) [obs end time]</dd> 
<dt>-ti tint</dt> 
<dd>time interval (sec) [all]</dd> 
<dt>-p mode</dt> 
<dd>mode (0:single,1:dgps,2:kinematic,3:static,4:moving-base,5:fixed,6:ppp-kinematic,7:ppp-static) [2]</dd> 
<dt>-m mask</dt> 
<dd>elevation mask angle (deg) [15]</dd> 
<dt>-f freq</dt> 
<dd>number of frequencies for relative mode (1:L1,2:L1+L2,3:L1+L2+L5) [2]</dd> 
<dt>-v thres</dt> 
<dd>validation threshold for integer ambiguity (0.0:no AR) [3.0]</dd> 
<dt>-b</dt> 
<dd>backward solutions [off]</dd> 
<dt>-c</dt> 
<dd>forward/backward combined solutions [off]</dd> 
<dt>-i</dt> 
<dd>instantaneous integer ambiguity resolution [off]</dd> 
<dt>-h</dt> 
<dd>fix and hold for integer ambiguity resolution [off]</dd> 
<dt>-e</dt> 
<dd>output x/y/z-ecef position [latitude/longitude/height]</dd> 
<dt>-a</dt> 
<dd>output e/n/u-baseline [latitude/longitude/height]</dd> 
<dt>-n</dt> 
<dd>output NMEA-0183 GGA sentence [off]</dd> 
<dt>-g</dt> 
<dd>output latitude/longitude in the form of ddd mm ss.ss [ddd.ddd]</dd> 
<dt>-t</dt> 
<dd>output time in the form of yyyy/mm/dd hh:mm:ss.ss [sssss.ss]</dd> 
<dt>-u</dt> 
<dd>output time in utc [gpst]</dd> 
<dt>-d col</dt> 
<dd>number of decimals in time [3]</dd> 
<dt>-s sep</dt> 
<dd>field separator [' ']</dd> 
<dt>-r x y z</dt> 
<dd>reference (base) receiver ecef pos (m) [average of single pos]</dd> 
<dt>-l lat lon hgt</dt> 
<dd>reference (base) receiver latitude/longitude/height (deg/m)</dd> 
<dt>-y level</dt> 
<dd>output solution status (0:off,1:states,2:residuals) [0]</dd> 
<dt>-x level</dt> 
<dd>debug trace level (0:off) [0]</dd>
</dl> <h2>EXAMPLES</h2>
<p>Example 1. Kinematic Positioning, L1+L2, output Latitude/Longitude/Height to STDOUT.</p>
<p><b>rnx2rtkp 07590920.05o 30400920.05o 30400920.05n</b></p>
<p>Example 2. Single Point Positioning, El Mask=15deg, output NMEA GGA to file out.pos</p>
<p><b>rnx2rtkp -p 0 -m 15 -n -o out.pos 07590920.05o 30400920.05n</b></p>
<p>Example 3. Static Positioning, L1, time form yyyy/mm/dd hh:mm:ss, output X/Y/Z-ECEF positions</p>
<p><b>rnx2rtkp -p 3 -f 1 -t -e 07590920.05o 30400920.05o 30400920.05n</b></p>
<p>Example 4. Kinematic Positioning, Instantaneous AR, validation threshold=2, comma separator</p>
<p><b>rnx2rtkp -i -v 2 -s , 07590920.05o 30400920.05o 30400920.05n</b></p>
