---
title: "lctl-del_ost(8)"
name: "lctl-del_ost"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-del_ost/"
description: "lctl-del_ost – permanently delete OST records"
---

<p>lctl-del_ost – permanently delete OST records</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl del_ost</code></td> <td>[<b>--dryrun</b>] <b>--target</b> <i>OST_LABEL</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lctl del_ost</b> cancels the config records for an OST specified by <i>OST_LABEL</i> to permanently forget about it. It should be run on the MGS and will search for the specified OST in the Lustre configuration log files for all MDTs and clients. If <b>--dryrun</b> is not specified, it will modify the configuration log files to permanently disable the OST records. Newly mounted MDTs and clients will not process deleted OSTs anymore. This method allows to permanently remove OSTs on a live filesystem without the use of --writeconf with <b>tunefs.lustre</b>(8).</p>
<p>Before using this command, you probably want to migrate file objects still on the OST by using <b><a href="/docs/linux/man/1-lfs-migrate/">lfs-migrate</a></b>(1) and make sure that there are no remaining file objects on the OST by using <b><a href="/docs/linux/man/1-lfs-find/">lfs-find</a></b>(1) which can find files by OST index. It is then recommended to first deactivate the OST using <b>lctl</b>(8) with:</p>
<p><b># lctl conf_param lustre-OST0001.osc.active=0</b></p><p>and finally use <b>lctl del_ost</b> to remove it from the configuration logs.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--dryrun</b></dt> 
<dd>An option provided so that the system administrator can see which records would have been cancelled, but without actually cancelling them. When deleting OST records, it is recommended to first use this option and check that there are no errors.</dd> 
<dt><b>-t</b>, <b>--target</b></dt> 
<dd>This option is required and used to specify the OST label to permanently delete from the records. The target label should be of the form <b>fsname-OST0a19</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<pre><b># lctl --device MGS del_ost --target lustre-OST0001</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl del_ost</b> is a subcommand of <b>lctl</b>(8) and is distributed as part of the <b>lustre</b>(7) filesystem package since release 2.11.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lfs-find/">lfs-find</a></b>(1), <b><a href="/docs/linux/man/1-lfs-migrate/">lfs-migrate</a></b>(1), <b>lustre</b>(7), <b>lctl</b>(8), <b>lctl-llog_cancel</b>(8), <b>tunefs.lustre</b>(8),</p>
