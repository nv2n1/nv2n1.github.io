---
title: "sanoid(8)"
name: "sanoid"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sanoid/"
description: "sanoid – a policy-driven snapshot management tool for ZFS filesystems."
---

<p>sanoid – a policy-driven snapshot management tool for ZFS filesystems.</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>sanoid [options]</dd> 
 
<dd>Assumes <b>--cron</b> <b>--verbose</b> if no other arguments (other than configdir) are specified</dd> 
 
<dd>Options:</dd>
</dl>
<dl> 
<dt><b>--configdir</b>=<i>DIR</i></dt> 
<dd>Specify a directory to find config file sanoid.conf</dd> 
<dt><b>--cache-dir</b>=<i>DIR</i></dt> 
<dd>Specify a directory to store the zfs snapshot cache</dd> 
<dt><b>--run-dir</b>=<i>DIR</i></dt> 
<dd>Specify a directory for temporary files such as lock files</dd> 
<dt><b>--cron</b></dt> 
<dd>Creates snapshots and purges expired snapshots</dd> 
<dt><b>--verbose</b></dt> 
<dd>Prints out additional information during a sanoid run</dd> 
<dt><b>--readonly</b></dt> 
<dd>Simulates creation/deletion of snapshots</dd> 
<dt><b>--quiet</b></dt> 
<dd>Suppresses non-error output</dd> 
<dt><b>--force-update</b></dt> 
<dd>Clears out sanoid's zfs snapshot cache</dd> 
<dt><b>--monitor-health</b></dt> 
<dd>Reports on zpool &quot;health&quot;, in a Nagios compatible format</dd> 
<dt><b>--monitor-capacity</b></dt> 
<dd>Reports on zpool capacity, in a Nagios compatible format</dd> 
<dt><b>--monitor-snapshots</b></dt> 
<dd>Reports on snapshot &quot;health&quot;, in a Nagios compatible format</dd> 
<dt><b>--take-snapshots</b></dt> 
<dd>Creates snapshots as specified in sanoid.conf</dd> 
<dt><b>--prune-snapshots</b></dt> 
<dd>Purges expired snapshots as specified in sanoid.conf</dd> 
<dt><b>--cache-ttl</b>=<i>SECONDS</i></dt> 
<dd>Set custom cache expire time in seconds (default: 20 minutes)</dd> 
<dt><b>--help</b></dt> 
<dd>Prints this helptext</dd> 
<dt><b>--version</b></dt> 
<dd>Prints the version number</dd> 
<dt><b>--debug</b></dt> 
<dd>Prints out a lot of additional information during a sanoid run</dd>
</dl>
