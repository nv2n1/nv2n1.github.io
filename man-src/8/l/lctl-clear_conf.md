---
title: "lctl-clear_conf(8)"
name: "lctl-clear_conf"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-clear_conf/"
description: "lctl-lcfg_clear – clear filesystem config llog"
---

<p>lctl-lcfg_clear – clear filesystem config llog</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl lcfg_clear</code></td> <td><i>FSNAME</i>|<i>TARGET</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lcfg_clear</b> (alias <b>clear_conf</b>) is run on the MGS node, with the MGS device mounted with the <b>-o nosvc,noclient</b> flags. It cleans up any records marked <i>SKIP</i> from the configuration files stored in the <i>CONFIGS/</i> directory. If a specific <i>TARGET</i> name is given, then the logs for that target (e.g. <i>testfs-MDT0000</i>) are processed. Otherwise, if a filesystem <i>FSNAME</i> is given, then all configuration files for that are cleared. The previous configuration log is backed up on the MGS disk with the suffix <i>'config.timestamp.bak'</i>, such as <i>'testfs-MDT0000.1476454535.bak'</i>.</p> <h2>AVAILABILITY</h2>
<p><b>lctl-lcfg_clear</b> is part of the <b>lustre</b>(7) filesystem package since release 2.11.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-lcfg_erase</b>(8), <b>lctl-lcfg_fork</b>(8), <b>lctl-llog_catlist</b>(8), <b>lctl-llog_clear</b>(8), <b>lctl-llog_print</b>(8), <b>lctl-snapshot-create</b>(8), <b>lctl-snapshot-destroy</b>(8)</p>
