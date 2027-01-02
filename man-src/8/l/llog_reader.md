---
title: "llog_reader(8)"
name: "llog_reader"
section: "8"
letter: "l"
url: "/docs/linux/man/8-llog_reader/"
description: "llog_reader – lustre on-disk log parsing utility"
---

<p>llog_reader – lustre on-disk log parsing utility</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>llog_reader</code></td> <td><i>FILENAME</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>llog_reader</b> parses the binary format of Lustre's on-disk configuration logs. It can only read the logs. Use <b>tunefs.lustre</b> to write to them.</p> <h2>CAVEATS</h2>
<p>Although they are stored in the CONFIGS directory, <i>mountdata</i> files do not use the config log format and will confuse <b>llog_reader</b>.</p> <h2>EXAMPLES</h2>
<p>To examine a log file on a stopped Lustre server, first mount its backing file system as ldiskfs, then use <b>llog_reader</b> to dump the log file's contents:</p> <pre><b># mount -t ldiskfs /dev/sda /mnt/mgs</b>
llog_reader /mnt/mgs/CONFIGS/tfs-client
</pre> <p>To examine the same log file on a running Lustre server, use the ldiskfs-enabled debugfs utility (called <b>debug.ldiskfs</b> on some distros) to extract the file:</p> <pre><b># debugfs -c -R 'dump CONFIGS/tfs-client /tmp/tfs-client' /dev/sda</b>
llog_reader /tmp/tfs-client
</pre> <p>To examine Changelog records on a stopped Lustre server, first mount its backing file system as ldiskfs, then use <b>llog_reader</b> to dump the log changelog's contents:</p> <pre><b># mount -t ldiskfs /dev/sda /mnt/mgs</b>
<b># llog_reader /mnt/mgs/changelog_catalog</b>
rec #1 type=1064553b len=64 offset 8192
Header size : 8192
Time : Mon Jan 22 23:28:24 2018
Number of records: 1
Target uuid :
-----------------------
#01 (064)id=[0x5:0x1:0x0]:0 path=
<i>O/1/d5/5</i>
<b># llog_reader /mnt/mgs/</b>
<i>O/1/d5/5</i>
rec #1 type=10660000 len=136 offset 8192
rec #2 type=10660000 len=136 offset 8328
rec #3 type=10660000 len=128 offset 8464
Header size : 8192
Time : Mon Jan 22 23:30:01 2018
Number of records: 3
Target uuid :
-----------------------
#01 (136)changelog record id:0x0 cr_flags:0x9000 cr_type:CREAT(0x1)
date:'14:30:01.370700741 2018.01.22' target:[0x200000402:0x1:0x0]
cr_extra_flags:0x3 user:0:0 nid:10.128.11.159@tcp parent:[0x200000007:0x1:0x0]
name:fileA
</pre> <h2>AVAILABILITY</h2>
<p><b>llog_reader</b> is part of the <b>lustre</b>(7) filesystem package since release 1.4.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>tunefs.lustre</b>(8)</p>
<p>Lustre Operations Manual, <i>Troubleshooting Lustre</i>.</p>
