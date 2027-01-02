---
title: "lctl(8)"
name: "lctl"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl/"
description: "lctl – Lustre filesystem administrator configuration tool"
---

<p>lctl – Lustre filesystem administrator configuration tool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl</code></td> <td></td> </tr>
</table><table> <tr> <td><code>lctl</code></td> <td>[<b>--device</b> <i>DEVICE</i>] <i>COMMAND</i> [<i>ARGS</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lctl</b> is used by a storage administrator to perform various Lustre operations, allowing configuration, maintenance, and debugging features to be accessed. It can be invoked non-interactivly to execute the specified <b>COMMAND</b>, or it can be run interactively without arguments to execute multiple commands. In some cases, <i>COMMAND</i> must be executed on a specific <i>DEVICE</i>, which can be specified on the command-line, or interactively before the command is run.</p>
<p>The most common commands are: <b>debug_daemon</b>, <b>debug_kernel</b>, <b>device_list</b>, <b>get_param</b>, <b>set_param</b>, <b>list_nids</b>, <b>mark</b>, and <b>ping</b>. Most sub-commands are explained in separate man pages of the form <b>lctl-</b><i>COMMAND</i> as listed in the <b>SEE ALSO</b> section at the end. Some sub-commands do not have their own detailed man page are listed below.</p> <h2>OPTIONS</h2>
<p>The following options can be used to invoke <b>lctl</b>.</p>
<dl> 
<dt><b>--device</b></dt> 
<dd>Specify the <i>DEVICE</i> name or number to be used for the operation. The <b>device_list</b> command shows a list of locally configured devices.</dd> 
<dt><b>help</b><i> COMMAND</i></dt> 
<dd>To get basic help on the meaning and syntax of a command.</dd> 
<dt><b>--list-commands</b></dt> 
<dd>Output a list of the commands supported by the lctl utility.</dd> 
<dt><b>--ignore_errors</b>, <b>ignore_errors</b></dt> 
<dd>Ignore errors during script processing.</dd> 
<dt><b>lustre_build_version</b></dt> 
<dd>Output the build version of the Lustre kernel modules.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Output the build version of the utility itself.</dd> 
<dt><b>exit</b>, <b>quit</b></dt> 
<dd>Quit an interactive session.</dd>
</dl> <h2>BASH COMPLETION</h2>
<p>The <b>lctl</b> command supports <b>bash-completion</b>(1) for tab completion of sub-command names and their options, with proper package installation and supporing shell usage. This can greatly simplify finding available commands, their options, and in many cases option arguments.</p>
<p>To list commands, type '<b>lctl TAB</b>', or after partially completing a command name. To list long options (more descriptive and easily understood) type '<i>COMMAND</i> <b>--TAB</b>', and to list short options type '<i>COMMAND</i> <b>-TAB</b>'. Some commands also allow context-specific completion of arguments to the command-line option, for example generating a list of OBD devices for the <b>--device</b> option, or a list of OST pools for the <b>pool_*</b> commands.</p> <h2>COMMANDS</h2> <h3>System Configuration</h3>
<p>The on-line tool set for displaying, modifying, backup, or removal of Lustre system configuration. For detail, please see: <b>lctl-get_param</b>(8), <b>lctl-set_param</b>(8), <b>lctl-llog_print</b>(8), and <b>lctl-lcfg_*</b>(8).</p> <h3>Network Configuration</h3>
<dl> 
<dt><b>network</b>{<b>up</b>|<b>down</b>}|{<b>tcp</b>|<b>o2ib</b>}</dt> 
<dd>Start or stop LNET, or select a network type for other <b>lctl</b> LNET commands. See also <b>lnetctl</b>(8) for most LNet configuration commands.</dd> 
<dt><b>conn_list</b></dt> 
<dd>Print all the connected remote NIDs for a given <b>network</b> type.</dd> 
<dt><b>interface_list</b></dt> 
<dd>Print the network interface information for a given <b>NETWORK</b> type.</dd> 
<dt><b>list_nids</b></dt> 
<dd>Print all Network Identifiers on the local node. LNET must be running.</dd> 
<dt><b>peer_list</b></dt> 
<dd>Print the known peers for a given <b>NETWORK</b> type.</dd> 
<dt><b>ping</b><i> NID TIMEOUT</i></dt> 
<dd>Check LNET connectivity via an LNET ping. This will use the fabric appropriate to the specified NID. By default lctl will attempt to reach the remote node up to 120 seconds and then timeout. To disable the timeout just specify an negative timeout value.</dd> 
<dt><b>replace_nids</b><i> DEVICE_NAME NIDS_LIST</i></dt> 
<dd>Replace the LNet NIDs. See <b>lctl-replace_nids</b>(8) for details.</dd> 
<dt><b>route_list</b></dt> 
<dd>Print the complete routing table.</dd> 
<dt><b>which_nid</b><i> NIDLIST</i></dt> 
<dd>From a list of nids for a remote node, show which interface communication will take place on.</dd>
</dl> <h3>Device Selection</h3>
<dl> 
<dt><b>device</b><i> DEVNAME</i></dt> 
<dd>This will select the specified OBD device. All other commands depend on the device being set.</dd> 
<dt><b>device_list</b></dt> 
<dd>Show all the local Lustre OBDs. See <b>lctl-device_list</b>(8).</dd>
</dl> <h3>Device Operations</h3>
<dl> 
<dt><b>conf_param</b><i> [</i><b>-d] </b><i>DEVICE</i><b>|</b><i>FSNAME</i><b>.</b><i>PARAMETER</i><b>=</b><i>VALUE</i></dt> 
<dd>Set a permanent configuration parameter for any device via the MGS. This command must be run on the MGS node.</dd>
<dd>[NOTE] The conf_param command is deprecated and should not be used for configuring Lustre parameters. It only applies settings to targets present at the time the command is executed; targets (such as OSTs) added or mounted later will not automatically receive these settings. For reliable and consistent configuration, use set_param instead. The set_param command immediately applies parameter changes to all relevant targets, including those added in the future. See <b>lctl-set_param</b>(8) for details. <p>For example, replace: <br/> lctl conf_param testfs-OST0000.osc.max_rpcs_in_flight=16 with: <br/> lctl set_param -P osc.testfs-*.max_rpcs_in_flight=16</p> <p>Update any scripts or procedures to use set_param in place of conf_param. Use conf_param -d to remove existing conf_param settings; set_param -P does not remove them.</p> </dd></dl>
<p>The <b>-d</b> option deletes a parameter setting (use the default value at the next restart). A null value for <i>VALUE</i> also deletes the parameter setting. This is useful if an incorrect or obsolete parameter is in the configuration.</p> <dl> 
<dt><b>Parameters:</b></dt> 
<dd>All of the writable parameters under <b>lctl list_param</b> (e.g. <b>lctl list_param -w osc.*.*</b> or <b>lctl list_param -F osc.*.* | grep =</b> ) can be permanently set using <b>lctl conf_param</b> , but the format is slightly different. For conf_param, the device is specified first, then the obdtype. (See examples below.) Wildcards are not supported. <br/> Additionally, failover nodes may be added (or removed), and some system-wide parameters may be set as well (sys.at_max, sys.at_min, sys.at_extra, sys.at_early_margin, sys.at_history, sys.timeout, sys.ldlm_timeout.) <i>DEVICE</i> is ignored for system wide parameters.</dd> 
<dt><b>activate</b></dt> 
<dd>Reactivate an import after deactivating, below. This setting is only effective until the next restart (see <b>conf_param).</b></dd> 
<dt><b>deactivate</b></dt> 
<dd>Deactivate an import, in particular meaning do not assign new file stripes to an OSC. This command should be used on the OSC in the MDT LOV corresponding to a failed OST device, to prevent further attempts at communication with the failed OST.</dd> 
<dt><b>abort_recovery</b></dt> 
<dd>Abort the recovery process on a restarting MDT or OST device</dd>
</dl> <h3>Changelogs</h3>
<p>Changelog user can be registered and deregistered on particular device. Changelog starts logging when any user is registered.</p>
<p>For more details see:</p>
<dl> 
<dt><b>lctl-changelog_register</b>(8)</dt> 
<dd>Register a new changelog user on specified MDT device with specified parameters.</dd> 
<dt><b>lctl-changelog_deregister</b>(8)</dt> 
<dd>Deregister an existing changelog user on the specified MDT.</dd>
</dl> <h3>Nodemap</h3>
<p>The nodemap feature allows UIDs, GIDs, and PROJIDs from remote systems to be mapped to local sets of UIDs, GIDs, and PROJIDs while retaining POSIX ownership, permissions and quota information. As a result, multiple sites with conflicting user and group identifiers can operate on a single Lustre file system without creating collisions in the UID, GID, or PROJID space.</p>
<p>Nodemap commands must be run on the MGS from where the current nodemap configuration is asynchronously propagated to all server nodes. The nodemap configuration further persists across restarts. An exception represents dynamic nodemaps (see lctl-nodemap-add (8)) which are defined on the local server only and are not persistent.</p>
<p>In addition to assigning client nodes to nodemaps, it is necessary to define a privileged nodemap that covers all Lustre server nodes for ID mapping to work correctly. The privileged nodemap should have both &quot;admin&quot; and &quot;trusted&quot; properties set.</p>
<p>The &quot;default&quot; nodemap is a special nodemap which cannot be removed and represents a fallback nodemap for all nodes that are not assigned to any other nodemap. Because of its special role, only some properties can be set on it, such as &quot;squash_uid&quot;. ID mapping is explicitly disabled on the &quot;default&quot; nodemap. Care should be taken when modifying the &quot;admin&quot; and &quot;trusted&quot; properties on the &quot;default&quot; nodemap, especially if Lustre servers are not covered by any other nodemap.</p>
<p>See also:</p>
<dl> 
<dt><b>lctl-nodemap-activate</b>(8)</dt> 
<dd>Activate/deactivate the nodemap feature.</dd> 
<dt><b>lctl-nodemap-add</b>(8)</dt> 
<dd>Add a new nodemap, to which NID ranges, identities, and properties can be added.</dd> 
<dt><b>lctl-nodemap-add-idmap</b>(8)</dt> 
<dd>Add a UID or GID mapping to a nodemap.</dd> 
<dt><b>lctl-nodemap-add-range</b>(8)</dt> 
<dd>Define a range of NIDs for a nodemap.</dd> 
<dt><b>lctl-nodemap-add-offset</b>(8)</dt> 
<dd>Set a UID/GID/PROJID offset value</dd> 
<dt><b>lctl-nodemap-del</b>(8)</dt> 
<dd>Delete an existing nodemap.</dd> 
<dt><b>lctl-nodemap-del-idmap</b>(8)</dt> 
<dd>Delete an existing UID or GID mapping from a nodemap.</dd> 
<dt><b>lctl-nodemap-del-range</b>(8)</dt> 
<dd>Delete an existing NID range from a nodemap.</dd> 
<dt><b>lctl-nodemap-del-offset</b>(8)</dt> 
<dd>Remove a UID/GID/PROJID offset from a nodemap.</dd> 
<dt><b>lctl-nodemap-fileset-add</b>(8)</dt> 
<dd>Add a primary or alternate fileset to a nodemap.</dd> 
<dt><b>lctl-nodemap-fileset-del</b>(8)</dt> 
<dd>Delete a type of fileset from a nodemap.</dd> 
<dt><b>lctl-nodemap-fileset-modify</b>(8)</dt> 
<dd>Modify a fileset in a nodemap, changing its path, type, or access mode.</dd> 
<dt><b>lctl-nodemap-modify</b>(8)</dt> 
<dd>Modify a nodemap property.</dd> 
<dt><b>lctl-nodemap-info</b>(8)</dt> 
<dd>Print nodemap information.</dd> 
<dt><b>lctl-nodemap-set-cap</b>(8)</dt> 
<dd>Set user capabilities on a nodemap.</dd> 
<dt><b>lctl-nodemap-set-sepol</b>(8)</dt> 
<dd>Set SELinux policy info on a nodemap.</dd>
</dl> <h3>Configuration logs</h3>
<dl> 
<dt><b>clear_conf</b><i> DEVICE</i><b>|</b><i>FSNAME</i></dt> 
<dd>This command runs on MGS node having MGS device mounted with -o nosvc. It cleans up configuration files stored in the CONFIGS/ directory of any records marked SKIP. If the device name is given, then the specific logs for that filesystem (e.g. testfs-MDT0000) is processed. Otherwise, if a filesystem name is given then all configuration files for the specified filesystem are cleared.</dd>
</dl> <h3>LFSCK</h3>
<p>An on-line Lustre consistency check and repair tool. It is used for totally replacing the old lfsck tool for kinds of Lustre inconsistency verification, including: corrupted or lost OI mapping, corrupted or lost link EA, corrupted or lost FID in name entry, dangling name entry, multiple referenced name entry, unmatched MDT-object and name entry pairs, orphan MDT-object, incorrect MDT-object links count, corrupted namespace, corrupted or lost LOV EA, lost OST-object, multiple referenced OST-object, unmatched MDT-object and OST-object pairs, orphan OST-object, and so on.</p>
<p>See also:</p>
<dl> 
<dt><b>lctl-lfsck-start</b>(8)</dt> 
<dd>Start LFSCK on the specified MDT or OST device with specified parameters.</dd> 
<dt><b>lctl-lfsck-stop</b>(8)</dt> 
<dd>Stop LFSCK on the specified MDT or OST device.</dd> 
<dt><b>lctl-lfsck-query</b>(8)</dt> 
<dd>Get the LFSCK global status via the specified MDT device.</dd>
</dl> <h3>Barrier</h3>
<p>The tools set for write (modify) barrier on all MDTs. For detail, please see:</p>
<dl> 
<dt><b>lctl-barrier</b>(8)</dt> 

</dl> <h3>Snapshot</h3>
<p>ZFS backend based snapshot tools set. The tool loads system configuration from the file <b>/etc/ldev.conf</b> on the MGS, and call related ZFS commands to maintain Lustre snapshot pieces on all targets (MGS/MDT/OST). The configuration file <b>/etc/ldev.conf</b> is not only for snapshot, but also for other purpose.</p>
<p>The format is:</p>
<pre><i>HOST </i><b>foreign/-</b><i>LABEL DEVICE</i><b></b>
[<i>JOURNAL_PATH</i>]
<b>/- </b>
[<i>RAIDTAB</i>]
</pre>
<p>The format of <i>LABEL</i> is:</p>
<pre><i>FSNAME</i><b>-</b>
{<i>ROLE</i>}{<i>INDEX</i>} or {<i>ROLE</i>}{<i>INDEX</i>}
</pre>
<p>The format of <i>DEVICE</i> is:</p>
<pre>[<b>md</b>|<b>zfs:</b>]
[<i>POOL_DIR</i>
<b>/</b>]
<i>POOL</i><b>/</b><i>FILESYSTEM</i>
</pre>
<p>Snapshot only uses the fields <i>HOST</i>, <i>LABEL</i> and <i>DEVICE</i>.</p>
<pre><b># cat /etc/ldev.conf</b>
 host-mdt1 - myfs-MDT0000 zfs:/tmp/myfs-mdt1/mdt1
 host-mdt2 - myfs-MDT0001 zfs:myfs-mdt2/mdt2
 host-ost1 - OST0000 zfs:/tmp/myfs-ost1/ost1
 host-ost2 - OST0001 zfs:myfs-ost2/ost2</pre>
<pre>See also:</pre>
<dl> 
<dt><b>lctl-snapshot-create</b>(8)</dt> 
<dd> <pre>Create snapshot with the given name.</pre> </dd> 
<dt><b>lctl-snapshot-destroy</b>(8)</dt> 
<dd> <pre>Destroy the specified snapshot.</pre> </dd> 
<dt><b>lctl-snapshot-modify</b>(8)</dt> 
<dd> <pre>Modify the specified snapshot.</pre> </dd> 
<dt><b>lctl-snapshot-list</b>(8)</dt> 
<dd> <pre>Query the snapshot information.</pre> </dd> 
<dt><b>lctl-snapshot-mount</b>(8)</dt> 
<dd> <pre>Mount the specified snapshot.</pre> </dd> 
<dt><b>lctl-snapshot-umount</b>(8)</dt> 
<dd> <pre>Umount the specified snapshot.</pre> </dd>
</dl> <h3>Debug</h3>
<dl> 
<dt><b>debug_daemon</b></dt> 
<dd>Start and stop the debug daemon, and control the output filename and size.</dd> 
<dt><b>debug_kernel</b> [<b><i>FILE</i></b><i>] [</i><b><i></i><i>RAW</i></b><i>]</i></dt> 
<dd>Dump the kernel debug buffer to stdout or file.</dd> 
<dt><b>debug_file</b><i> INPUT </i><b>[</b><i>OUTPUT</i><b>]</b></dt> 
<dd>Convert kernel-dumped debug log from binary to plain text format.</dd> 
<dt><b>clear</b></dt> 
<dd>Clear the kernel debug buffer.</dd> 
<dt><b>mark</b><i> TEXT</i></dt> 
<dd>Insert marker text in the kernel debug buffer.</dd> 
<dt><b>filter</b><i> SUBSYSTEM_ID</i><b>|</b><i>DEBUG_MASK</i></dt> 
<dd>Filter kernel debug messages by subsystem or mask.</dd> 
<dt><b>show</b><i> SUBSYSTEM_ID</i><b>|</b><i>DEBUG_MASK</i></dt> 
<dd>Show specific type of messages.</dd> 
<dt><b>debug_list</b><i> SUBS</i><b>|</b><i>TYPES</i></dt> 
<dd>List all the subsystem and debug types.</dd> 
<dt><b>modules</b><i> PATH</i></dt> 
<dd>Provide gdb-friendly module information.</dd>
</dl> <h2>EXAMPLES</h2>
<p>List the devices configured on the local node:</p>
<pre><b># lctl dl</b>
  0 UP mgc MGC192.168.0.20@tcp bfbb24e3-7deb-2ffa-eab0-44dffe00f692 5
  1 UP ost OSS OSS_uuid 3
  2 UP obdfilter testfs-OST0000 testfs-OST0000_UUID 3
</pre>
<p>Dump the kernel debug log to a file for review:</p>
<pre><b># lctl dk /tmp/debug.log</b>
Debug log: 87 lines, 87 kept, 0 dropped.
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl</b> is part of the <b>lustre</b>(7) filesystem package since release 0.5.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lfs/">lfs</a></b>(1), <b>lustre</b>(7), <b>lctl</b>(8), <b>lctl-barrier</b>(8), <b>lctl-changelog_deregister</b>(8), <b>lctl-changelog_register</b>(8), <b>lctl-get_param</b>(8), <b>lctl-lcfg</b>(8), <b>lctl-lfsck-query</b>(8), <b>lctl-lfsck-start</b>(8), <b>lctl-lfsck-stop</b>(8), <b>lctl-list_param</b>(8), <b>lctl-llog_catlist</b>(8), <b>lctl-llog_info</b>(8), <b>lctl-llog_print</b>(8), <b>lctl-network</b>(8), <b>lctl-nodemap-activate</b>(8), <b>lctl-nodemap-add</b>(8), <b>lctl-nodemap-add-idmap</b>(8), <b>lctl-nodemap-add-offset</b>(8), <b>lctl-nodemap-add-range</b>(8), <b>lctl-nodemap-del</b>(8), <b>lctl-nodemap-del-idmap</b>(8), <b>lctl-nodemap-del-offset</b>(8), <b>lctl-nodemap-del-range</b>(8), <b>lctl-nodemap-modify</b>(8), <b>lctl-nodemap-set-capabilities</b>(8), <b>lctl-pcc</b>(8), <b>lctl-replace-nids</b>(8), <b>lctl-set_param</b>(8), <b>lctl-snapshot-create</b>(8), <b>lctl-snapshot-destroy</b>(8), <b>lctl-snapshot-list</b>(8), <b>lctl-snapshot-modify</b>(8), <b>lctl-snapshot-mount</b>(8), <b>lctl-snapshot-umount</b>(8), <b>mkfs.lustre</b>(8), <b>mount.lustre</b>(8)</p>
