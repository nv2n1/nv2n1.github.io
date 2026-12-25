---
title: "xfs_scrub_all(8)"
name: "xfs_scrub_all"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xfs_scrub_all/"
description: "xfs_scrub_all – scrub all mounted XFS filesystems"
---

<p>xfs_scrub_all – scrub all mounted XFS filesystems</p> <h2>SYNOPSIS</h2>
<pre><code>xfs_scrub_all [ -hxV ]</code></pre><h2>DESCRIPTION</h2>
<p><b>xfs_scrub_all</b> attempts to read and check all the metadata on all mounted XFS filesystems. The online scrub is performed via the <b>xfs_scrub</b> tool, either by running it directly or by using systemd to start it in a restricted fashion. Mounted filesystems are mapped to physical storage devices so that scrub operations can be run in parallel so long as no two scrubbers access the same device simultaneously.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--auto-media-scan-interval</b></dt> 
<dd>Automatically enable the file data scan (i.e. the <b>-x</b> flag) if it has not been run in the specified interval. The interval must be a floating point number with an optional unit suffix. Supported unit suffixes are <i>y</i>, <i>q</i>, <i>mo</i>, <i>w</i>, <i>d</i>, <i>h</i>, <i>m</i>, and <i>s</i> for years, 90-day quarters, 30-day months, weeks, days, hours, minutes, and seconds, respectively. If no units are specified, the default is seconds.</dd> 
<dt><b>--auto-media-scan-stamp</b></dt> 
<dd>Path to a file that will record the last time the media scan was run. Defaults to /var/lib/xfsprogs/xfs_scrub_all_media.stamp.</dd> 
<dt><b>-h</b></dt> 
<dd>Display help.</dd> 
<dt><b>-x</b></dt> 
<dd>Read all file data extents to look for disk errors.</dd> 
<dt><b>-V</b></dt> 
<dd>Prints the version number and exits.</dd>
</dl> <h2>EXIT CODE</h2>
<p>The exit code returned by <b>xfs_scrub_all</b> is the sum of the following conditions: <br/> 0	- No errors <br/> 4	- File system errors left uncorrected <br/> 8	- Operational error <br/> 16	- Usage or syntax error</p>
<dl> 
<dt>These are the same error codes returned by xfs_scrub.</dt> 
<dd></dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xfs_scrub</b>(8).</p>
