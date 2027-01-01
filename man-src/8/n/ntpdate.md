---
title: "ntpdate(8)"
name: "ntpdate"
section: "8"
letter: "n"
url: "/docs/linux/man/8-ntpdate/"
description: "ntpdate – set the date and time via NTP"
---

<p>ntpdate – set the date and time via NTP</p> <h2>SYNOPSIS</h2>
<pre><code>ntpdate [-46bBdqsuv] [-a key] [-k keyfile] [-o version] [-t timeout] server [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>ntpdate</b> sets the local date and time by polling the Network Time Protocol (NTP) server(s) given as the <i>server</i> argument(s) to determine the correct time. It must be run as root on the local host (unless the option <b>-q</b> is used). A number of samples are obtained from each of the servers specified and a subset of the NTP clock filter and selection algorithms are applied to select the best of these. Note that the accuracy and reliability of ntpdate depends on the number of servers, the number of polls each time it is run and the interval between runs.</p>
<p>ntpdate can be run manually as necessary to set the host clock, or it can be run from the host startup script to set the clock at boot time. This is useful in some cases to set the clock initially before starting the NTP daemon ntpd. It is also possible to run ntpdate from a cron script. However, it is important to note that ntpdate with contrived cron scripts is no substitute for the NTP daemon, which uses sophisticated algorithms to maximize accuracy and reliability while minimizing resource use. Finally, since ntpdate does not discipline the host clock frequency as does ntpd, the accuracy using ntpdate is limited.</p>
<p>Time adjustments are made by ntpdate in one of two ways. If ntpdate determines the clock is in error more than 0.5 second it will simply step the time by calling the system settimeofday() routine. If the error is less than 0.5 seconds, it will slew the time by calling the system adjtime() routine. The latter technique is less disruptive and more accurate when the error is small, and works quite well when ntpdate is run by cron every hour or two.</p>
<p>ntpdate will, if the <b>-u</b> flag was not specified, decline to set the date if an NTP server daemon (e.g., ntpd) is running on the same host. When running ntpdate on a regular basis from cron as an alternative to running a daemon, doing so once every hour or two will result in precise enough timekeeping to avoid stepping the clock.</p>
<p>Note that in contexts where a host name is expected, a <b>-4</b> qualifier preceding the host name forces DNS resolution to the IPv4 namespace, while a <b>-6</b> qualifier forces DNS resolution to the IPv6 namespace.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-4</b></dt> 
<dd>Force DNS resolution of following host names on the command line to the IPv4 namespace.</dd> 
<dt><b>-6</b></dt> 
<dd>Force DNS resolution of following host names on the command line to the IPv6 namespace.</dd> 
<dt><b>-a</b><i> key</i></dt> 
<dd>Enable the authentication function and specify the key identifier to be used for authentication as the argument keyntpdate. The keys and key identifiers must match in both the client and server key files. The default is to disable the authentication function.</dd> 
<dt><b>-B</b></dt> 
<dd>Force the time to always be slewed using the adjtime() system call. This is the default.</dd> 
<dt><b>-b</b></dt> 
<dd>Force the time to be stepped using the settimeofday() system call, rather than slewed (default) using the adjtime() system call. This option should be used when called from a startup file at boot time.</dd> 
<dt><b>-d</b></dt> 
<dd>Enable the debugging mode, in which ntpdate will go through all the steps, but not adjust the local clock and using an unprivileged port. Information useful for general debugging will also be printed.</dd> 
<dt><b>-k</b><i> keyfile</i></dt> 
<dd>Specify the path for the authentication key file as the string keyfile. The default is /etc/ntpsec/ntp.keys. This file should be in the format described in ntpd.</dd> 
<dt><b>-o</b><i> version</i></dt> 
<dd>No longer supported. Used to be for specifying the NTP version on outgoing packets as integer in the range from 1 through 4. Now simply ignored with a warning message.</dd> 
<dt><b>-q</b></dt> 
<dd>Query only – don't set the clock.</dd> 
<dt><b>-s</b></dt> 
<dd>Divert logging output from the standard output (default) to the system syslog facility. This is designed primarily for convenience of cron scripts.</dd> 
<dt><b>-t</b><i> timeout</i></dt> 
<dd>Specify the maximum time waiting for a server response as the value timeout, in seconds and fraction. The value is rounded to a multiple of 0.2 seconds. The default is 1 second, a value suitable for polling across a LAN.</dd> 
<dt><b>-u</b></dt> 
<dd>Direct ntpdate to use an unprivileged port for outgoing packets. This is most useful when behind a firewall that blocks incoming traffic to privileged ports, and you want to synchronise with hosts beyond the firewall. Note that the -d option always uses unprivileged ports.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose. This option will cause ntpdate's version identification string to be logged.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p><b>ntpdate</b>'s exit status is zero if it found a server and updates the clock, and nonzero otherwise.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/ntp.keys</i></dt> 
<dd>- encryption keys used by ntpdate.</dd>
</dl> <h2>AUTHOR</h2>
<p>David L. Mills (mills@udel.edu) <br/> This man page was converted from HTML to roff by Fabrizio Polacco &lt;fpolacco@debian.org&gt;</p> <h2>SEE ALSO</h2>
<p><b>ntpdate-debian</b>(8)</p>
