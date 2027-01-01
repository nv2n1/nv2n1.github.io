---
title: "ntpdig(1)"
name: "ntpdig"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ntpdig/"
description: "ntpdig – standard Simple Network Time Protocol client program"
---

<p>ntpdig – standard Simple Network Time Protocol client program</p> <h2>SYNOPSIS</h2>
<pre><code>ntpdig
    [--help | -?] [-4 | -6] [-a keynum] [-p samples]
    [-c] [-d] [-D debug-level] [-g delay] [-j] [-k keyfile]
    [-l logfile] [-M steplimit] [-S] [-s]
    [--wait] [--no-wait] [--version] [address...]+</code></pre><h2>DESCRIPTION</h2>
<p>ntpdig can be used as an SNTP client to query an NTP or SNTP server and either display the time or set the local system’s time (given suitable privilege). It can be run as an interactive command or from a <i>cron</i> job. NTP (the Network Time Protocol) and SNTP (the Simple Network Time Protocol) are defined and described by RFC 5905.</p>
<p>The default is to write the estimated correct local date and time (i.e. not UTC) to the standard output in a format like:</p>
 <pre>2015-10-14 13:46:04.534916 (+0500) -0.000007 +/- 0.084075 localhost 127.0.0.1 s2 no-leap</pre> <p>where the (+0500) means that to get to UTC from the reported local time one must add 5 hours and 0 minutes, the -0.000007 indicates the local clock is 0.000007 seconds ahead of correct time (so 0.000007 seconds must be subtracted from the local clock to get it to be correct). Note that the number of decimals printed for this value will change based on the reported precision of the server. +/- 0.084075 is the reported <i>synchronization</i> <i>distance</i> (in seconds), which represents the maximum error due to all causes. If the server does not report valid data needed to calculate the synchronization distance, this will be reported as +/- ?.</p>
<p>If the <i>host</i> is different from the <i>IP</i>, both will be displayed. Otherwise, only the <i>IP</i> is displayed. Finally, the <i>stratum</i> of the host is reported and the leap indicator is decoded and displayed.</p>
<p>With the -j (JSON) option, the output format becomes a self-describing JSON record:</p>
 <pre>{&quot;time&quot;:&quot;2015-10-14T13:46:04.534916+0500&quot;,
         &quot;offset&quot;:-0.000007,&quot;precision&quot;:&quot;0.084075&quot;,
         &quot;host&quot;:&quot;localhost&quot;,ip:&quot;127.0.0.1&quot;,
         &quot;stratum&quot;:2,&quot;leap&quot;:&quot;noleap&quot;,&quot;adjusted&quot;:false}</pre> <p>In the JSON format, time is in ISO 8601 format; precision is the synch distance, with an unknown synch distance being reported as 0. Host and IP are always emitted even if duplicate. The &quot;adjusted&quot; boolean reports whether ntpdig determined it should have slewed or stepped the time. This may be shown as true even if time was not actually adjusted due to lack of clock-setting privileges.</p> <h2>OPTIONS</h2>
