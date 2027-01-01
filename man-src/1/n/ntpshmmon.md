---
title: "ntpshmmon(1)"
name: "ntpshmmon"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ntpshmmon/"
description: "ntpshmmon – capture samples from gpsd or other ntpd refclock sources"
---

<p>ntpshmmon – capture samples from gpsd or other ntpd refclock sources</p> <h2>SYNOPSIS</h2>
<p>ntpshmmon [OPTIONS]</p><p>ntpshmmon -h</p><p>ntpshmmon -V</p><h2>DESCRIPTION</h2>
<p>This program monitors the shared-memory segments updated by gpsd 8 , and possibly other refclock sources, as a way of communicating with <b>ntpd</b>, the Network Time Protocol daemon. It reads these in exactly the way an <b>ntpd</b> instance does. It can be run concurrently with <b>ntpd</b> without interfering with <b>ntpd</b>'s normal operation.</p>
<p><b>ntpshmmon</b> requires root privileges to access the root only NTP0 and NTP1. Running as a normal user will only allow access to NTP2 and NTP3. cause loss of functionality.</p>
<p>This program runs forever, or until a termination option is matched, or until interrupted, generating sample reports to standard output. Each line consists of whitespace-separated textual fields.</p>
<p>Here is an example of the beginning of a report file:</p>
 <pre>ntpshmmon version 3.18
#      Name   Seen@                Clock                Real               L Pre
sample NTP2 1424926256.443030206 1424926256.115869233 1424926256.000000000 0  -1
sample NTP3 1424926256.443060517 1424926255.995430821 1424926256.000000000 0 -20
sample NTP3 1424926256.995747347 1424926256.995422728 1424926257.000000000 0 -20
sample NTP2 1424926257.112433572 1424926257.111936726 1424926257.000000000 0  -1
sample NTP3 1424926257.996221153 1424926257.995410232 1424926258.000000000 0 -20
sample NTP2 1424926258.107769409 1424926258.107451006 1424926258.000000000 0  -1
sample NTP3 1424926258.995647636 1424926258.995406476 1424926259.000000000 0 -20</pre> <p>The output always begins with a header line expressing the version of the output format; the version line begins with &quot;ntpshmmon version&quot; and is followed by a numeric version field.</p>
<p>The remainder of the file is either comments or sample lines. A comment line begins with a # and should be ignored by programs that interpret this format.</p>
<p>The fields of a sample line are as follows:</p>

<p>1.The keyword &quot;sample&quot;</p>

<p>2.The NTP unit from which it was collected.</p>

<p>3.Collection time of day, seconds.</p>

<p>4.Receiver time of day, seconds.</p>

<p>5.Clock time of day, seconds.</p>

<p>6.Leap-second notification status.</p>

<p>7.Source precision (log(2) of source jitter).</p>
<p>In these fields, &quot;clock time&quot; is the high-precision system clock time measured by the source and &quot;receiver time&quot; is from the receiver. Both times are in UTC. It is normal for the seconds part of receiver time to coincide with the seconds part of collection time and for the nanoseconds part of receiver time to be zero.</p>
<p>If the <b>-o</b> option is used, the &quot;Seen@&quot; column is replaced with the &quot;Offset&quot; column. The &quot;Offset&quot; is the difference between &quot;Clock&quot; and &quot;Real&quot; times.</p> <h2>OPTIONS</h2>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>Display program usage and exit.</p>
<p><b>-n COUNT</b>, <b>--count COUNT</b></p>
<p>Set maximum number of samples to collect to COUNT.</p>
<p><b>-o</b>, <b>--offset</b></p>
<p>Replace the &quot;Seen@&quot; column with the &quot;Offset&quot; column. The &quot;Offset&quot; is the difference between &quot;Clock&quot; and &quot;Real&quot; times.</p>
<p><b>-s</b>, <b>--rmshm</b></p>
<p>Remove all SHM segments used by GPSD. This option will normally only be of interest to GPSD developers.</p>
<p><b>-t SECONDS</b>, <b>--seconds SECONDS</b></p>
<p>Set maximum time to collect samples in seconds to SECONDS.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Enable verbose status messages.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display program version and exit.</p> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2013 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Eric S. Raymond</p>
