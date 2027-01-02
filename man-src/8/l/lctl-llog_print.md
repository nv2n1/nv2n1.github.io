---
title: "lctl-llog_print(8)"
name: "lctl-llog_print"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-llog_print/"
description: "lctl-llog_print – print the content of a configuration log"
---

<p>lctl-llog_print – print the content of a configuration log</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl llog_print</code></td> <td>[<b>--start</b> <i>START_INDEX</i>] [<b>--end</b> <i>END_INDEX</i>] <i>LOGNAME</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lctl llog_print</b> is used to dump the contents of the <i>LOGNAME</i> configuration log on the MGS in YAML format. This is useful for debugging configuration problems and to list any permanent configuration options saved via <b>lctl conf_param</b> on the MGS. The <b>lctl llog_catlist</b> command can be used to list the different configuration logs, and the <b>lctl llog_cancel</b> command can be used to cancel configuration records.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--end</b><i> END_INDEX</i></dt> 
<dd>Stop printing records at <i>END_INDEX</i>. <i>END_INDEX</i> is the last record number in the config log to dump, including the specified index number.</dd> 
<dt><b>--start</b><i> START_INDEX</i></dt> 
<dd>Start printing records at <i>START_INDEX</i>. <i>START_INDEX</i> is the first record number in the config log to dump. Note that deactivated records and comment records will not be printed.</dd> 
<dt><i>LOGNAME</i></dt> 
<dd>The name of the configuration log, in the form <i>FSNAME</i>-<i>TARGET</i>, like <b>testfs-client</b> or <b>lustrefs-MDT0000</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To print the configuration records from the <b>testfs-client</b> logfile, and save it to a file for later restoration by <b>lctl-set_param</b>(8):</p> <pre><b># lctl llog_print testfs-client | tee /root/testfs-client.yaml</b>
- { index: 3, event: attach, device: testfs-clilov, type: lov,
    UUID: testfs-clilov_UUID }
- { index: 6, event: setup, device: testfs-clilov, UUID: }
- { index: 9, event: attach, device: testfs-clilmv, type: lov,
    UUID: testfs-clilmv_UUID }
- { index: 12, event: setup, device: testfs-clilmv, UUID: }
- { index: 15, add_uuid: nid: 10.211.55.6@tcp(0x200000ad33706),
    node: 10.211.55.6@tcp }
:
</pre> <p>To print the first 10 <b>set_param -P</b> records from <b>params:</b></p> <pre><b># lctl llog_print --end=10 params</b>
- { index: 2, event: set_param, device: general, parameter: osc.*.max_dirty_mb, value: 32 }
- { index: 4, event: set_param, device: general, parameter: osc.*.checksum_type, value: crc32c }
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl llog_print</b> is a subcommand of <b>lctl</b>(8) and is distributed as part of the <b>lustre</b>(7) filesystem package since release 0.10.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-llog_cancel</b>(8), <b>lctl-llog_catlist</b>(8), <b>lctl-llog_info</b>(8), <b>lctl-set_param</b>(8)</p>
