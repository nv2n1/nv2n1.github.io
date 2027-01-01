---
title: "gpsrinex(1)"
name: "gpsrinex"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpsrinex/"
description: "gpsrinex – Read data from gpsd, convert to RINEX, and save to a file."
---

<p>gpsrinex – Read data from gpsd, convert to RINEX, and save to a file.</p> <h2>SYNOPSIS</h2>
<p>gpsrinex [OPTIONS] [server[:port[:device]]]</p><p>gpsrinex -h</p><p>gpsrinex -V</p><h2>DESCRIPTION</h2>
<p><b>gpsrinex</b> is a tool to connect to <b>gpsd</b> and output the received raw measurements as a RINEX observation file. This is useful for sending raw measurements (pseudorange and carrierphase) from <b>gpsd</b> to a Precise Point Positioning (PPP) program or service.</p>
<p><b>gpsrinex</b> does not require root privileges, but may be run as root. Some of the examples in this file may not work when run under <b>sudo</b>. It can be run concurrently with other tools connecting to a local or remote <b>gpsd</b> without causing problems.</p>
<p><b>gpsrinex</b> needs the GNSS receiver to be sending raw measurements to <b>gpsd</b>. Only a few GNSS have this capability. In addition, the <b>gpsd</b> driver for that GNSS must support raw mode. Currently only the u-blox driver has this support. Only a few u-blox 8, 9, and 10, receivers implement the required UBX-RXM-RAWX message. The NEO-M8T is known to work, but requires configuration with <b>ubxtool</b>.</p>
<p>Before using <b>ubxtool</b> be sure to set the UBXOPTS environment variable with the correct protocol version for your u-blox receiver. If your protocol version is 32.00, you would do this:</p>
 <pre>export UBXOPTS=&quot;-P 32.00&quot;</pre> <p>RINEX has its own definitions and abbreviations. Be sure to consult their documentation. An observation file (.obs) contains data sets, called epochs, that contain the pseudorange and carrierphase for each satellite seen.</p>
<p><b>gpsrinex</b> by default will acquire 20 epochs spaced apart by 30 seconds. That will take 10 minutes to complete. Most users consider the 30 second interval to be optimal. Many PPP programs require at least 1 or 2 hours data, but no more than 24 or 48 hours of data. Most users consider 4 to 6 hours of data as a minimum for good accuracy. Additional hours will not yield much improvement.</p>
<p>The output will consist of one RINEX observation file that is ready to be read by your PPP program. The default filename will be in the form: <i>gpsrinexYYYYjjjHHMMSS.obs</i>. You can override this filename with the <b>-f</b> option.</p>
<p>Optionally a server, TCP/IP port number and remote device can be given. If omitted, <b>gpsrinex</b> connects to localhost on the default port (2947) and watches all devices opened by <b>gpsd</b>.</p> <h2>OPTIONS</h2>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>Print a usage message and exit.</p>
<p><b>-D LVL</b>, <b>-debug LVL</b></p>
<p>Set debug level to LVL.</p>
<p><b>-f OUTFILE</b>, <b>--fileout OUTFILE</b></p>
<p>save RINEX into FILE.</p>
<p><b>-F INFILE</b>, <b>--filein INFILE</b></p>
<p>Read GPS JSON from file, not from a live <i>gpsd</i>.</p>
<p><b>-g CODES</b>, <b>--gnss CODES</b></p>
<p>Only output a GNSS system if the RINEX code is in CODES. C = BeiDou, E = Galileo G = GPS, I = IRNSS, J = QZSS, R = GLONASS, S = SBAS.</p>
<p><b>-i SECS</b>, <b>--interval SECS</b></p>
<p>wait [interval] seconds between epochs. The interval can be specified to the millisecond. OPUS accepts intervals of 1, 2, 3, 5, 10, 15 or,30 seconds. OPUS then reduces the data to 30 second intervals. Default is 30.000.</p>
<p><b>-n COUNT</b>, <b>--count COUNT</b></p>
<p>Causes COUNT epochs to be output. OPUS requires a minimum af 15 minutes, and a maximum of 48 hours, of data.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>makes <b>gpsrinex</b> print its version and exit.</p>
<p>The following options set strings that are placed in the generated RINEX 3 obs file. They do not change how <b>gpsrinex</b> computes anything.</p>
<p><b>--agency AGENCY</b></p>
<p>The name of the agency creating the current file.</p>
<p><b>--ant_num NUMBER</b></p>
<p>The antenna serial number.</p>
<p><b>--ant_type TYPE</b></p>
<p>The antenna type.</p>
<p><b>--comment CMT</b></p>
<p>Free form comment.</p>
<p><b>--marker_name NAME</b></p>
<p>The marker name.</p>
<p><b>--marker_type TYPE</b></p>
<p>The marker type</p>
<p><b>--observer OBSERVER</b></p>
<p>The name of the observer (you).</p>
<p><b>--rec_num NUM</b></p>
<p>The receiver serial number.</p>
<p><b>--rec_type TYPE</b></p>
<p>The receiver type.</p>
<p><b>--rec_vers VERS</b></p>
<p>The receiver version.</p>
<p>The following options set floating point numbers that are placed in the generated RINEX obs file. They do not change how <b>gpsrinex</b> computes anything.</p>
<p><b>--ant_e EASTING</b></p>
<p>The antenna easting from marker in meters.</p>
<p><b>--ant_h HEIGHT</b></p>
<p>The antenna height from marker in meters.</p>
<p><b>--ant_n NORTHING</b></p>
<p>The antenna northing from marker in meters.</p> <h2>ARGUMENTS</h2>
<p>By default, clients collect data from the local <b>gpsd</b> daemon running on localhost, using the default GPSD port 2947. The optional argument to any client may override this behavior: <b>[server[:port[:device]]]</b></p>
<p>For further explanation, and examples, see the <b>ARGUMENTS</b> section in the <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1) man page</p> <h2>EXAMPLES</h2>
<p>Example 1:</p>
<p>Create a 4 hour .obs file. With a running <b>gpsd</b> accessible on the localhost do all of the following, in order. Order matters.</p>
<p>The raw measurement messages are long. Be sure your serial port speed is high enough:</p>
 <pre>gpsctl -s 115200</pre> <p>Disable all NMEA messages, and enable binary messages:</p>
 <pre>ubxtool -d NMEA
