---
title: "lctl-llog_cancel(8)"
name: "lctl-llog_cancel"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-llog_cancel/"
description: "lctl-llog_cancel – cancel a record in a Lustre log file"
---

<p>lctl-llog_cancel – cancel a record in a Lustre log file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl llog_cancel</code></td> <td><b>--log_idx</b> <i>INDEX</i> <i>LOGNAME</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lctl llog_cancel</b> is used to cancel the configuration record given by <i>INDEX</i> from the <i>LOGNAME</i> configuration log, typically on the MGS. This is useful if a persistent configuration record was set incorrectly or is no longer needed. Note that cancelling a record does not &quot;undo&quot; any effect it had on currently mounted clients, it only prevents the record from being seen in the future. See <b>lctl-llog_catlist</b>(8) for a list of configuration logs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--log_idx</b><i> INDEX</i></dt> 
<dd>The record <i>INDEX</i> number to cancel, as printed by <b>lctl llog_print</b> for that log.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To cancel record 15 from the <b>testfs-client</b> conf_param log:</p> <pre><b># lctl llog_cancel --log_idx=15 testfs-client</b>
</pre> <p>To cancel record 22 from the <b>params</b> set_param log:</p> <pre><b># lctl llog_cancel --log_idx=22 params</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl llog_cancel</b> is a subcommand of <b>lctl</b>(8) and is distributed as part of the <b>lustre</b>(7) filesystem package since release 0.10.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-llog_catlist</b>(8), <b>lctl-llog_info</b>(8), <b>lctl-llog_print</b>(8)</p>
