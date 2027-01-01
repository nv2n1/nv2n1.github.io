---
title: "dnf4-needs-restarting(8)"
name: "dnf4-needs-restarting"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf4-needs-restarting/"
description: "dnf4-needs-restarting – DNF needs_restarting Plugin"
---

<p>dnf4-needs-restarting – DNF needs_restarting Plugin</p>
<p>Check for running processes that should be restarted.</p> <h2>SYNOPSIS</h2>
<pre><code>dnf needs-restarting [-u] [-r] [-s]</code></pre><h2>DESCRIPTION</h2>
<p><i>needs-restarting</i> looks through running processes and tries to detect those that use files from packages that have been updated after the given process started. Such processes are reported by this tool.</p>
<p>Note that in most cases a process should survive update of its binary and libraries it is using without requiring to be restarted for proper operation. There are however specific cases when this does not apply. Separately, processes often need to be restarted to reflect security updates.</p>
<p><b>Note:</b></p> <p>Needs-restarting will try to guess the boot time using three different methods:</p>
<dl> 
<dt><b><b>UnitsLoadStartTimestamp</b></b></dt> 
<dd>D-Bus property on <b>/org/freedesktop/systemd1</b>. Works unless the system was not booted with systemd, such as in (most) containers.</dd> 
<dt><b><b>st_mtime of /proc/1</b></b></dt> 
<dd>Reflects the time the first process was run after booting. This works for all known cases except machines without a RTC—they awake at the start of the epoch.</dd> 
<dt><b><b>/proc/uptime</b></b></dt> 
<dd>Seconds field of <b>/proc/uptime</b> subtracted from the current time. Works for machines without RTC if the current time is reasonably correct. Does not work on containers which share their kernel with the host—there, the host kernel uptime is returned.</dd>
</dl>
<p><b>Warning:</b></p> <p>Some systems are configured to read the RTC time in the local time zone. This mode cannot be fully supported. It will create various problems with time zone changes and daylight saving time adjustments. The RTC time is never updated, it relies on external facilities to maintain it. <b>If at</b> <b>all possible, use RTC in UTC by calling</b> <b>timedatectl set-local-rtc 0</b>. See <b>man timedatectl</b> for more information.</p><h2>OPTIONS</h2>
<p>All general DNF options are accepted, see <i>Options</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</p> <dl> 
<dt><b><b>-u, --useronly</b></b></dt> 
<dd>Only consider processes belonging to the running user.</dd> 
<dt><b><b>-r, --reboothint</b></b></dt> 
<dd>Only report whether a reboot is required (exit code 1) or not (exit code 0).</dd> 
<dt><b><b>-s, --services</b></b></dt> 
<dd>Only list the affected systemd services.</dd> 
<dt><b><b>--exclude-services</b></b></dt> 
<dd>Don’t list stale processes that correspond to a systemd service.</dd>
</dl><h2>CONFIGURATION</h2>
<p><b>/etc/dnf/plugins/needs-restarting.d/</b></p>
<p><b>/etc/dnf/plugins/needs-restarting.d/pkgname.conf</b></p>
<p>Packages can be added to <b>needs-restarting</b> via conf files in config directory. Config files need to have <b>.conf</b> extension or will be ignored.</p>
<p>More than one package is allowed in each file (one package per line) although it is advised to use one file for each package.</p>
<p>Example:</p> 
<pre>echo &quot;dwm&quot; &gt; /etc/dnf/plugins/needs-restarting.d/dwm.conf
</pre>
<h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>
