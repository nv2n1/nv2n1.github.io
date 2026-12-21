---
title: "blkzone(8)"
name: "blkzone"
section: "8"
letter: "b"
url: "/docs/linux/man/8-blkzone/"
description: "blkzone – run zone command on a device"
---

<p>blkzone – run zone command on a device</p> <h2>SYNOPSIS</h2>
<pre><code>blkzone command [options] device</code></pre><h2>DESCRIPTION</h2>
<p><b>blkzone</b> is used to run zone command on device that support the Zoned Block Commands (ZBC) or Zoned-device ATA Commands (ZAC). The zones to operate on can be specified using the offset, count and length options.</p>
<p>The <i>device</i> argument is the pathname of the block device.</p> <h2>COMMANDS</h2> <h3>report</h3>
<p>The command <b>blkzone report</b> is used to report device zone information.</p>
<p>By default, the command will report all zones from the start of the block device. Options may be used to modify this behavior, changing the starting zone or the size of the report, as explained below.</p>
<p>Report output:</p>
 <pre> start      Zone start sector
 len        Zone length in number of sectors
 cap        Zone capacity in number of sectors
 wptr       Zone write pointer position
 reset      Reset write pointer recommended
 non-seq    Non-sequential write resources active
 cond       Zone condition
 type       Zone type</pre> <p>Zone conditions:</p>
 <pre> cl    Closed
 nw    Not write pointer
 em    Empty
 fu    Full
 oe    Explicitly opened
 oi    Implicitly opened
 ol    Offline
 ro    Read only
 xN    Reserved conditions (should not be reported)</pre> <h3>capacity</h3>
<p>The command <b>blkzone capacity</b> is used to report device capacity information.</p>
<p>By default, the command will report the sum, in number of sectors, of all zone capacities on the device. Options may be used to modify this behavior, changing the starting zone or the size of the report, as explained below.</p> <h3>reset</h3>
<p>The command <b>blkzone reset</b> is used to reset one or more zones. Unlike <b>sg_reset_wp</b>(8), this command operates from the block layer and can reset a range of zones.</p> <h3>open</h3>
<p>The command <b>blkzone open</b> is used to explicitly open one or more zones. Unlike <b>sg_zone</b>(8), open action, this command operates from the block layer and can open a range of zones.</p> <h3>close</h3>
<p>The command <b>blkzone close</b> is used to close one or more zones. Unlike <b>sg_zone</b>(8), close action, this command operates from the block layer and can close a range of zones.</p> <h3>finish</h3>
<p>The command <b>blkzone finish</b> is used to finish (transition to full condition) one or more zones. Unlike <b>sg_zone</b>(8), finish action, this command operates from the block layer and can finish a range of zones.</p>
<p>By default, the <b>reset</b>, <b>open</b>, <b>close</b> and <b>finish</b> commands will operate from the zone at device sector 0 and operate on all zones. Options may be used to modify this behavior as explained below.</p> <h2>OPTIONS</h2>
<p>The <i>offset</i> and <i>length</i> option arguments may be followed by the multiplicative suffixes KiB (=1024), MiB (=1024*1024), and so on for GiB, TiB, PiB, EiB, ZiB and YiB (the &quot;iB&quot; is optional, e.g., &quot;K&quot; has the same meaning as &quot;KiB&quot;) or the suffixes KB (=1000), MB (=1000*1000), and so on for GB, TB, PB, EB, ZB and YB. Additionally, the 0x prefix can be used to specify <i>offset</i> and <i>length</i> in hex.</p>
<p><b>-o</b>, <b>--offset</b> <i>sector</i></p>
<p>The starting zone specified as a sector offset. The provided offset in sector units (512 bytes) should match the start of a zone. The default value is zero.</p>
<p><b>-l</b>, <b>--length</b> <i>sectors</i></p>
<p>The maximum number of sectors the command should operate on. The default value is the number of sectors remaining after <i>offset</i>. This option cannot be used together with the option <b>--count</b>.</p>
<p><b>-c</b>, <b>--count</b> <i>count</i></p>
<p>The maximum number of zones the command should operate on. The default value is the number of zones starting from <i>offset</i>. This option cannot be used together with the option <b>--length</b>.</p>
<p><b>-f</b>, <b>--force</b></p>
<p>Enforce commands to change zone status on block devices used by the system.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Display the number of zones returned in the report or the range of sectors reset.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>AUTHORS</h2>
<p><i>Shaun Tancheff</i> &lt;shaun@tancheff.com&gt;, <i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b>sg_rep_zones</b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>blkzone</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
