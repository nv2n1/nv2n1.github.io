---
title: "ocfs2_hb_ctl(8)"
name: "ocfs2_hb_ctl"
section: "8"
letter: "o"
url: "/docs/linux/man/8-ocfs2_hb_ctl/"
description: "ocfs2_hb_ctl – Starts and stops the O2CB local heartbeat on a given device."
---

<p>ocfs2_hb_ctl – Starts and stops the <i>O2CB</i> <b>local</b> heartbeat on a given device.</p> <h2>SYNOPSIS</h2>
<pre><code>ocfs2_hb_ctl -S -d device service
ocfs2_hb_ctl -S -u uuid service
ocfs2_hb_ctl -K -d device service
ocfs2_hb_ctl -K -u uuid service
ocfs2_hb_ctl -I -d device
ocfs2_hb_ctl -I -u uuid
ocfs2_hb_ctl -P -d device [-n io_priority]
ocfs2_hb_ctl -P -u uuid [-n io_priority]
ocfs2_hb_ctl -h</code></pre><h2>DESCRIPTION</h2>
<p><b>ocfs2_hb_ctl</b> starts and stops <b>local</b> heartbeat on a <i>OCFS2</i> device. <b>Users are strongly urged not to use this tool directly</b>. It is automatically invoked by <b>mount.ocfs2(8)</b> and other tools that require heartbeat notifications.</p>
<p>This utility only operates in the <b>local</b> heartbeat mode. It fails silently when run in <b>global</b> heartbeat mode. More information on the heartbeat modes can be found in <b><a href="/docs/linux/man/7-o2cb/">o2cb</a>(7)</b>.</p>
<p>The tools accepts devices to be specified by its name or its uuid. Service denotes the application that is requesting the heartbeat notification.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-S</b></dt> 
<dd>Starts the heartbeat.  </dd> 
<dt><b>-K</b></dt> 
<dd>Stops the heartbeat.  </dd> 
<dt><b>-I</b></dt> 
<dd>Prints the heartbeat reference counts for that heartbeat region.  </dd> 
<dt><b>-d</b></dt> 
<dd>Specify region by device name.  </dd> 
<dt><b>-u</b></dt> 
<dd>Specify region by device uuid.  </dd> 
<dt><b>-n</b></dt> 
<dd>Adjust IO priority for the heartbeat thread. This option calls the <b>ionice</b> tool to set its IO scheduling class to realtime with scheduling class data as provided. This option is usable only with the <b>O2CB</b> cluster stack.  </dd> 
<dt><b>-h</b></dt> 
<dd>Displays help and exit.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mount.ocfs2(8)</b> <b><a href="/docs/linux/man/7-o2cb/">o2cb</a>(7)</b> <b>o2cb(8)</b> <b>o2cb.sysconfig(5)</b> <b>ocfs2.cluster.conf(5)</b> <b>o2cluster(8)</b></p>
 <h2>AUTHORS</h2>
<p>Oracle Corporation</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2004, 2012 Oracle. All rights reserved.</p>
