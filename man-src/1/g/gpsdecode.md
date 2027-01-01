---

title: "gpsdecode(1)"
name: "gpsdecode"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpsdecode/"
description: "gpsdecode – decode GPS, RTCM or AIS streams into a readable format"
---

<p>gpsdecode – decode GPS, RTCM or AIS streams into a readable format</p> <h2>SYNOPSIS</h2>
<p>gpsdecode [OPTIONS]</p><p>gpsdecode -h</p><p>gpsdecode -V</p><h2>DESCRIPTION</h2>
<p><b>gpsdecode</b> tool is a batch-mode decoder for NMEA and various binary packet formats associated with GPS, AIS, and differential-correction services. It produces a JSON dump on standard output from binary on standard input. The JSON is the same format documented by <b>gpsd</b>; this tool uses the same decoding logic as <b>gpsd</b>, but with a simpler interface intended for batch processing of data files.</p>
<p>All sensor-input formats known to the GPSD project can be decoded by this tool. These include: NMEA, AIVDM (the NMEA-derived sentence format used by AIS, the marine Automatic Identification System), RTCM2, and all supported GPS binary formats (notably including SiRF). See <b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8) for applicable standards and known limitations of the decoding logic.</p>
<p>You can use this tool with <b><a href="/docs/linux/man/1-nc/">nc</a></b>(1) to examine AIS feeds from AIS pooling services, RTCM feeds from RTCM receivers or NTRIP broadcasters.</p> <h2>OPTIONS</h2>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>Output a usage mssage, then exit.</p>
<p><b>-c</b>, <b>--json</b></p>
<p>Sets the AIS dump format to separate fields with an ASCII pipe symbol. Fields are dumped in the order they occur in the AIS packet. Numerics are not scaled (<b>-u</b> is forced). Strings are unpacked from six-bit to full ASCII</p>
<p><b>-d</b>, <b>--decode</b></p>
<p>Decode packets presented on standard input to standard output. This is the default behavior.</p>
<p><b>-D LVL</b>, <b>--debug LVL</b></p>
<p>Set the debug verbosity level to LVL. It is mainly of interest to for troubleshooting.</p>
<p><b>-e</b>, <b>--encode</b></p>
<p>Encode JSON on standard input to JSON on standard output. This option is only useful for regression-testing of the JSON dumping and parsing code.</p>
<p><b>-j</b>, <b>--json</b></p>
<p>Sets the output dump format to JSON (the default behavior).</p>
<p><b>-m</b>, <b>--minlength</b></p>
<p>Dump minimum lengths for each packet type in the input (ignoring comment packets). This is probably of interest only to GSD developers.</p>
<p><b>-n</b>, <b>--nmea</b></p>
<p>Dump the generated pseudo-NME0183.</p>
<p><b>-s</b>, <b>--split24</b></p>
<p>Report AIS Type 24 sentence halves separately rather than attempting to aggregate them.</p>
<p><b>-t TYPES</b>, <b>--types TYPES</b></p>
<p>A comma-separated list of numeric types. Packets with a numeric AIS, RTCM2, or RTCM3 type are passed through and output only if they match a type in the list. Packets of other kinds (in particular GPS packets) are passed through unconditionally.</p>
<p><b>-u</b>, <b>--unsscaled</b></p>
<p>Suppress scaling of AIS data to float quantities and text expansion of numeric codes. A dump with this option is lossless.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Dump textual packets to output as they are received on input, immediately preceding corresponding output.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print version number, then exit.</p> <h2>AIS DSV FORMAT</h2>
<p>With the <b>-c</b> or <b>--ais</b> option, dump lines are values of AIS payload fields, pipe-separated, in the order that they occur in the payload. Spans of fields expressing a date are emitted as an ISO8601 timestamp (look for colons and the trailing Z indicating Zulu/UTC time), and the 19-bit group of TDMA status fields found at the end of message types 1-4 are are dumped as a single unsigned integer (in hex preceded by &quot;0x&quot;). Unused regional-authority fields are also dumped (in hex preceded by &quot;0x&quot;). Variable-length binary fields are dumped as an integer bit length, followed by a colon, followed by a hex dump.</p> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>if the action was unknown or the write to the control socket failed,</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2013 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Eric S. Raymond</p>
