---
title: "ms_readleapsecondfile(3)"
name: "ms_readleapsecondfile"
section: "3"
letter: "m"
url: "/docs/linux/man/3-ms_readleapsecondfile/"
description: "ms_readleapseconds – Read a leap second file into a global buffer"
---

<p>ms_readleapseconds – Read a leap second file into a global buffer</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
int  ms_readleapseconds ( char *envvarname );
int  ms_readleapsecondfile ( char *filename );</code></pre><h2>DESCRIPTION</h2>
<p>These functions read a leap seconds file and store a list of leap seconds in an internal, global list. The leap seconds are used to determine the proper end time of a record (and consquently a trace). The use of this facility causes the leap second indication in the fixed section data header to be ignored.</p>
<p>The <b>ms_readleapseconds</b> function takes and environment variable name that is expected to contain the name of a leap seconds file. The <b>ms_readleapsecondfile</b> function takes the name of a leap second file.</p>
 <h2>LEAP SECOND LIST FILE</h2>
<p>The leap second list file is expected to contain a list of leap second times and TAI-UTC difference values. The first column should be time stamps as seconds since the NTP epoch (Jan. 1 1900). The second column should be an integer number of seconds that specify the difference between TAI and UTC.</p>
<p>Usually the most recent version of this file is available here: https://www.ietf.org/timezones/data/leap-seconds.list</p>
 <h2>RETURN VALUES</h2>
<p><b>ms_readleapseconds</b> returns the number of leap seconds read on success, -1 on file read errors and -2 when the environment variable is not set.</p>
<p><b>ms_readleapsecondfile</b> returns the number leap seconds read on success and -1 on errors.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
