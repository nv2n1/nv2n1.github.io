---
title: "zpool-wait(8)"
name: "zpool-wait"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-wait/"
description: "zpool-wait – wait for activity to stop in a ZFS storage pool"
---

<p><code>zpool-wait</code> – wait for activity to stop in a ZFS storage pool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>wait</code> [<code>-Hp</code>] [<code>-T</code> <b>u</b>|<b>d</b>] [<code>-t</code> <var>activity</var>[,<var>activity</var>]…] <var>pool</var> [<var>interval</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Waits until all background activity of the given types has ceased in the given pool. The activity could cease because it has completed, or because it has been paused or canceled by a user, or because the pool has been exported or destroyed. If no activities are specified, the command waits until background activity of every type listed below has ceased. If there is no activity of the given types in progress, the command returns immediately.</p>
<p>These are the possible values for <var>activity</var>, along with what each one waits for:</p> <dl> 
<dt><b>discard</b></dt> 
<dd>Checkpoint to be discarded</dd> 
<dt><b>free</b></dt> 
<dd><b>freeing</b> property to become <b>0</b></dd> 
<dt><b>initialize</b></dt> 
<dd>All initializations to cease</dd> 
<dt><b>replace</b></dt> 
<dd>All device replacements to cease</dd> 
<dt><b>remove</b></dt> 
<dd>Device removal to cease</dd> 
<dt><b>resilver</b></dt> 
<dd>Resilver to cease</dd> 
<dt><b>scrub</b></dt> 
<dd>Scrub to cease</dd> 
<dt><b>trim</b></dt> 
<dd>Manual trim to cease</dd> 
<dt><b>raidz_expand</b></dt> 
<dd>Attaching to a RAID-Z vdev to complete</dd>
</dl> <p>If an <var>interval</var> is provided, the amount of work remaining, in bytes, for each activity is printed every <var>interval</var> seconds.</p>
<dl> 
<dt><code>-H</code></dt> 
<dd>Scripted mode. Do not display headers, and separate fields by a single tab instead of arbitrary space.</dd> 
<dt><code>-p</code></dt> 
<dd>Display numbers in parsable (exact) values.</dd> 
<dt><code>-T</code> <b>u</b>|<b>d</b></dt> 
<dd>Display a time stamp. Specify <b>u</b> for a printed representation of the internal representation of time. See <a href="/docs/linux/man/1-time/">time</a>(1). Specify <b>d</b> for standard date format. See <a href="/docs/linux/man/1-date/">date</a>(1).</dd>
</dl> <h2>SEE ALSO</h2>
<p>zpool-checkpoint(8), zpool-initialize(8), zpool-remove(8), zpool-replace(8), zpool-resilver(8), zpool-scrub(8), zpool-status(8), zpool-trim(8)</p>
