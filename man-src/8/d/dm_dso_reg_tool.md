---
title: "dm_dso_reg_tool(8)"
name: "dm_dso_reg_tool"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dm_dso_reg_tool/"
description: "dmevent_tool – A utility used to load a DSO into dmeventd and (un)register devices with it for monitoring"
---

<p><code>dmevent_tool</code> &#8211; A utility used to load a DSO into dmeventd and (un)register devices with it for monitoring</p>
<h2>Synopsis</h2>
<p>dmevent_tool -[Vhmru] {RAID device name} {DSO Name}<br/>
&nbsp;</p>
<h2>Description</h2>
<p>dmevent_tool is a userspace utility used to register/unregister DSOs with the daemon dmeventd. If used with the <code>-m</code> command line parameter users can display all of the actively dmeventd monitored devices. </p>
<h2>Options</h2>
<dl>
<dt>-V Show version of dmevent_tool</dt>
</dl>
<p> -{h/?} Show this help information </p>
<p> -m[r|u] List all currently active device mapper devices<br/>
&nbsp;&nbsp;and their current status with dmeventd<br/>
&nbsp;&nbsp;for registered&nbsp;(-r)/unregistered&nbsp;(-m)&nbsp;devices<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Syntax: dmevent_tool -m[u|r] </p>
<p> -a[r|u] Same as -m, but for devices with UUID only!<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Syntax: dmevent_tool -a[u|r] </p>
<p> -r Register a device with dmeventd<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Syntax: dmevent_tool -r&nbsp;&lt;device name&gt;&nbsp;&lt;path to DSO library&gt;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Example: dmevent_tool -r isw_abcdeh_Volume0 libdmraid-events.so </p>
<p> -u Unregister a device with dmeventd<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Syntax: dmevent_tool -u&nbsp;&lt;device name&gt;&nbsp;[&lt;path to DSO library&gt;]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Example: dmevent_tool -u isw_abcdefgh_Volume0</p>
<h2>Examples</h2>
<p><code>dmevent_tool -m</code> is used to display all of the actively monitored devices </p>
<p>&nbsp;dmevent_tool -m<br/>
&nbsp;Device Name: isw_defeaigdde_Volume0_dmraid00<br/>
&nbsp;&nbsp;Registered DSO:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;libdmraid-events.so<br/>
&nbsp;&nbsp;UUID:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;isw_defeaigdde_Volume0_dmraid00<br/>
&nbsp;&nbsp;status:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Active<br/>
&nbsp;&nbsp;major device&nbsp;#:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;253<br/>
&nbsp;&nbsp;minor device&nbsp;#:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0<br/>
&nbsp;&nbsp;read only device:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;No<br/>
&nbsp;&nbsp;number of recorded kernel events: 0<br/>
&nbsp;&nbsp;SATA drives in this volume group:&nbsp;/dev/sdb&nbsp;/dev/sdc<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt><br/>
 <code>dmevent_tool -r</code> is used to register a volume group device with dmeventd </p>
<p>&nbsp;dmevent_tool -r isw_defeaigdde_Volume0_dmraid00 libdmraid-events.so <code>dmevent_tool -u</code> is used to unregister a volume group from dmeventd </p>
<p>&nbsp;dmevent_tool -u isw_defeaigdde_Volume0_dmraid00 </p>
<h2>Diagnostics</h2>
<p>dmevent_tool returns an exit code of 0 for success or 1 for error.</p>
<h2>Author</h2>
<p>Brian Wood &lt;brian.j.wood [at] intel.com&gt;</p>
