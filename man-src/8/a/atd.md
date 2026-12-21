---
title: "atd(8)"
name: "atd"
section: "8"
letter: "a"
url: "/docs/linux/man/8-atd/"
description: "atd – run jobs queued for later execution"
---

<p>atd – run jobs queued for later execution</p> <h2>SYNOPSIS</h2>
<pre><code>atd [-l load_avg] [-b
    batch_interval] [-d] [-f] [-s]</code></pre><h2>DESCRIPTION</h2>
<p><b>atd</b> runs jobs queued by <b><a href="/docs/linux/man/1-at/">at</a></b>(1)<b>.</b></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b></dt> 
<dd>Specifies a limiting load factor, over which batch jobs should not be run, instead of the compile-time choice of 1.5. For an SMP system with <i>n</i> CPUs, you will probably want to set this higher than <i>n-1.</i></dd> 
<dt><b>-b</b></dt> 
<dd>Specify the minimum interval in seconds between the start of two batch jobs (60 default).</dd> 
<dt><b>-d</b></dt> 
<dd>Debug; print error messages to standard error instead of using <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3)<b>.</b> This option also implies <b>-f</b>.</dd> 
<dt><b>-f</b></dt> 
<dd>Run <b>atd</b> in the foreground.</dd> 
<dt><b>-s</b></dt> 
<dd>Process the at/batch queue only once. This is primarily of use for compatibility with old versions of <b>at</b>; <b>atd -s</b> is equivalent to the old <b>atrun</b> command.</dd>
</dl> <h2>WARNING</h2>
<p><b>atd</b> won't work if its spool directory is mounted via NFS even if <i>no_root_squash</i> is set.</p> <h2>FILES</h2>
<p><i>/var/spool/cron/atjobs</i> The directory for storing jobs; this should be mode 700, owner daemon.</p>
<p><i>/var/spool/cron/atspool</i> The directory for storing output; this should be mode 700, owner daemon.</p>
<p><i>/etc/at.allow</i>, <i>/etc/at.deny</i> determine who can use the <b>at</b> system.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-at/">at</a></b>(1), <b>at.deny</b>(5), <b>at.allow</b>(5), <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8), <b><a href="/docs/linux/man/1-crontab/">crontab</a></b>(1), <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3).</p> <h2>BUGS</h2>
<p>The functionality of <b>atd</b> should be merged into <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8)<b>.</b></p>
