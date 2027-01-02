---
title: "runit-shutdown(8)"
name: "runit-shutdown"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runit-shutdown/"
description: "shutdown, reboot, poweroff – poweroff or reboot the system"
---

<p>shutdown, reboot, poweroff – poweroff or reboot the system</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/shutdown [-h] [-r] [-f] [-F] [now]
/usr/sbin/reboot [-w] [-f] [-n]
/usr/sbin/halt [-w] [-f] [-n]
/usr/sbin/poweroff [-w] [-f] [-n]</code></pre><h2>DESCRIPTION</h2>
<p><b>Shutdown</b> is a program to poweroff or reboot the system that maintains some compatibility with original SysV-init halt, poweroff, reboot and shutdown programs. These programs are expected by some initscripts, graphical desktop environments and tools like acpi. <br/> When called as shutdown, halt or poweroff without options, <b>runit(8)</b> is told to shutdown the system and poweroff. <br/> When called as reboot <b>runit(8)</b> is told to reboot the system. <br/> When <b>runit(8)</b> is not the current init system this program sends data in the appropriate format to perform the requested action to the initctl pipe, if it exists.</p> <h2>SHUTDOWN OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Shutdown the system and poweroff; this is the default. Actually this option is ignored and can be omitted, it is maintained only for backward compatibility with Sysv's shutdown.  </dd> 
<dt><b>-r</b></dt> 
<dd>Reboot the system instead of poweroff.  </dd> 
<dt><b>-f</b></dt> 
<dd>Write a <b>/fastboot</b> flag file. The program or the scripts responsible for the system boot task can test for this file when the system comes up again and decide to skip fsck. The program or the scripts that perform the boot task also need to take care of the removal of the flag file.  </dd> 
<dt><b>-F</b></dt> 
<dd>Write a <b>/forcefsck</b> flag file. The program or the scripts responsible for the system boot task can test for this file when the system comes up again and decide to run fsck with a 'force' flag. The program or the scripts that perform the boot task also need to take care of the removal of the flag file.  </dd>
</dl><p>The original Sysv shutdown implementation required a <b>time</b> parameter for shutdown and allowed for an optional <b>shutdown message.</b> The runit shutdown program does not support extra arguments after the options; if a <b>time</b> parameter other than 'now' is given, shutdown will exit with an error. To retain compatibility with acpi, -H, -P flags and shutdown messages are ignored and shutdown will continue without errors (see #1087001).</p>

 <h2>HALT OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>Invoke sync(), then force an unsafe reboot or poweroff immediately without signaling the init system. This will likely result in an unclean shutdown and can cause data loss or corruption. When runit is init, this option is a No-Op and all other options are ignored. See #899246  </dd> 
<dt><b>--force</b></dt> 
<dd>Invoke sync(), then force an unsafe reboot or poweroff immediately without signaling the init system. This will likely result in an unclean shutdown and can cause data loss or corruption. This option works regardless of the running init system.  </dd> 
<dt><b>-w, --wtmp-only</b></dt> 
<dd>Try to write a shutdown wtmp entry in <b><a href="/docs/linux/man/8-wtmpdb/">wtmpdb</a>(8)</b> database; if <b>/usr/bin/wtmpdb</b> program is not found or not executable, a warning is printed instead.  </dd> 
<dt><b>-n</b></dt> 
<dd>Write a <b>/etc/runit/nosync</b> flag file. If this file exists runit does not invoke sync() before reboot or poweroff. The <b>/etc/runit/nosync</b> flag file is also checked when this program is called with <b>-f</b> or <b>--force</b>  </dd>
</dl><p>Any other option given is ignored except that a warning is printed.</p>
 <h2>SWITCHING FORM OTHER INIT SYSTEMS</h2>
<p>This program maintains a compatibility layer with SysV-init's initctl pipe according to the spec described in SysV-init's initctl(5). This allow one to reboot the system when switching from another init to runit-init. <br/> Currently only switching from systemd and SysV-init is tested but any other init system that maintains an initctl pipe compatible with SysV's one should work.</p>
 <h2>BUGS</h2>
<p>Combining flags, like <b>halt -wf</b> is not supported, all merged short options will be ignored.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-init/">init</a></b>(8)</p>
