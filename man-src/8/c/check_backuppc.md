---
title: "check_backuppc(8)"
name: "check_backuppc"
section: "8"
letter: "c"
url: "/docs/linux/man/8-check_backuppc/"
description: "check_backuppc – A Nagios plugin to monitor BackupPC"
---

<p>check_backuppc – A Nagios plugin to monitor BackupPC</p> <h2>SYNOPSIS</h2>
<pre><code>check_backuppc [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>check_backuppc</b> is a nagios plugin that reports on the status of BackupPC. By default, it monitors both archive and backup hosts for errors.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a, --archive-only</b></dt> 
<dd>Only check the status of archive hosts.</dd> 
<dt><b>-b, --backup-only</b></dt> 
<dd>Only check the status of non-archive hosts.</dd> 
<dt><b>-s, --status-only</b></dt> 
<dd>Only check the status of the backups, omit connection failures that are less than $Conf{FullPeriod} old.</dd> 
<dt><b>-H, --hostname hostname</b></dt> 
<dd>Only check the specified host. Uses hostnames that BackupPC is configured to use, can be specified multiple times.</dd> 
<dt><b>-x, --exclude hostname</b></dt> 
<dd>Do not check the specified host. Uses hostnames that BackupPC is configured to use, can be specified multiple times.</dd> 
<dt><b>-w, --warning age</b></dt> 
<dd>The days old at which a failure is considered a warning, default 1.</dd> 
<dt><b>-c, --critical age</b></dt> 
<dd>The days old at which a failure is considered critical, default 8.</dd> 
<dt><b>-r, --reduce count</b></dt> 
<dd>The maximum number of failed hosts for which to reduce reported severity, default 0.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd>
</dl> <h2>NOTES</h2>
<p>This plugin must be run on the same host and as the same user as BackupPC. An archive host only takes on a reported type of archive after its first archive run.</p> <h2>EXAMPLES</h2>
<pre>/usr/local/lib/nagios/plugins/check_backuppc -r1 -w3 -c8 -b -x otter
</pre>
<p>Check the status of all backup hosts except &quot;otter&quot;. Warn if a failed backup is older than three days old, return critical if a failure is older than eight days old unless there is only a single failure. In that case, warn if the single failed backup is older than eight days.</p> <h2>AUTHOR</h2>
<p>Seneca Cunningham &lt;tetragon@users.sourceforge.net&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8). <b>backuppc</b>(8).</p>
