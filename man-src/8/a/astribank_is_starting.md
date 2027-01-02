---
title: "astribank_is_starting(8)"
name: "astribank_is_starting"
section: "8"
letter: "a"
url: "/docs/linux/man/8-astribank_is_starting/"
description: "astribank_is_starting – Mark / check is a Xorcom Astribank (xpp) is starting"
---

<p>astribank_is_starting – Mark / check is a Xorcom Astribank (xpp) is starting</p> <h2>SYNOPSIS</h2>
<p>astribank_is_starting [-d] [-v] [-t timeout] &lt;-a|-r|-w&gt;</p><p>astribank_is_starting [-d] [-v]</p><p>astribank_is_starting -h</p><h2>DESCRIPTION</h2>
<p><b>astribank_is_starting</b> is an internal tool used by various xpp scripts to mark that there may be an Astribank device currently initializing, and to check for that mark.</p>
<p>Technically the mark is a SysV semaphore.</p>
 <h2>OPTIONS</h2>
<p><b>-a</b></p>
<p><b>Add.</b> Set the mark. Should return 0 unless there's an error.</p>
<p><b>-r</b></p>
<p><b>Remove.</b> Reset the mark. Should return 0 unless there's an error.</p>
<p><b>-t</b><i>timeout</i></p>
<p><b>Timeout.</b> Set the timeout value for the <b>-w</b> option. Default is 60 seconds.</p>
<p><b>-w</b></p>
<p><b>Wait.</b> Wait for mark to be reset. Should return 0 unless there's an error.</p>
<p>Without -a or -r: return 0 if the mark has been set, or a non-zero value otherwise.</p>
<p><b>-d</b></p>
<p>Print debug information to stderr.</p>
<p><b>-v</b></p>
<p>Verbose execution.</p>
<p><b>-h</b></p>
<p>Displays usage message.</p>
 <h2>FILES</h2>
<p><b>/proc/sysvipc/sem</b></p>
<p>If set, the astribank should appear there with the ID 11211168 (0xAB11A0). Naturally the ID (or rather, the usage of a semaphore in the first place) is an implementation detail that may change.</p>
 <h2>NOTES</h2>
<p><b>astribank_is_starting</b> is used to mark the fact that an Astribank may be currently reenumerating (technically: distonnecting and connecting as a new USB device) after loading the firmware. Thus the script that loads the firmware (/usr/share/dahdi/xpp_fxloader) uses this utility to set the mark.</p>
<p>The mark is reset by /usr/share/dahdi/waitfor_xpds , which is typically run by the DAHDI init script and waits for all Astribanks to finish loading.</p>
<p>Q: Why do you use a semaphore?</p>
<p>A: because, unlike the filesystem, it is writable at any given time.</p>
 <h2>BUGS</h2>
<p>Option ordering matter. The <b>-v</b> and <b>-d</b> options should precede the actions (<b>-a</b>, <b>-r</b> and <b>-w</b>). The <b>-t</b><i>timeout</i> option should precede the <b>-w</b> option.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-semctl/">semctl</a>(3)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Tzafrir Cohen &lt;tzafrir.cohen@xorcom.com&gt; . Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
