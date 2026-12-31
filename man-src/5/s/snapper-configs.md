---
title: "snapper-configs(5)"
name: "snapper-configs"
section: "5"
letter: "s"
url: "/docs/linux/man/5-snapper-configs/"
description: "snapper-configs – Configuration files for snapper configs"
---

<p>snapper-configs – Configuration files for snapper configs</p> <h2>DESCRIPTION</h2>
<p>Each file /etc/snapper/configs/* describes a snapper config.</p> <h2>VARIABLES</h2>
<p>The following is a list of variables that can be present in the configuration file. Boolean values must be &quot;yes&quot; or &quot;no&quot;.</p>
<p><b>SUBVOLUME=</b><b></b><i>path</i></p>
<p>Path of the subvolume or mount point.</p><p>There is no default value. The value must always be specified.</p> <p><b>FSTYPE=</b><b></b><i>value</i></p>
<p>Filesystem type for the subvolume.</p><p>Default value is &quot;btrfs&quot; but it's recommended to always specify the filesystem type.</p> <p><b>QGROUP=</b><b></b><i>qgroup</i></p>
<p>The btrfs quota group used for space aware cleanup algorithms.</p><p>Only supported for btrfs.</p> <p><b>SPACE_LIMIT=</b><b></b><i>float</i><b> or </b><b></b><i>size</i></p>
<p>Limit of the filesystems space the snapshots should use. Either a fraction of the whole filesystem for an absolute value. An absolute value must use the C locale.</p><p>Only supported for btrfs.</p>
<p>Default value is &quot;0.5&quot;.</p>
<p>New in version 0.3.0, absolute value new in version 0.9.0.</p> <p><b>FREE_LIMIT=</b><b></b><i>float</i><b> or </b><b></b><i>size</i></p>
<p>Limit of the filesystem space that should be free. Either a fraction of the whole filesystem for an absolute value. An absolute value must use the C locale.</p><p>Only supported for btrfs.</p>
<p>Default value is &quot;0.2&quot;.</p>
<p>New in version 0.8.0, absolute value new in version 0.9.0.</p> <p><b>ALLOW_USERS=</b><b></b><i>users</i></p>
<p>List of users allowed to operate with the config. The user-names must be separated by spaces. Spaces in usernames can be escaped with a &quot;\&quot;.</p><p>Also see the PERMISSIONS section in <b><a href="/docs/linux/man/8-snapper/">snapper</a></b>(8).</p>
<p>Using network users should be avoided since it can break most commands including rollback when the network does not work.</p>
<p>Default value is &quot;&quot; but &quot;root&quot; is always implicitly included.</p> <p><b>ALLOW_GROUPS=</b><b></b><i>groups</i></p>
<p>List of groups allowed to operate with the config. The group-names must be separated by spaces. Spaces in group-names can be escaped with a &quot;\&quot;.</p><p>Also see the PERMISSIONS section in <b><a href="/docs/linux/man/8-snapper/">snapper</a></b>(8).</p>
<p>Using network groups should be avoided since it can break most commands including rollback when the network does not work.</p>
<p>Default value is &quot;&quot;.</p> <p><b>SYNC_ACL=</b><b></b><i>boolean</i></p>
<p>Defines whether snapper will sync the users and groups from ALLOW_USERS and ALLOW_GROUPS to the ACL of the .snapshots directory.</p><p>Also see the PERMISSIONS section in <b><a href="/docs/linux/man/8-snapper/">snapper</a></b>(8).</p>
<p>Default value is &quot;no&quot;.</p>
<p>New in version 0.2.0.</p> <p><b>BACKGROUND_COMPARISON=</b><b></b><i>boolean</i></p>
<p>Defines whether pre and post snapshots should be compared in the background after creation.</p><p>Default value is &quot;yes&quot;.</p> <p><b>COMPRESSION=</b><b></b><i>algorithm</i></p>
<p>Defines the compression algorithm used for saving file list. Allowed values are &quot;none&quot; and &quot;gzip&quot;. Depending on the installed libraries, some compression algorithms might not be available.</p><p>Default value is &quot;gzip&quot;.</p>
<p>New in version 0.10.1.</p> <p><b>NUMBER_CLEANUP=</b><b></b><i>boolean</i></p>
<p>Defines whether the number cleanup algorithm should be run for the config.</p><p>Default value is &quot;yes&quot;.</p> <p><b>NUMBER_MIN_AGE=</b><b></b><i>seconds</i></p>
<p>Minimal age for snapshots to be deleted by the number cleanup algorithm.</p><p>Default value is &quot;1800&quot;.</p> <p><b>NUMBER_LIMIT=</b><b></b><i>number</i><b> or </b><b></b><i>range</i></p>
<p>Defines how many snapshots the number cleanup algorithm should keep. The youngest snapshots will be kept.</p><p>Default value is &quot;50&quot;.</p> <p><b>NUMBER_LIMIT_IMPORTANT=</b><b></b><i>number</i><b> or </b><b></b><i>range</i></p>
<p>Defines how many important snapshots the number cleanup algorithm should keep. Important snapshots have important=yes in the userdata. The youngest important snapshots will be kept.</p><p>The number of normal and important snapshots are counted independently.</p>
<p>Default value is &quot;10&quot;.</p>
<p>New in version 0.1.8.</p> <p><b>TIMELINE_CREATE=</b><b></b><i>boolean</i></p>
<p>Defines whether hourly snapshots should be created.</p><p>Together with the timeline cleanup algorithm this will create a collection of snapshots with more snapshots is the near past and less snapshots in the far past.</p>
<p>Default value is &quot;yes&quot;.</p> <p><b>TIMELINE_CLEANUP=</b><b></b><i>boolean</i></p>
<p>Defines whether the timeline cleanup algorithm should be run for the config.</p><p>Default value is &quot;yes&quot;.</p> <p><b>TIMELINE_MIN_AGE=</b><b></b><i>seconds</i></p>
<p>Minimal age for snapshots to be deleted by the timeline cleanup algorithm.</p><p>Default value is &quot;1800&quot;.</p> <p><b>TIMELINE_LIMIT_HOURLY=</b><b></b><i>number</i><b> or </b><b></b><i>range</i></p>
<p>Defines how many hourly snapshots the timeline cleanup algorithm should keep. An hourly snapshot is the first snapshot in an hour. The youngest hourly snapshots will be kept.</p><p>Default value is &quot;10&quot;.</p> <p><b>TIMELINE_LIMIT_DAILY=</b><b></b><i>number</i><b> or </b><b></b><i>range</i></p>
<p>Defines how many daily snapshots the timeline cleanup algorithm should keep. A daily snapshot is the first snapshot in a day. The youngest daily snapshots will be kept.</p><p>Default value is &quot;10&quot;.</p> <p><b>TIMELINE_LIMIT_WEEKLY=</b><b></b><i>number</i><b> or </b><b></b><i>range</i></p>
<p>Defines how many weekly snapshots the timeline cleanup algorithm should keep. A weekly snapshot is the first snapshot in a week. The youngest weekly snapshots will be kept. In compliance with ISO 8601 weeks start on Monday.</p><p>Default value is &quot;0&quot;.</p> <p><b>TIMELINE_LIMIT_MONTHLY=</b><b></b><i>number</i><b> or </b><b></b><i>range</i></p>
<p>Defines how many monthly snapshots the timeline cleanup algorithm should keep. A monthly snapshot is the first snapshot in a month. The youngest monthly snapshots will be kept.</p><p>Default value is &quot;10&quot;.</p> <p><b>TIMELINE_LIMIT_YEARLY=</b><b></b><i>number</i><b> or </b><b></b><i>range</i></p>
<p>Defines how many yearly snapshots the timeline cleanup algorithm should keep. A yearly snapshot is the first snapshot in a year. The youngest yearly snapshots will be kept.</p><p>Default value is &quot;10&quot;.</p> <p><b>EMPTY_PRE_POST_CLEANUP=</b><b></b><i>boolean</i></p>
<p>Defines whether the empty-pre-post cleanup algorithm should be run for the config.</p><p>Default value is &quot;no&quot;.</p> <p><b>EMPTY_PRE_POST_MIN_AGE=</b><b></b><i>seconds</i></p>
<p>Minimal age for snapshots to be deleted by the empty-pre-post cleanup algorithm.</p><p>Default value is &quot;1800&quot;.</p> <h2>TYPES</h2>
<p>Some of the types used for the variables deserve an explanation.</p>
<p>range</p>
<p>A range of numbers given as <i>min-value</i>-<i>max-value</i>, e.g. &quot;10-20&quot;.</p>
<p>qgroup</p>
<p>A btrfs qgroup in the standard form <i>level</i>-<i>id</i>, e.g. &quot;1/0&quot;.</p> <h2>NOTES</h2>
<p>The default values stated here are the values snapper uses when the entry is missing in the configuration file. Some are not identical to the values from the configuration file template.</p> <h2>HOMEPAGE</h2>
<p><b>http://snapper.io/</b></p> <h2>AUTHORS</h2>
<p>Arvin Schnell &lt;aschnell@suse.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-snapper/">snapper</a></b>(8), <b><a href="/docs/linux/man/8-snapperd/">snapperd</a></b>(8)</p>
