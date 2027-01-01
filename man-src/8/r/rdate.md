---
title: "rdate(8)"
name: "rdate"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rdate/"
description: "rdate – set the system's date from a remote host"
---

<p><b>rdate </b>- set the system's date from a remote host <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>rdate [-46acnpsuv] [-b sec] [-o port] [-t msec] host</code></pre><h2>DESCRIPTION</h2>
<p><b>rdate</b> displays and sets the local date and time from the <i>host</i> name or address given as the argument. The time source may be an RFC 868 TCP protocol server, which is usually implemented as a built-in service of <b>inetd</b>(8), or an RFC 5905 protocol SNTP/NTP server. By default, <b>rdate</b> uses the RFC 868 TCP protocol.</p>
<p>OpenRdate supports IPv4 and IPv6 protocols.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-4</b></b></dt> 
<dd>Force <b>rdate</b> to use IPv4 addresses only.</dd> 
<dt><b><b>-6</b></b></dt> 
<dd>Force <b>rdate</b> to use IPv6 addresses only.</dd> 
<dt><b><b>-a</b></b></dt> 
<dd>Use the <b>adjtime</b>(2) call to gradually skew the local time to the remote time rather than just hopping.</dd> 
<dt><b><b>-b</b> <i>sec</i></b></dt> 
<dd>Use adjtime if clock difference is at most <i>sec</i> seconds or hop if difference is greater. This is the same as including of removing the option <b>-a</b>, based on clock difference.</dd> 
<dt><b><b>-c</b></b></dt> 
<dd>Correct leap seconds. Sometimes required when synchronizing to an NTP server. When synchronizing using the RFC 868 protocol, use this option only if the server does not correctly account for leap seconds. You can determine if you need this parameter if you sync against an NTP server (with this parameter) or (recommended) check with a local radio controlled watch or phone service.</dd> 
<dt><b><b>-n</b></b></dt> 
<dd>Use SNTP (old RFC 2030, currently RFC 5905) instead of the RFC 868 time protocol. SNTP will always use UDP protocol and its default <i>port</i> is 123.</dd> 
<dt><b><b>-o</b> <i>port</i></b></dt> 
<dd>Use <i>port</i> '<i>port</i>' instead of <i>port</i> 37 (RFC 868) or 123 (SNTP, RFC 5905).</dd> 
<dt><b><b>-p</b></b></dt> 
<dd>Do not set, just print the remote time.</dd> 
<dt><b><b>-s</b></b></dt> 
<dd>Do not print the time.</dd> 
<dt><b><b>-u</b></b></dt> 
<dd>Use UDP instead of TCP as transport (for RFC 868 only; see <b>-n</b> option).</dd> 
<dt><b><b>-t</b> <i>msec</i></b></dt> 
<dd>Does not set time if it took more than <i>msec</i> milliseconds to fetch time from network.</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Verbose output. Always show the adjustment.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/var/log/wtmp</b></dt> 
<dd>Record of date resets and time changes.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To get the legal time in Germany, set the /etc/localtime symlink to /usr/share/zoneinfo/right/Europe/Berlin and issue the following command:</p>

<pre>    # rdate -ncv ptbtime1.ptb.de
</pre><p>The command of course assumes you have a working internet connection and DNS set up to connect to the server at Physikalisch-Technische Bundesanstalt in Braunschweig, Germany.</p><p>To gradually adjust time once an hour after the first &quot;step&quot; adjustment, put the following line into root's crontab:</p>

<pre>    58  *  *  *  *  rdate -ncav ptbtime1.ptb.de | logger -t NTP
</pre><p>To set the time through an ssh tunnel, use something like so:</p>
<pre>    ssh -f -L 10037:time.example.com:37 tyr.example.com sleep 10
    rdate -a -o 10037 localhost
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-date/">date</a></b>(1), <b>adjtime</b>(2), <b>inetd</b>(8), <b><a href="/docs/linux/man/8-ntpd/">ntpd</a></b>(8), <b><a href="/docs/linux/man/8-ntpdate/">ntpdate</a></b>(8), <b>timed</b>(8)</p> <h2>AUTHORS</h2>
<p>OpenRdate was originally developed by David Snyder and was based in <b>rdate</b>, created by Christos Zoulas in 1994 for OpenBSD Project. Over time, OpenRdate got several contributions from people.</p>
<p>This manual page was written by Christos Zoulas. It was changed by Anibal Monsalve Salazar for the Debian Project and updated by Joao Eriberto Mota Filho.</p>
