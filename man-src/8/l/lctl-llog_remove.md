---
title: "lctl-llog_remove(8)"
name: "lctl-llog_remove"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-llog_remove/"
description: "lctl-llog_remove – remove one log from catalog or plain log, erase it from disk"
---

<p>lctl-llog_remove – remove one log from catalog or plain log, erase it from disk</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl llog_remove</code></td> <td><b>--log_id</b><i> ID</i> {<i>LOGNAME</i>|<i>FID</i>}</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lctl llog_remove</b> is used to remove log given by <i>ID</i> from the <i>LOGNAME</i> configuration log or the log's <i>FID</i>, typically on the MGS. See <b>lctl-llog_catlist</b>(8) for a list of configuration logs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--log_id</b><i>ID</i></dt> 
<dd>The record <i>ID</i> number to remove, as printed by <b>lctl llog_info</b> for that log.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To remove logid &quot;0xa:0x3:0x0&quot; from the <b>testfs_client</b> conf_param log:</p> <pre><b># lctl llog_remove testfs_client --log_id 0xa:0x3:0x0</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl llog_remove</b> is a subcommand of <b>lctl</b>(8) and is distributed as part of the <b>lustre</b>(7) filesystem package since release 0.6.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-llog_cancel</b>(8), <b>lctl-llog_catlist</b>(8), <b>lctl-llog_info</b>(8), <b>lctl-llog_print</b>(8)</p>
