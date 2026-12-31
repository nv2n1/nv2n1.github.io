---
title: "lvmlockctl(8)"
name: "lvmlockctl"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lvmlockctl/"
description: "lvmlockctl – Control for lvmlockd"
---

<p>lvmlockctl – Control for lvmlockd</p> <h2>SYNOPSIS</h2>
<pre><code>lvmlockctl [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command interacts with <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>|<b>--help</b></dt> 
<dd>Show this help information.</dd> 
<dt><b>-q</b>|<b>--quit</b></dt> 
<dd>Tell lvmlockd to quit.</dd> 
<dt><b>-i</b>|<b>--info</b></dt> 
<dd>Print lock state information from lvmlockd.</dd> 
<dt><b>-d</b>|<b>--dump</b></dt> 
<dd>Print log buffer from lvmlockd.</dd> 
<dt><b>-w</b>|<b>--wait 0</b>|<b>1</b></dt> 
<dd>Wait option for other commands.</dd> 
<dt><b>-f</b>|<b>--force 0</b>|<b>1</b></dt> 
<dd>Force option for other commands.</dd> 
<dt><b>-k</b>|<b>--kill</b> <b><i>vgname</i></b></dt> 
<dd>Kill access to the VG when sanlock cannot renew lease.</dd> 
<dt><b>-r</b>|<b>--drop</b> <b><i>vgname</i></b></dt> 
<dd>Clear locks for the VG when it is unused after kill (-k).</dd> 
<dt><b>-E</b>|<b>--gl-enable</b> <b><i>vgname</i></b></dt> 
<dd>Tell lvmlockd to enable the global lock in a sanlock VG.</dd> 
<dt><b>-D</b>|<b>--gl-disable</b> <b><i>vgname</i></b></dt> 
<dd>Tell lvmlockd to disable the global lock in a sanlock VG.</dd> 
<dt><b>-S</b>|<b>--stop-lockspaces</b></dt> 
<dd>Stop all lockspaces.</dd>
</dl> <h2>USAGE</h2>
<dl> 
<dt><b>--info</b></dt> 
<dd>This collects and displays lock state from lvmlockd. The display is primitive, incomplete and will change in future version. To print the raw lock state from lvmlockd, combine this option with --dump|-d.</dd> 
<dt><b>--dump</b></dt> 
<dd>This collects the circular log buffer of debug statements from lvmlockd and prints it.</dd> 
<dt><b>--kill</b></dt> 
<dd>This is run by sanlock when it loses access to the storage holding leases for a VG. It runs the command specified in lvm.conf lvmlockctl_kill_command to deactivate LVs in the VG. If the specified command is successful, locks will be dropped for the VG in lvmlockd (the equivalent of <b>lvmlockctl --drop</b> will be run.) If no command is specified, or the command fails, then the user must intervene to forcefully deactivate LVs in the VG, and if successful, run <b>lvmlockctl --drop</b>. For more, see <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8).</dd> 
<dt><b>--drop</b></dt> 
<dd>This should only be run after a VG has been successfully deactivated following an lvmlockctl --kill command. It clears the stale lockspace from lvmlockd. When lvmlockctl_kill_command is used, the --kill command may run drop automatically. For more, see <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8).</dd> 
<dt><b>--gl-enable</b></dt> 
<dd>This enables the global lock in a sanlock VG. This is necessary if the VG that previously held the global lock is removed. For more, see <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8).</dd> 
<dt><b>--gl-disable</b></dt> 
<dd>This disables the global lock in a sanlock VG. This is necessary if the global lock has mistakenly been enabled in more than one VG. The global lock should be disabled in all but one sanlock VG. For more, see <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8).</dd> 
<dt><b>--stop-lockspaces</b></dt> 
<dd>This tells lvmlockd to stop all lockspaces. It can be useful to stop lockspaces for VGs that the <b>vgchange --lock-stop</b> command can no longer see, or to stop the dlm global lockspace which is not directly stopped by the vgchange command. The wait and force options can be used with this command.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8), <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a></b>(8)</p>
