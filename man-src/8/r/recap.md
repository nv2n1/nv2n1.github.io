---
title: "recap(8)"
name: "recap"
section: "8"
letter: "r"
url: "/docs/linux/man/8-recap/"
description: "recap – dumps periodic information about running applications and resource usage"
---

<p>recap – dumps periodic information about running applications and resource usage</p> <h2>SYNOPSIS</h2>
<pre><code>recap [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>recap is a user-configurable script that can be run once, or run periodically out of cron or systemd.timers to dump information about running processes and resource usage. It's useful on servers that have periodic, mysterious performance anomalies for tracking down what may be going on at the time of any particular incident.</p>
<p>The values for which reports are generated and how many reports are stored can be overridden in <i>/etc/recap.conf</i>. The output files from the script are written to <i>BASEDIR</i>.</p>
<dl> 
<dt><b>-B, --backup</b></dt> 
<dd>This will perform a &quot;backup&quot;. It will copy the latest log files from the last execution to the &quot;backups&quot; directory inside BASEDIR. The files will be identified by a timestamp in the name.</dd> 
<dt><b>-S, --snapshot</b></dt> 
<dd>This will perform a &quot;snapshot&quot; report. It will generate a set of output files in the &quot;snapshot&quot; directory inside BASEDIR outside of the standard rotation. The files will be identified by a timestamp in the name.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print version and exit.</dd>
</dl> <h2>FILES</h2>
<pre>/etc/recap.conf
/etc/cron.d/recap
/usr/lib/systemd/system/recap.{service,timer} - Unit files for running recap periodically.
/usr/lib/systemd/system/recap-onboot.{service,timer} - Unit files for running recap on boot.
</pre> <h2>REPORTING BUGS</h2>
<p>Bugs and issues to be submitted via github &lt;https://github.com/rackerlabs/recap/issues&gt;.</p>
 <h2>AUTHOR</h2>
<p>The recap scripts are maintained by Rackspace, the list of contributors is available at https://github.com/rackerlabs/recap/blob/master/CHANGELOG.md#contributors.</p> <h2>SEE ALSO</h2>
<p><b>recap.conf</b>(5), <b>recaplog</b>(8), <b><a href="/docs/linux/man/5-crontab/">crontab</a></b>(5), <b><a href="/docs/linux/man/5-systemd-timer/">systemd.timer</a></b>(5)</p>