ubxtool -e BINARY</pre> <p>The NEO-M8N will only reliably output raw measurements when only the GPS and QZSS constellations are enabled. If your PPP service can use GLONASS, then enable that as well. Be sure to disable, before enable, so as not to momentarily have too many constellations selected. <b>ubxtool</b>, as recommended by u-blox, enables the QZSS constellation in tandem with GPS. Disable all constellations, except GPS (and QZSS):</p>
 <pre>ubxtool -d BEIDOU
ubxtool -d GALILEO
ubxtool -d GLONASS
ubxtool -d SBAS
ubxtool -e GPS</pre> <p>Verify the constellations enabled:</p>
 <pre>ubxtool -p CFG-GNSS</pre> <p>Enable the good stuff, the raw measurement messages:</p>
 <pre>ubxtool -e RAWX</pre> <p>Verify raw data messages are being sent:</p>
 <pre>ubxtool | fgrep RAWX</pre> <p>You should see this output:</p>
 <pre>UBX-RXM-RAWX:
UBX-RXM-RAWX:</pre> <p>Collect 4 hours of samples at 30 second intervals, save the RINEX observations in the file today.obs:</p>
 <pre>gpsrinex -i 30 -n 480 -f today.obs</pre> <p>Wait 4 hours. Enjoy a meal, or do some exercise. When <b>gpsrinex</b> finishes, upload the file today.obs to your favorite PPP service.</p>
<p>Example 2:</p>
<p>Collect raw measurement data from a remote <b>gpsd</b>. Then process it later with <b>gpsrinex</b> and <b>gpsprof</b>.</p>
<p>Ensure the receiver is configured properly, as shown in Example 1.</p>
<p>Grab 4 hours of raw live data from remote <b>gpsd</b> at 10.168.1.2:</p>
 <pre>gpspipe -x 14400 -R 10.168.1.2 &gt; 4h-raw.ubx</pre> <p>When gpspipe is complete, the file 4h-raw.ubx will contain 4 hours of raw UBX binary message. Convert that raw data in gpsd JSON with <b>gpsdecode</b>:</p>
 <pre>gpsdecode &lt; 4h-raw.ubx &gt; 4h-raw.json</pre> <p>The file 4h-raw.json will now contain the data encoded as gpsd JSON. Use <b>gpsrinex</b> to read that file and create a RINEX file:</p>
 <pre>gpsrinex -F 4h-raw.json</pre> <p>The RINEX file will be in the current directory with the file name like: gpsrinexYYYYjjjHHMMSS.obs. See strftime(1) for how the date formatting works</p>
<p>You can now use the JSON file to generate a polar plot of the used satellites:</p>
 <pre>gpsprof -f polarused -T jpeg -r &lt; 4h-raw.json &gt; 4h-raw.plot
gnuplot &lt; 4h-raw.plot &gt; 4h-raw.png</pre> <p>Use the image viewer of your choice to view your skyview in 4h-raw.png</p> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p>One service known to work with gbsrinex output is at: <i></i> &lt;https://webapp.geod.nrcan.gc.ca/geod/tools-outils/ppp.php&gt;</p>
<p>OPUS requires 2 frequency observation files. <i></i> &lt;https://www.ngs.noaa.gov/OPUS/&gt;</p>
<p>The curious can find the RINEX 3.04 format described here: <i></i> &lt;ftp://igs.org/pub/data/format/rinex304.pdf&gt;</p>
<p>RINEX 4.02 is here: <i></i> &lt;https://files.igs.org/pub/data/format/rinex_4.02.pdf&gt;</p>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1), <b><a href="/docs/linux/man/1-gpsprof/">gpsprof</a></b>(1), <b><a href="/docs/linux/man/1-gpsfake/">gpsfake</a></b>(1). <b>ubxtool</b>(1), <b><a href="/docs/linux/man/5-gpsd_json/">gpsd_json</a></b>(5), <b>strftime</b>(1)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Gary E. Miller</p>
