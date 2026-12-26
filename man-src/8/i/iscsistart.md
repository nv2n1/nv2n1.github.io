---
title: "iscsistart(8)"
name: "iscsistart"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iscsistart/"
description: "iscsistart – iSCSI boot tool"
---

<p>iscsistart – iSCSI boot tool</p> <h2>SYNOPSIS</h2>
<pre><code>iscsistart [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>iscsistart</b> will start a session using the settings passed in, or using the iBFT or Open Firmware [OF] boot information. This program should not be run to manage sessions. Its primary use is to start sessions used for iSCSI root boot.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>[-c|--config=]<i>config-file</i></b></dt> 
<dd>Read configuration from <i>config-file</i> rather than the default <i>/etc/iscsi/iscsid.conf</i> file.</dd> 
<dt><b>[-i|--initiatorname=]<i>name</i></b></dt> 
<dd>Set InitiatorName to name (Required if not using iBFT or OF)</dd> 
<dt><b>[-t|--targetname=]<i>name</i></b></dt> 
<dd>Set TargetName to name (Required if not using iBFT or OF)</dd> 
<dt><b>[-g|--tgpt=]<i>N</i></b></dt> 
<dd>Set target portal group tag to N (Required if not using iBFT or OF)</dd> 
<dt><b>[-a|--address=]<i>A.B.C.D</i></b></dt> 
<dd>Set IP address to A.B.C.D (Required if not using iBFT or OF)</dd> 
<dt><b>[-p|--port=]<i>N</i></b></dt> 
<dd>Set port to N (Optional. Default 3260)</dd> 
<dt><b>[-u|--username=]<i>N</i></b></dt> 
<dd>Set username to N (Optional)</dd> 
<dt><b>[-w|--password=]<i>N</i></b></dt> 
<dd>Set password to N (Optional)</dd> 
<dt><b>[-U|-username_in=]<i>N</i></b></dt> 
<dd>Set incoming username to N (Optional)</dd> 
<dt><b>[-W|--password_in=]<i>N</i></b></dt> 
<dd>Set incoming password to N (Optional)</dd> 
<dt><b>[-d|--debug=]<i>debug_level</i></b></dt> 
<dd>Print debugging information</dd> 
<dt><b>[-b|--fwparam_connect]</b></dt> 
<dd>Create a session to the target using the iBFT or OF info</dd> 
<dt><b>[-N|--fwparam_network]</b></dt> 
<dd>Bring up the network as specified by iBFT or OF</dd> 
<dt><b>[-f|--fwparam_print]</b></dt> 
<dd>Print the iBFT or OF info to STDOUT</dd> 
<dt><b>[-P|--param=]<i>NAME=VALUE</i></b></dt> 
<dd>Set the parameter with the name NAME to VALUE. NAME is one of the settings in the node record or iscsid.conf. Multiple params can be passed in.</dd> 
<dt><b>[-h|--help]</b></dt> 
<dd>Display this help and exit</dd> 
<dt><b>[-v|--version]</b></dt> 
<dd>Display version and exit   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-iscsiadm/">iscsiadm</a></b>(8)</p>
 <h2>AUTHORS</h2>
<p>Open-iSCSI project &lt;http://www.open-iscsi.com/&gt; <br/> Mike Christie &lt;mchristi@redhat.com&gt;</p>
