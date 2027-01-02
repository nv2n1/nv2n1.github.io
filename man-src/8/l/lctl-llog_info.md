---
title: "lctl-llog_info(8)"
name: "lctl-llog_info"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-llog_info/"
description: "lctl-llog_info – print information about a Lustre configuration log"
---

<p>lctl-llog_info – print information about a Lustre configuration log</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl llog_info</code></td> <td><i>LOGNAME</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lctl llog_info</b> is used to print information about the configuration log given by <i>LOGNAME</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>LOGNAME</i></dt> 
<dd>The name of the configuration log, in the form <i>FSNAME</i>-<i>TARGET</i>, like <b>testfs-client</b>or<b>lustrefs-MDT0000</b>. See <b>lctl-llog_catlist</b>(8) for a list of configuration logs.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To print all of the records from the testfs-client configuration log:</p> <pre><b># lctl llog_info testfs-client</b>
logid:            [0x4:0xa:0x0]:0
flags:            4 (plain)
records_count:    48
last_index:       47
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl llog_info</b> is a subcommand of <b>lctl</b>(8) and is distributed as part of the <b>lustre</b>(7) filesystem package since release 0.10.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-llog_cancel</b>(8), <b>lctl-llog_catlist</b>(8), <b>lctl-llog_print</b>(8)</p>
