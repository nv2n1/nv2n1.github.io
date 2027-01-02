---
title: "lctl-set_param(8)"
name: "lctl-set_param"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-set_param/"
description: "lctl-set_param – Lustre tunable parameter setting utility"
---

<p>lctl-set_param – Lustre tunable parameter setting utility</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl set_param</code></td> <td>[<b>--client</b>|<b>-C</b>[<i>FSNAME</i>]] [<b>--delete</b>|<b>-d</b>] [<b>--file</b>|<b>-F</b>] [<b>--no-name</b>|<b>-n</b>] [<b>--module</b>|<b>-o</b>] [<b>--permanent</b>|<b>-P</b>] [<b>--threads</b>|<b>-t</b>[<i>THREAD_COUNT</i>]] <i>PARAMETER</i>=<i>VALUE</i> ...</td> </tr>
</table><table> <tr> <td><code>lctl set_param -F</code></td> <td><i>FILENAME</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Set the value of the named Lustre or LNet <i>PARAMETER</i> to <i>VALUE</i> on the local node, or permanently on the MGS for the whole filesystem. Parameter names consist of one or more components, separated by a '.' (period). Each component may be specified by plain text or with a wildcard in the <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) format, typically using '<b>*</b>' to match all named instances of the given parameter. When wildcards are used, more than one parameter may match and be changed, simplifying configuration for large filesystems with many instances of a device. Parameters are often, but not always, of the form <i>OBD_NAME.OBD_INSTANCE.PARAMETER_NAME</i>, where <i>OBD_NAME</i> is one of the OBD object types, like <b>ldlm</b>, <b>llite</b>, <b>lmv</b>, <b>lov</b>, <b>mdc</b>, <b>osc</b>, etc., and <i>OBD_INSTANCE</i> is the name of a Lustre device, like <b>testfs-OST0000</b>, but may be a specific component, or contain wildcards to match some or all device instances. Parameters can only be modified by the root user for security reasons.</p> <h2>OPTIONS</h2>
<p>The various options supported by <b>lctl get_param</b> are listed and explained below:</p>
<dl> 
<dt><b>-C</b>, <b>--client</b></dt> 
<dd>Instead of setting the parameter once, write the parameter to the <b>/etc/lustre/mount.client.params</b> config file on the local node. On all future Lustre client mounts <b>on only that node</b> those parameters will be set on the local node. If <i>FSNAME</i> was specified, the parameters will be instead written to the filesystem-specific <b>/etc/lustre/mount.</b><i>FSNAME</i><b>.params</b> config file on the local node. The filesystem specific params will be set only when that filesystem is mounted on that local node and will override the more generic client mount parameters from the <b>/etc/lustre/mount.client.params</b> file or permanent parameters from the MGS.</dd> 
<dt><b>-d</b>, <b>--delete</b></dt> 
<dd>Remove the permanent setting (only for filesystem-wide parameters set with <b>-P</b> on the MGS or with <b>-C</b> on the local node).</dd> 
<dt><b>-F</b>, <b>--file</b></dt> 
<dd>Set parameters from <i>FILENAME</i> instead of from the command-line. The contents of <i>FILENAME</i> is YAML format, created by the output from running '<b>lctl llog_print</b> <i>FSNAME</i><b>-client</b>', or from any other valid llog configuration log as listed by '<b>lctl llog_catlist</b>'.</dd> 
<dt><b>-n</b>, <b>--no-name</b></dt> 
<dd>Disable printing of the parameter name after setting it.</dd> 
<dt><b>-o</b>, <b>--module</b></dt> 
<dd>Allow module parameters to be visible to the <b>lctl set_param</b> command. The module parameters will be set on the local node at module load time.</dd> 
<dt><b>-P</b>, <b>--permanent</b></dt> 
<dd>Set <i>PARAMETER</i> permanently in the MGS configuration log for <b>all</b> mountpoints using the MGS where the command is run, both now and in the future. To limit wildcard <i>PARAMETER</i> matching to specific filesystems or parameters, itvis preferred that <i>PARAMETER</i> contains a suitably-specific expression for the <i>OBD_NAME</i> and <i>OBD_INSTANCE</i>, such as the <b>FSNAME</b> and/or specific target name.</dd> 
<dt><b>-t</b>, <b>--threads</b> [<b><i>THREAD_COUNT</i>]</b></dt> 
<dd>Spawn threads to set multiple parameters in parallel, optionally specifying the maximum number of threads to run (with no space between <b>-t</b> and <i>THREAD_COUNT</i>). Without this option the specified parameter(s) are set serially. If <b>lctl</b> was compiled without pthread support, a warning message will be printed and parameters will be set serially. If <b>-t</b> is specified without any argument, it runs up to 8 threads by default.</dd>
</dl> <h2>BASH COMPLETION</h2>
<p>This command supports <b>bash-completion</b>(1) for tab completion of parameter names available on the local node, with suitable shell and package installation. This can greatly simplify finding which parameters are available, instead of running <b>lctl-list_param</b>(8) repeatedly. To list long options (more descriptive and easily understood) type '<b>--TAB</b>', and to list short options type '<b>-TAB</b>'.</p> <h2>EXAMPLES</h2>
<p>Set two parameters temporarily on the local node:</p> <pre><b>client# lctl set_param jobid_name=%H:%e:%u debug_mb=1024</b>
jobid_name=%H:%e:%u
debug_mb=1024
</pre> <p>Set two parameters, but don't print parameter names with the values:</p> <pre><b>client# lctl set_param -n jobid_name=%H:%e:%u debug_mb=1024</b>
%H:%e:%u
1024
</pre> <p>Run two parallel threads to set parameters that may do a lot of work:</p> <pre><b>client# lctl set_param -t2 ldlm.namespaces.*osc*.lru_size=clear</b>
ldlm.namespaces.fsname-OST0001-osc-MDT0000.lru_size=clear
ldlm.namespaces.fsname-OST0000-osc-MDT0000.lru_size=clear
</pre> <p>Permanently set a parameter with a wildcard in the MGS config llog:</p> <pre><b>mgs# lctl set_param -P osc.testfs-OST*.max_dirty_mb=512</b>
osc.testfs-OST0000-osc-ffff8803c9c0f000.max_dirty_mb=512
osc.testfs-OST0001-osc-ffff8803c9c0f000.max_dirty_mb=512
osc.testfs-OST0002-osc-ffff8803c9c0f000.max_dirty_mb=512
osc.testfs-OST0003-osc-ffff8803c9c0f000.max_dirty_mb=512
osc.testfs-OST0004-osc-ffff8803c9c0f000.max_dirty_mb=512
</pre> <p>Permanently set <b>osc.testfs-*.max_dirty_mb=2000</b> when mounting 'testfs' and <b>osc.testfs-*.max_dirty_mb=1024</b> for other Lustre mountpoints on this client node:</p> <pre><b>client# lctl set_param -C=test_fs osc.testfs-*.max_dirty_mb=2000</b>
<b>client# lctl set_param -C osc.*.max_dirty_mb=1024</b></pre> 
<p>Backup the '<b>params</b>' configuration log, and then restore it (at some later time):</p> <pre><b>mgs# lctl llog_print params &gt; /home/admin/params.yaml</b>
[ params log is erased, not shown here ]
<b>mgs# lctl set_param -F /home/admin/params.yaml</b></pre>  <h2>AVAILABILITY</h2>
<p><b>lctl set_param</b> is part of the <b>lustre</b>(7) filesystem package since release 1.7.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl</b>(8), <b>lctl-find_param</b>(8), <b>lctl-get_param</b>(8), <b>lctl-help_param</b>(8), <b>lctl-list_param</b>(8), <b>lctl-llog_catlist</b>(8), <b>lctl-llog_print</b>(8)</p>
