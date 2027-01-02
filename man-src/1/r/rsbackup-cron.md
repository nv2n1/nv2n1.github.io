---
title: "rsbackup.cron(1)"
name: "rsbackup-cron"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rsbackup-cron/"
description: "rsbackup.cron – cron script for rsbackup"
---

<p>rsbackup.cron – cron script for rsbackup</p> <h2>SYNOPSIS</h2>
<pre><code>rsbackup.cron [OPTIONS] FREQUENCY</code></pre><h2>DESCRIPTION</h2>
<p><b>rsbackup.cron</b> is invoked from cron to run automated backups, pruning and reporting.</p>
<p><i>FREQUENCY</i> must be one of <b>hourly</b>, <b>daily</b>, <b>weekly</b> or <b>monthly</b>, corresponding to the frequency it is invoked at.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--dry-run, <b>-n</b></b></dt> 
<dd>Passes the <b>--dry-run</b> option to <b>rsbackup</b>.</dd> 
<dt><b>--verbose, <b>-v</b></b></dt> 
<dd>Displays the <b>rsbackup</b> command before executing it.</dd> 
<dt><b>--help, <b>-h</b></b></dt> 
<dd>Displays a usage message and terminates.</dd> 
<dt><b>--version, <b>-V</b></b></dt> 
<dd>Display version string.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Configuration is read from <i>/etc/rsbackup/defaults</i>. This is a shell script fragment and it should define the following variables:</p>
<dl> 
<dt><b>backup</b></dt> 
<dd>Defines the frequency to <i>attempt</i> backups, i.e. to run <b>rsbackup --backup</b>. The default is <b>hourly</b>.</dd>
<dd>Use backup policies for full control over the actual backup frequency.</dd></dl>
<dl> 
<dt><b>report</b></dt> 
<dd>Defines the frequency to send an email report. The default is <b>daily</b>.</dd> 
<dt><b>email</b></dt> 
<dd>Defines the destination address for the email report.</dd> 
<dt><b>prune</b></dt> 
<dd>Defines the frequency of pruning old backups. The default is <b>daily</b>.</dd> 
<dt><b>prune_incomplete</b></dt> 
<dd>Defines the frequency of pruning incomplete backups. The default is <b>dweekly</b>.</dd>
</dl> <h3>Frequencies</h3>
<p>The possible frequences are <b>hourly</b>, <b>daily</b><b>, </b><b>weekly</b> or <b>monthly</b>.</p> <h3>Example</h3><pre>#
# Set backup=hourly|daily|weekly|monthly to control frequency of
# backup attempts. (Use backup policies for fine-grained control over
# when backups happen.)
#
backup=hourly
#
# Set report=hourly|daily|weekly|monthly to control frequency of
# email reports.  (Hourly is probably a bit much!)  Only effective
# if email is not &quot;&quot;.
#
report=daily
#
# Set email=ADDRESS to have the report emailed to that address.
#
email=root
#
# Set prune=hourly|daily|weekly|monthly|never to control frequency of
# automated pruning of old backups
#
prune=daily
#
# Set prune_incomplete=hourly|daily|weekly|monthly|never to control
# frequency of automated pruning of incomplete backups
#
prune_incomplete=weekly
#
# Prefix to the rsbackup command
# Use 'nice' and/or 'ionice' here.  Remember to quote correctly.
#
nicely=
</pre><h2>SEE ALSO</h2>
<p><b>rsbackup</b>(1), <b>rsbackup-mount</b>(1), <b>rsbackup</b>(5).</p> <h2>AUTHOR</h2>
<p>Richard Kettlewell &lt;rjk@greenend.org.uk&gt;</p>
