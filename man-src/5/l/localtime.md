---
title: "localtime(5)"
name: "localtime"
section: "5"
letter: "l"
url: "/docs/linux/man/5-localtime/"
description: "localtime – Local timezone configuration file"
---

<p>localtime – Local timezone configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/localtime -&gt; ../usr/share/zoneinfo/...</code></pre><h2>DESCRIPTION</h2>
<p>The /etc/localtime file configures the system-wide timezone of the local system that is used by applications for presentation to the user. It should be an absolute or relative symbolic link pointing to /usr/share/zoneinfo/, followed by a timezone identifier such as &quot;Europe/Berlin&quot; or &quot;Etc/UTC&quot;. The resulting link should lead to the corresponding binary <b><a href="/docs/linux/man/5-tzfile/">tzfile</a></b>(5) timezone data for the configured timezone.</p>
<p>Because the timezone identifier is extracted from the symlink target name of /etc/localtime, this file may not be a normal file or hardlink.</p>
<p>If /etc/localtime is missing, the default &quot;UTC&quot; timezone is used.</p>
<p>The timezone may be overridden for individual programs by using the <i>$TZ</i> environment variable. See <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</p>
<p>You may use <b><a href="/docs/linux/man/1-timedatectl/">timedatectl</a></b>(1) to change the settings of this file from the command line during runtime. Use <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1) to initialize the time zone on mounted (but not booted) system images.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-tzset/">tzset</a></b>(3), <b><a href="/docs/linux/man/3-localtime/">localtime</a></b>(3), <b><a href="/docs/linux/man/1-timedatectl/">timedatectl</a></b>(1), <b>systemd-timedated.service</b>(8), <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1)</p>
