---
title: "cephfs-snap(1)"
name: "cephfs-snap"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cephfs-snap/"
description: "cephfs-snap – create CephFS snapshots periodically"
---

<p>cephfs-snap – create CephFS snapshots periodically</p> <h2>SYNOPSIS</h2>
<p>cephfs-snap</p><p>cephfs-snap [hourly|daily|weekly|monthly]</p><h2>DESCRIPTION</h2>
<p>CephFS supports creating snapshots of the filesystem as a simple means of backups.</p>
<p>The cephfs-snap program is a simple tool to do this periodically.</p> <h2>CONFIGURATION</h2>
<p>cephfs-snap is configured in /etc/default/storage-tools. The following variables are used:</p>
<p><b>CEPHFS_SNAP</b></p>
<p>Boolean, either true or false. If set to false (default), cephfs will do nothing.</p>
<p><b>CEPHFS_SNAP_DIRECTORIES</b></p>
<p>List of one or more space separated directories. If no directory is specified, cephfs-snap will do nothing.</p>
<p><b>CEPHFS_SNAP_HOURLY</b></p>
<p>Integer, number of how many most recent hourly snapshots are to be kept at any given time. Any older snapshots will be removed. Note: specify one more than you wan to keep, e.g. 25 for one day of hourly snapshots alongside the most current one.</p>
<p><b>CEPHFS_SNAP_DAILY</b></p>
<p>Integer, number of how many most recent daily snapshots are to be kept at any given time.</p>
<p><b>CEPHFS_SNAP_WEEKLY</b></p>
<p>Integer, number of how many most recent weekly snapshots are to be kept at any given time.</p>
<p><b>CEPHFS_SNAP_MONTHLY</b></p>
<p>Integer, number of how many most recent monthly snapshots are to be kept at any given time.</p>
<p><b>CEPHFS_SNAP_YEARLY</b></p>
<p>Integer, number of how many most recent yearly snapshots are to be kept at any given time.</p>
<p><b>IRK_TARGETS</b></p>
<p>List of space separated IRC channels to send notifications to, e.g.: irc://irc.oftc.net:6668/open-infrastructure</p> <h2>FILES</h2>
<p>The following files are used:</p>
<p><b>/etc/cron.d/cephfs-snap</b></p>
<p>Cron file.</p>
<p><b>/etc/open-infrastructure/ceph-tools.conf</b></p>
<p>Configuration file.</p>
<p><b>/var/log/storage-tools/cephfs-snap</b></p>
<p>Log files.</p> <h2>SEE ALSO</h2>
<p>storage-tools(7).</p> <h2>HOMEPAGE</h2>
<p>More information about storage-tools and the Open Infrastructure project can be found on the homepage at https://open-infrastructure.net.</p> <h2>CONTACT</h2>
<p>Bug reports, feature requests, help, patches, support and everything else are welcome on the Open Infrastructure Software Mailing List &lt;software@lists.open-infrastructure.net&gt;.</p>
<p>Debian specific bugs can also be reported in the Debian Bug Tracking System at https://bugs.debian.org.</p> <h2>AUTHORS</h2>
<p>storage-tools was written by Daniel Baumann &lt;daniel.baumann@open-infrastructure.net&gt;.</p>
