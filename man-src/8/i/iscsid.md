---
title: "iscsid(8)"
name: "iscsid"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iscsid/"
description: "iscsid – Open-iSCSI daemon"
---

<p>iscsid – Open-iSCSI daemon</p> <h2>SYNOPSIS</h2>
<pre><code>iscsid [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>iscsid</b> implements the control path of iSCSI protocol, plus some management facilities. For example, the daemon could be configured to automatically re-start discovery at startup, based on the contents of persistent iSCSI database.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>[-c|--config=]<i>config-file</i></b></dt> 
<dd>Read configuration from <i>config-file</i> rather than the default <i>/etc/iscsi/iscsid.conf</i> file.</dd> 
<dt><b>[-i|--initiatorname=]<i>iname-file</i></b></dt> 
<dd>Read initiator name from <i>iname-file</i> rather than the default <i>/etc/iscsi/initiatorname.iscsi</i> file.</dd> 
<dt><b>[-f|--foreground]</b></dt> 
<dd>run <b>iscsid</b> in the foreground. Implies <b>--no-pid-file</b>.</dd> 
<dt><b>[-d|--debug=]</b><i>debug_level</i></dt> 
<dd>print debugging information. Valid values for debug_level are 0 to 8.</dd> 
<dt><b>[-u|--uid=]</b><i>uid</i></dt> 
<dd>run under user ID <i>uid</i> (default is the current user ID).</dd> 
<dt><b>[-g|--gid=]</b><i>gid</i></dt> 
<dd>run under user group ID <i>gid</i> (default is the current user group ID).</dd> 
<dt><b>[-n|--no-pid-file]</b></dt> 
<dd>do not write a process ID file. Conflicts with the <b>--pid=</b> option.</dd> 
<dt><b>[-p|--pid=]</b><i>pid-file</i></dt> 
<dd>write process ID to <i>pid-file</i> rather than the default <i>/run/iscsid.pid</i>. Conflicts with the <b>--no-pid-file</b> option.</dd> 
<dt><b>[-h|--help]</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>[-v|--version]</b></dt> 
<dd>display version and exit.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/iscsi/iscsid.conf</dt> 
<dd>The configuration file read by <b>iscsid</b> and <b>iscsiadm</b> on startup.</dd> 
<dt>/etc/iscsi/initiatorname.iscsi</dt> 
<dd>The file containing the iSCSI initiatorname and initiatoralias read by <b>iscsid</b> and <b>iscsiadm</b> on startup.</dd> 
<dt>/var/lib/iscsi/nodes</dt> 
<dd>Open-iSCSI persistent configuration database  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-iscsiadm/">iscsiadm</a></b>(8)</p>
 <h2>AUTHORS</h2>
<p>Open-iSCSI project &lt;http://www.open-iscsi.com/&gt; <br/> Alex Aizman &lt;itn780@yahoo.com&gt; <br/> Dmitry Yusupov &lt;dmitry_yus@yahoo.com&gt;</p>
