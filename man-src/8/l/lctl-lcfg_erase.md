---
title: "lctl-lcfg_erase(8)"
name: "lctl-lcfg_erase"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-lcfg_erase/"
description: "lctl-lcfg_erase – erase filesystem config llog"
---

<p>lctl-lcfg_erase – erase filesystem config llog</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl lcfg_erase</code></td> <td>[<b>-h</b>|<b>--help</b>] [<b>-q</b>|<b>--quiet</b>] <i>FSNAME</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lcfg_erase</b> (alias <b>erase_lcfg</b>) permanently erases the configuration for the filesystem named <i>FSNAME</i>. The MGS should be mounted when this command is run. It can be used to remove the backup configuration or delete inactive filesystem (or snapshot) from a shared MGS. It will also erase the persistent parameters that contain <i>FSNAME</i> in their name from the <b>params</b> configuration log. This command must be run on the MGS node with the MGS device mounted.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a brief usage message.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress informational messages about erased parameters.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To erase all configuration logs and persistent params for filesystem <b>testfs</b>, including parameters like <b>mdt.testfs-MDT0000.hsm_control</b>:</p> <pre><b>mgs# lctl lcfg_erase testfs</b>
</pre> <p>To check the available configuration logs and configuration parameters that will be erased, run the following commands on the MGS node:</p> <pre><b>mgs# lctl llog_catlist | grep testfs</b>
<b>mgs# lctl llog_print params | grep testfs</b></pre>  <h2>AVAILABILITY</h2>
<p><b>lctl-lcfg_erase</b> is part of the <b>lustre</b>(7) filesystem package since release 2.10.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-lcfg_clear</b>(8), <b>lctl-lcfg_fork</b>(8), <b>lctl-llog_catlist</b>(8), <b>lctl-llog_print</b>(8), <b>lctl-snapshot-create</b>(8), <b>lctl-snapshot-destroy</b>(8)</p>