<p>-h, --help</p>
<p>Displays usage information and exits.</p>
<p>-4, --ipv4</p>
<p>Force IPv4 DNS name resolution. This option must not appear in combination with any of the following options: ipv6.</p><p>Force DNS resolution of the following host names on the command line to the IPv4 namespace.</p> <p>-6, --ipv6</p>
<p>Force IPv6 DNS name resolution. This option must not appear in combination with any of the following options: ipv4.</p><p>Force DNS resolution of the following host names on the command line to the IPv6 namespace.</p> <p>-a <i>auth-keynumber</i>, --authentication=<i>auth-keynumber</i></p>
<p><br/> Enable authentication with the key <i>auth-keynumber</i>. This option takes an integer number as its argument.</p><p>Enable authentication using the key specified in this option’s argument. The argument of this option is the <i>keyid</i>, a number specified in the <i>keyfile</i> as this key’s identifier. See the <i>keyfile</i> option (-k) for more details.</p> <p>-c <i>host-name</i>, --concurrent=<i>host-name</i></p>
<p>Concurrently query all IPs returned for host-name. This option may appear an unlimited number of times.</p><p>Requests from an NTP &quot;client&quot; to a &quot;server&quot; should never be sent more rapidly than one every 2 seconds. By default, any IPs returned as part of a DNS lookup are assumed to be for a single instance of ntpd, and therefore ntpdig will send queries to these IPs one after another, with a 2-second gap in between each query.</p>
<p>The -c or --concurrent flag says that any IPs returned for the DNS lookup of the supplied host-name are on different machines, so we can send concurrent queries. This is appropriate when using a server pool.</p> <p>-d, --debug-level</p>
<p>Increase debug verbosity level. This option may appear an unlimited number of times.</p>
<p>-D <i>number</i>, --set-debug-level=<i>number</i></p>
<p>Set the debug verbosity level. This option may appear an unlimited number of times. This option takes an integer number as its argument.</p>
<p>-g <i>milliseconds</i>, --gap=<i>milliseconds</i></p>
<p>The gap (in milliseconds) between time requests. This option takes an integer number as its argument. The default <i>milliseconds</i> for this option is 50.</p><p>Separate the queries we send out by the specified number of milliseconds. A larger <i>delay</i> reduces the query load on the time sources, at the cost of increasing the time to receive a valid response if the first source attempted is slow or unreachable.</p> <p>-j</p>
<p>Output to stdout in JSON, suppressing syslog messages.</p>
<p>-k <i>file-name</i>, --keyfile=<i>file-name</i></p>
<p>Look in this file for the key specified with -a.</p><p>This option specifies the keyfile. ntpdig will search for the key specified with -a keyno in this file. See <i>ntp.keys(5)</i> for more information.</p> <p>-l <i>file-name</i>, --logfile=<i>file-name</i></p>
<p>Log to specified logfile.</p><p>This option causes the client to write log messages to the specified <i>logfile</i>.</p> <p>-M <i>number</i>, --steplimit=<i>number</i></p>
<p>Adjustments less than <i>steplimit</i> milliseconds will be slewed. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being greater than or equal to 0,</p><p>If the time adjustment is less than <i>steplimit</i> milliseconds, slew the amount using <i>adjtime(2)</i>. Otherwise, step the correction using <i>clock_settime()</i> or local equivalent. The default value is 0, which means all adjustments will be stepped. This is a feature, as different situations demand different values.</p> <p>-p, --samples</p>
<p>The number of samples to take (default 1). The best one (chosen by, among other criteria, sync distance) is selected for display or use.</p>
<p>-S, --step</p>
<p>By default, ntpdig displays the clock offset but does not attempt to correct it. This option enables offset correction by stepping, that is, directly setting the clock to the corrected time. This typically requires ntpdig be invoked as the superuser (&quot;root&quot;).</p>
<p>-s, --slew</p>
<p>By default, ntpdig displays the clock offset but does not attempt to correct it. This option enables offset correction by slewing using adjtime(), which changes the rate of the clock for a period long enough to accomplish the required offset (phase) correction. This typically requires ntpdig be invoked as the superuser (&quot;root&quot;).</p>
<p>-t <i>seconds</i>, --timeout=<i>seconds</i></p>
<p>The number of seconds to wait for responses. This option takes an integer number as its argument. The default <i>seconds</i> for this option is: 5.</p><p>When waiting for a reply, ntpdig will wait the number of seconds specified before giving up. The default should be more than enough for a unicast response. If ntpdig is only waiting for a broadcast response a longer timeout is likely needed.</p> <p>--wait, --no-wait</p>
<p>Wait for pending replies (if not setting the time). The <i>no-wait</i> form will disable the option. This option is enabled by default.</p><p>If we are not setting the time, wait for all pending responses.</p> <p>--version</p>
<p>Output version of program and exit.</p> <h2>USAGE</h2>
<p>ntpdig ntpserver.somewhere</p>
<p>is the simplest use of this program and can be run as an unprivileged command to check the current time and error in the local clock.</p>
<p>ntpdig -S -s -M 128 ntpserver.somewhere</p>
<p>With suitable privilege, run as a command or from a <i><a href="/docs/linux/man/8-cron/">cron</a></i>(8) job, ntpdig -Ss -M 128 ntpserver.somewhere will request the time from the server, and if that server reports that it is synchronized then if the offset adjustment is less than 128 milliseconds the correction will be slewed, and if the correction is more than 128 milliseconds the correction will be stepped.</p>
<p>ntpdig -S ntpserver.somewhere</p>
<p>With suitable privilege, run as a command or from a <i><a href="/docs/linux/man/8-cron/">cron</a></i>(8) job, ntpdig -S ntpserver.somewhere will set (step) the local clock from a synchronized specified server, like the ntpdate utility from older NTP implementations.</p> <h2>COMPATIBILITY</h2>
<p>Not all options of the NTP classic sntp(1) utility have been retained; don’t expect -b, -K, -o, -r, -w, or -W to work. These have either been removed for security reasons or discarded as unnecessary in a modern environment.</p>
<p>This version does not log to syslog. Pipe standard output and standard error to <a href="/docs/linux/man/1-logger/">logger</a>(1) if you want this behavior.</p>
<p>The synchronization-distance formula used in this version is slightly different from that found in sntp(1), tracking the newer formula used in <a href="/docs/linux/man/8-ntpd/">ntpd</a>(8). Expect offset computations to match but synch-distances not to.</p> <h2>AUTHORS</h2>
<p>Johannes Maximilian Kuehn, Harlan Stenn, Dave Hart.</p> <h2>EXIT STATUS</h2>
<p>One of the following exit values will be returned:</p>
<p>0 (EXIT_SUCCESS)</p>
<p>Successful program execution.</p>
<p>1 (EXIT_FAILURE)</p>
<p>The operation failed or the command syntax was not valid.</p>
