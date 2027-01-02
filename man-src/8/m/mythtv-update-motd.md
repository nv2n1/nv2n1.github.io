---
title: "mythtv-update-motd(8)"
name: "mythtv-update-motd"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mythtv-update-motd/"
description: "mythtv-update-motd – update the MOTD with a MythTV backend status"
---

<p>mythtv-update-motd – update the MOTD with a MythTV backend status</p> <h2>SYNOPSIS</h2>
<pre><code>mythtv-update-motd</code></pre><h2>DESCRIPTION</h2>
<p>Update the system MOTD with the status of a MythTV backend. It is typically run from cron.</p> <h2>CONFIGURATION</h2>
<p>The configuration file for this script is <i>/etc/default/mythtv-status</i> options of interest:</p>
<dl> 
<dt><b>HOST</b></dt> 
<dd>The host to check, by default this is localhost.</dd> 
<dt><b>UPDATE_MOTD</b></dt> 
<dd>Should this script run? Set to yes to enable, anything else to disable.</dd> 
<dt><b>UPDATE_MOTD_ARGS</b></dt> 
<dd>Any additional arguments you'd like to have run if the MOTD is updated by this script.</dd>
</dl>
<p>You can also disable this script from running by creating a file called <i>/var/lib/mythtv-status/motd_update_disabled</i>. If you run either:</p>
<dl> 
 
<dd>systemctl stop mythtv-status</dd>
</dl>
<p>or</p>
<dl> 
 
<dd>/etc/init.d/mythtv-status stop</dd>
</dl>
<p>this will be done for you, and will remove the most recent motd snippet.</p> <h2>OPTIONS</h2>
<p>None</p> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Updated MOTD with MythTV status</dd> 
<dt><b>1</b></dt> 
<dd>Failed to update MOTD with MythTV status</dd>
</dl> <h2>FILES</h2>
<p><b>/etc/default/mythtv-status</b> Config file</p> <h2>SEE ALSO</h2>
<p><b>mythtv-status</b>(1),</p> <h2>AUTHOR</h2>
<p>mythtv-update-motd and this manpage were written by Andrew Ruthven &lt;andrew@etc.gen.nz&gt;.</p>
