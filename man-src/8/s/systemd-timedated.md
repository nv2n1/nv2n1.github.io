---
title: "systemd-timedated(8)"
name: "systemd-timedated"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-timedated/"
description: "systemd-timedated.service, systemd-timedated – Time and date bus mechanism"
---

<p>systemd-timedated.service, systemd-timedated – Time and date bus mechanism</p> <h2>SYNOPSIS</h2>
<p>systemd-timedated.service</p><p>/usr/lib/systemd/systemd-timedated</p><h2>DESCRIPTION</h2>
<p>systemd-timedated.service is a system service that may be used as a mechanism to change the system clock and timezone, as well as to enable/disable network time synchronization. systemd-timedated is automatically activated on request and terminates itself when it is unused.</p>
<p>The tool <b><a href="/docs/linux/man/1-timedatectl/">timedatectl</a></b>(1) is a command line client to this service.</p>
<p>systemd-timedated currently offers access to the following four settings:</p>

<p>•The system time</p>

<p>•The system timezone</p>

<p>•A boolean controlling whether the system RTC is in local or UTC timezone</p>

<p>•Whether the time synchronization service is enabled/started or disabled/stopped, see next section.</p>
<p>See <b>org.freedesktop.timedate1</b>(5) and <b>org.freedesktop.LogControl1</b>(5) for information about the D-Bus API.</p> <h2>LIST OF NETWORK TIME SYNCHRONIZATION SERVICES</h2>
<p><b>systemd-timedated</b> will look for files with a &quot;.list&quot; extension in ntp-units.d/ directories. Each file is parsed as a list of unit names, one per line. Empty lines and lines with comments (&quot;#&quot;) are ignored. Files are read from /usr/lib/systemd/ntp-units.d/ and the corresponding directories under /etc/, /run/, /usr/local/lib/. Files in /etc/ override files with the same name in /run/, /usr/local/lib/, and /usr/lib/. Files in /run/ override files with the same name under /usr/. Packages should install their configuration files in /usr/lib/ (distribution packages) or /usr/local/lib/ (local installs).</p>
<p><b>Example 1. ntp-units.d/ entry for systemd-timesyncd</b></p>
 <pre># /usr/lib/systemd/ntp-units.d/80-systemd-timesync.list
systemd-timesyncd.service</pre> <p>If the environment variable <i>$SYSTEMD_TIMEDATED_NTP_SERVICES</i> is set, <b>systemd-timedated</b> will parse the contents of that variable as a colon-separated list of unit names. When set, this variable overrides the file-based list described above.</p>
<p><b>Example 2. An override that specifies that chronyd should be used if available</b></p>
 <pre>SYSTEMD_TIMEDATED_NTP_SERVICES=chronyd.service:systemd-timesyncd.service</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-timedatectl/">timedatectl</a></b>(1), <b><a href="/docs/linux/man/5-localtime/">localtime</a></b>(5), <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8), <b><a href="/docs/linux/man/8-systemd-timesyncd/">systemd-timesyncd</a></b>(8), <b>org.freedesktop.timedate1</b>(5)</p>
