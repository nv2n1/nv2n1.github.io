---
title: "zpool-scrub(8)"
name: "zpool-scrub"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-scrub/"
description: "zpool-scrub – begin or resume scrub of ZFS storage pools"
---

<p><code>zpool-scrub</code> – begin or resume scrub of ZFS storage pools</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>scrub</code> [<code>-e</code> |<code>-p</code> | <code>-s</code>| <code>-C</code>][<code>-w</code>] [<code>-S</code> <var>date</var>] [<code>-E</code> <var>date</var>] <code>-a</code>|<var>pool</var>…</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Begins a scrub or resumes a paused scrub. The scrub examines all data in the specified pools to verify that it checksums correctly. For replicated (mirror, raidz, or draid) devices, ZFS automatically repairs any damage discovered during the scrub. The <code>zpool</code> <code>status</code> command reports the progress of the scrub and summarizes the results of the scrub upon completion.</p>
<p>Scrubbing and resilvering are very similar operations. The difference is that resilvering only examines data that ZFS knows to be out of date (for example, when attaching a new device to a mirror or replacing an existing device), whereas scrubbing examines all data to discover silent errors due to hardware faults or disk failure.</p>
<p>When scrubbing a pool with encrypted filesystems the keys do not need to be loaded. However, if the keys are not loaded and an unrepairable checksum error is detected the file name cannot be included in the <code>zpool</code> <code>status</code> <code>-v</code> verbose error report.</p>
<p>Because scrubbing and resilvering are I/O-intensive operations, ZFS only allows one at a time.</p>
<p>A scrub is split into two parts: metadata scanning and block scrubbing. The metadata scanning sorts blocks into large sequential ranges which can then be read much more efficiently from disk when issuing the scrub I/O.</p>
<p>If a scrub is paused, the <code>zpool</code> <code>scrub</code> resumes it. If a resilver is in progress, ZFS does not allow a scrub to be started until the resilver completes.</p>
<p>Note that, due to changes in pool data on a live system, it is possible for scrubs to progress slightly beyond 100% completion. During this period, no completion time estimate will be provided.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-a</code>, <code>--all</code></dt> 
<dd>Begin, pause, stop scrub on all pools. Initiating scrubs on multiple pools can put considerable load and memory pressure on the system, so this operation should be performed with caution.</dd> 
<dt><code>-s</code></dt> 
<dd>Stop scrubbing.</dd> 
<dt><code>-p</code></dt> 
<dd>Pause scrubbing. Scrub pause state and progress are periodically synced to disk. If the system is restarted or pool is exported during a paused scrub, even after import, scrub will remain paused until it is resumed. Once resumed the scrub will pick up from the place where it was last checkpointed to disk. To resume a paused scrub issue <code>zpool</code> <code>scrub</code> or <code>zpool</code> <code>scrub</code> <code>-e</code> again.</dd> 
<dt><code>-w</code></dt> 
<dd>Wait until scrub has completed before returning.</dd> 
<dt><code>-e</code></dt> 
<dd>Only scrub files with known data errors as reported by <code>zpool</code> <code>status</code> <code>-v</code>. The pool must have been scrubbed at least once with the <b>head_errlog</b> feature enabled to use this option. Error scrubbing cannot be run simultaneously with regular scrubbing or resilvering, nor can it be run when a regular scrub is paused.</dd> 
<dt><code>-C</code></dt> 
<dd>Continue scrub from last saved txg (see zpool <b>last_scrubbed_txg</b> property).</dd> 
<dt><code>-S</code> <var>date</var>, <code>-E</code> <var>date</var></dt> 
<dd>Allows specifying the date range for blocks created between these dates. <ul> <li><code>-S</code> Defines a start date. If not specified, scrubbing begins from the start of the pool's existence.</li> <li><code>-E</code> Defines an end date. If not specified, scrubbing continues up to the most recent data.</li> </ul> The provided date should be in the format: “YYYY-MM-DD HH:MM”. Where: <ul> <li>“YYYY” is the year.</li> <li>“MM” is the numeric representation of the month.</li> <li>“DD” is the day of the month.</li> <li>“HH” is the hour.</li> <li>“MM” is the minutes.</li> </ul> The hour and minutes parameters can be omitted. The time should be provided in machine local time zone. Specifying dates prior to enabling this feature will result in scrubbing starting from the date the pool was created. If the time was moved backward manually the data range may become inaccurate.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 1</h3>
<p>Status of pool with ongoing scrub:</p>
 <pre># <code>zpool</code> <code>status</code>
  ...
  scan: scrub in progress since Sun Jul 25 16:07:49 2021
        403M / 405M scanned at 100M/s, 68.4M / 405M issued at 10.0M/s
        0B repaired, 16.91% done, 00:00:04 to go
  ...</pre> <p>Where metadata which references 403M of file data has been scanned at 100M/s, and 68.4M of that file data has been scrubbed sequentially at 10.0M/s.</p> <h2>PERIODIC SCRUB</h2>
<p>On machines using systemd, scrub timers can be enabled on per-pool basis. <code>weekly</code> and <code>monthly</code> timer units are provided.</p>
<dl> 
 
<dd><code>systemctl</code> <code>enable</code> <code>zfs-scrub-<i>weekly</i><b>@</b><i>rpool</i><b>.timer</b></code> <code><b>--now</b></code></dd> 
 
<dd><code><b>systemctl</b></code> <code><b>enable</b></code> <code><b>zfs-scrub-</b><i>monthly</i><b>@</b><i>otherpool</i><b>.timer</b></code> <code><b>--now</b></code></dd>
</dl>
<p><b>On Debian systems, a periodic scrub is additionally run for all online pools</b> <b>on the second Sunday of each month, without enabling any per-pool timer.</b> <b>Whether a given pool is scrubbed is controlled by the</b> <b><b>org.debian:periodic-scrub</b></b> <b>user property on the pool's root dataset, which accepts</b> <b><b>auto</b></b> <b>(</b><b>the default, same as unset</b><b>)</b><b>,</b> <b><b>enable</b></b><b>,</b> <b>or</b> <b><b>disable</b></b><b>.</b> <b>See</b> <b>/usr/share/doc/zfsutils-linux/README.Debian</b> <b>for details.</b></p> <h2><b>SEE ALSO</b></h2>
<p><b>systemd.timer</b><b>(</b><b>5</b><b>)</b><b>,</b> <b>zpool-iostat</b><b>(</b><b>8</b><b>)</b><b>,</b> <b>zpool-resilver</b><b>(</b><b>8</b><b>)</b><b>,</b> <b>zpool-status</b><b>(</b><b>8</b><b>)</b></p>
