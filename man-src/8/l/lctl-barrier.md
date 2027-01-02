---
title: "lctl-barrier(8)"
name: "lctl-barrier"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-barrier/"
description: "lctl-barrier – Lustre write barrier utilities"
---

<p>lctl-barrier – Lustre write barrier utilities</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl barrier_freeze</code></td> <td><i>FSNAME</i> [<i>TIMEOUT</i>]</td> </tr>
</table><table> <tr> <td><code>lctl barrier_thaw</code></td> <td><i>FSNAME</i></td> </tr>
</table><table> <tr> <td><code>lctl barrier_stat</code></td> <td>[<b>--state</b>|<b>-s</b>] [<b>--timeout</b>|<b>-t</b>] <i>FSNAME</i></td> </tr>
</table><table> <tr> <td><code>lctl barrier_rescan</code></td> <td><i>FSNAME</i> [<i>TIMEOUT</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><b>barrier_freeze <i>FSNAME</i> [<i>TIMEOUT</i>]</b></dt> 
<dd>Set write barrier on all MDTs. The command will not return until the barrier is set (frozen) or failed. With the write barrier set, any subsequent metadata modification will be blocked until the barrier is thawed or expired. The barrier lifetime is started when triggering freeze and will be terminated when barrier thawed. To avoid the system being frozen for very long time if miss/fail to call barrier_thaw, you can specify its lifetime via the <i>TIMEOUT</i> parameter in seconds, the default value is 30 (seconds). If the barrier is not thawed before that, it will be expired automatically. The command can only succeed when all registered MDTs are available. If some MDT is registered but goes offline, then the freeze command will fail. To check and update current status of MDTs, see the command <b>barrier_rescan</b> in subsequent section.</dd> 
<dt><b>barrier_thaw <i>FSNAME</i></b></dt> 
<dd>Reset write barrier on all MDTs. After the write barrier thawed, all the blocked metadata modifications (because of the former <b>barrier_freeze</b> command) will be handled normally.</dd> 
<dt><b>barrier_stat [<b>--state</b>|<b>-s</b>] [<b>--timeout</b>|<b>-t</b>] <i>FSNAME</i></b></dt> 
<dd>Query the write barrier status, the possible status and related meanings are as following:</dd>
</dl> <pre><b>init</b>: has never set barrier on the system
<b>freezing_p1</b>: in the first stage of setting the write barrier
<b>freezing_p2</b>: in the second stage of setting the write barrier
<b>frozen</b>: the write barrier has been set successfully
<b>thawing</b>: in thawing the write barrier
<b>thawed</b>: the write barrier has been thawed
<b>failed</b>: fail to set write barrier
<b>expired</b>: the write barrier is expired
<b>rescan</b>: in scanning the MDTs status, see the command barrier_rescan
<b>unknown</b>: other cases
</pre>
<p>If the barrier is in 'freezing_p1', 'freezing_p2' or 'frozen' status, then the lifetime remaining will be returned also. If no option is specified, or both &quot;-s&quot; and &quot;-t&quot; options are specified, then the output format is:</p>
<pre><b>state</b>: xxx
<b>timeout</b>: nnn seconds
</pre>
<p>Otherwise, only the value ('xxx' or 'nnn') corresponding to the given option will be printed.</p>
<dl> 
<dt><b>barrier_rescan <i>FSNAME </i>[<i>TIMEOUT</i>]</b></dt> 
<dd>Scan the system to check which MDTs are active. The status of the MDTs is required because the <b>barrier_freeze</b> will be unsuccessful if any of the MDTs are permenantly offline. During the rescan, the MDT status is updated. If an MDT does not respond the <b>barrier_rescan</b> within the given <i>TIMEOUT</i> seconds (where the default value is 30 seconds), then it will be marked as unavailable or inactive.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>lctl-barrier</b> is part of the <b>lustre</b>(7) filesystem package since release 2.10.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-snapshot-create</b>(8)</p>
