---
title: "lctl-fork_lcfg(8)"
name: "lctl-fork_lcfg"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-fork_lcfg/"
description: "lctl-lcfg_fork – duplicate and rename filesystem config llog"
---

<p>lctl-lcfg_fork – duplicate and rename filesystem config llog</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl lcfg_fork</code></td> <td><i>FSNAME NEWNAME</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lcfg_fork</b> (alias <b>fork_lcfg</b>) generates a new Lustre configuration llog for a filesystem named <i>NEWNAME</i> based on the existing Lustre filesystem configuration for <i>FSNAME</i>. It is not simply a copy of <i>FSNAME</i> to new configuration files named <i>NEWNAME</i>, but rather it also replaces all instances of <i>FSNAME</i> in the configuration with <i>NEWNAME</i> as the filesystem name. It can be used to backup the system configuration, or generate configuration for the snapshot that has the same configuration as the original filesystem but with different filesystem names.</p> <h2>AVAILABILITY</h2>
<p><b>lctl-lcfg_fork</b> is part of the <b>lustre</b>(7) filesystem package since release 2.10.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-lcfg_clear</b>(8), <b>lctl-lcfg_erase</b>(8), <b>lctl-llog_catlist</b>(8), <b>lctl-snapshot-create</b>(8), <b>lctl-snapshot-destroy</b>(8)</p>
