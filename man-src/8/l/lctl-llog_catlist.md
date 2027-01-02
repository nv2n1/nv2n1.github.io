---
title: "lctl-llog_catlist(8)"
name: "lctl-llog_catlist"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-llog_catlist/"
description: "lctl-llog_catlist – list Lustre configuration log files"
---

<p>lctl-llog_catlist – list Lustre configuration log files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl llog_catlist</code></td> <td>[<b>--device</b> <i>device</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lctl llog_catlist</b> is used to list the configuration log files on the MGS, or other target. This is useful to find the names of all the configuration files available. The <i>FSNAME</i>-client logs contains configuration records for the client nodes, the <i>FSNAME</i>-MDT<i>XXXX</i> logs contain records for the MDT(s), the <i>FSNAME</i>-OST<i>XXXX</i> logs contain records for the OSTs. The <b>lctl conf_param</b> parameters are stored in these log files for the specified filesystem. The <b>params</b> log file contains the <b>lctl set_param -P</b> parameters for all filesystems serviced by this MGS.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--device</b><i> device</i></dt> 
<dd>The <i>device</i> to be used. By default MGS device is used for this operation.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To list all of the configuration logs on the MGS:</p> <pre><b># lctl llog_catlist</b>
config_log: testfs-OST0000
config_log: testfs-MDT0000
config_log: testfs-OST0001
config_log: testfs-client
config_log: params
</pre> <p>To list all of the recovery llog files on the MGS:</p> <pre><b># lctl --device testfs-MDT0000 llog_catlist</b>
catalog_log: [0x5:0x1:0x0]:0
catalog_log: [0x6:0x1:0x0]:0
catalog_log: [0x7:0x1:0x0]:0
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl llog_catlist</b> is a subcommand of <b>lctl</b>(8) and is distributed as part of the <b>lustre</b>(7) filesystem package since release 0.9.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-llog_cancel</b>(8), <b>lctl-llog_info</b>(8), <b>lctl-llog_print</b>(8)</p>
