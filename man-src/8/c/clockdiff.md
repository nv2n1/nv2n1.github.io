---
title: "clockdiff(8)"
name: "clockdiff"
section: "8"
letter: "c"
url: "/docs/linux/man/8-clockdiff/"
description: "clockdiff – measure clock difference between hosts"
---

<p>clockdiff – measure clock difference between hosts</p> <h2>SYNOPSIS</h2>
<pre><code>clockdiff [-o] [-o1]
    [--time-format ctime iso] [-V]
    {destination}</code></pre><h2>DESCRIPTION</h2>
<p><b>clockdiff</b> Measures clock difference between us and <i>destination</i> with 1 msec resolution using ICMP TIMESTAMP [2] packets or, optionally, IP TIMESTAMP option [3] added to ICMP ECHO. [1]</p> <h2>OPTIONS</h2>
<p><b>-o</b></p>
<p>Use IP TIMESTAMP with ICMP ECHO instead of ICMP TIMESTAMP messages. It is useful with some destinations, which do not support ICMP TIMESTAMP (f.e. Solaris &lt;2.4).</p>
<p><b>-o1</b></p>
<p>Slightly different form of <b>-o</b>, namely it uses three-term IP TIMESTAMP with prespecified hop addresses instead of four term one. What flavor works better depends on target host. Particularly, <b>-o</b> is better for Linux.</p>
<p><b>-T</b>, <b>--time-format </b><b></b><i>ctime iso</i></p>
<p>Print time stamp in output either ISO-8601 format or classical ctime format. The ctime format is default. The ISO time stamp includes timezone, and is easier to parse.</p>
<p><b>-I</b></p>
<p>Alias of <b>--time-format </b><b></b><i>iso</i><b> </b> option and argument.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print help and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print version and exit.</p> <h2>WARNINGS</h2>
<p>• Some nodes (Cisco) use non-standard timestamps, which is allowed by RFC, but makes timestamps mostly useless.</p>

<p>• Some nodes generate messed timestamps (Solaris&gt;2.4), when run <b>xntpd</b>. Seems, its IP stack uses a corrupted clock source, which is synchronized to time-of-day clock periodically and jumps randomly making timestamps mostly useless. Good news is that you can use NTP in this case, which is even better.</p>

<p>• <b>clockdiff</b> shows difference in time modulo 24 days.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ping/">ping</a></b>(8), <b><a href="/docs/linux/man/8-arping/">arping</a></b>(8), <b><a href="/docs/linux/man/8-tracepath/">tracepath</a></b>(8).</p> <h2>REFERENCES</h2>
<p>[1] ICMP ECHO, RFC0792, page 14.</p>
<p>[2] ICMP TIMESTAMP, RFC0792, page 16.</p>
<p>[3] IP TIMESTAMP option, RFC0791, 3.1, page 16.</p> <h2>AUTHOR</h2>
<p><b>clockdiff</b> was compiled by Alexey Kuznetsov &lt;kuznet@ms2.inr.ac.ru&gt;. It was based on code borrowed from BSD <b>timed</b> daemon.</p> <h2>SECURITY</h2>
<p><b>clockdiff</b> requires CAP_NET_RAW and CAP_SYS_NICE capabilities to be executed. It is safe to be used as set-uid root.</p> <h2>AVAILABILITY</h2>
<p><b>clockdiff</b> is part of <i>iputils</i> package.</p>
