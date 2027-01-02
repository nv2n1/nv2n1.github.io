---
title: "lustre_rmmod(8)"
name: "lustre_rmmod"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lustre_rmmod/"
description: "lustre_rmmod – remove Lustre modules from the kernel"
---

<p>lustre_rmmod – remove Lustre modules from the kernel</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lustre_rmmod</code></td> <td>[<b>-d</b>|<b>--debug-kernel</b>] [<b>-h</b>|<b>--help</b>] [<b>-w</b>|<b>--wait</b> <i>SECONDS</i>] [<i>MODULE</i> ...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lustre_rmmod</b> calls the <b><a href="/docs/linux/man/8-rmmod/">rmmod</a></b>(8) utility to unload all of the Lustre kernel modules in the correct order to handle dependencies between them. This is useful/necessary when upgrading the kernel modules to ensure that the newly-installed modules are used for mounting the filesystem. Otherwise, if the system was not rebooted or modules unloaded before remounting, it is possible that old modules are used.</p>
<p>If one or more <i>MODULE</i> arguments is given on the command line, then all dependencies of the specified module(s) as well as the module itself are unloaded. If no module is specified, then all Lustre kernel modules are unloaded.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--debug-kernel</b></dt> 
<dd>Dump the Lustre kernel debug log using <b>lctl-debug_kernel</b>(8) before unloading the last module. This allows capturing full debug traces in case of issues during cleanup, or when tracing memory leaks.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a usage message and exit.</dd> 
<dt><b>-w</b>, <b>--wait</b> <i>SECONDS</i></dt> 
<dd>Wait up to <i>SECONDS</i> seconds, total, for OBD devices to be cleaned up (according to <b>lctl-device_list</b>(8)) before trying to unload the modules, to allow asynchronous device cleanup actions to complete after <b><a href="/docs/linux/man/8-umount/">umount</a></b>(8) returns. If <i>SECONDS</i> is <b>0</b>, no devices are configured, or <b>lctl</b> returns an error, then there is no further wait before module unload.</dd>
</dl> <p>An empty device list does not itself guarantee that a module's reference count has reached zero, since some modules may briefly retain a reference after the last device disappears. If unloading a module fails, the remainder of the <i>SECONDS</i> budget is used to poll the module's reference count and retry the unload once it reaches zero, rather than failing immediately.</p> <h2>AVAILABILITY</h2>
<p><b>lustre_rmmod</b> is part of the <b>lustre</b>(7) filesystem package since release 1.6.0</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lctl-debug_kernel</b>(8), <b>lctl-device_list</b>(8), <b><a href="/docs/linux/man/8-rmmod/">rmmod</a></b>(8), <b><a href="/docs/linux/man/8-umount/">umount</a></b>(8)</p>
