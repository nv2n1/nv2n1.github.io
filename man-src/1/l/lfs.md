---
title: "lfs(1)"
name: "lfs"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs/"
description: "lfs – Lustre client utility for file layouts and space usage"
---

<p>lfs – Lustre client utility for file layouts and space usage</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs</code></td> <td><i>COMMAND</i> [<i>ARGS</i>]</td> </tr>
</table><table> <tr> <td><code>lfs</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lfs</b> is used by all users to create new files with a specific layout pattern, show the layout (geomety and OST objects) for a specific file or directory, show the space and inode usage of filesystem targets, and more. It can be invoked non-interactivly to execute the specified <b>COMMAND</b>, or it can be run interactively without arguments to execute multiple commands.</p>
<p>The most common commands are: <b>df</b>, <b>find</b>, <b>getstripe</b>, <b>setstripe</b>, <b>migrate</b>, <b>mirror</b>, and <b>project</b>. Most commands are described in separate man pages of the form <b>lfs-</b><i>COMMAND</i> as listed in the <b>SEE ALSO</b> section at the end. Some sub-commands do not have their own detailed man page are listed below.</p> <h2>OPTIONS</h2>
<p>The following options can be used to invoke <b>lfs</b>.</p>
<dl> 
<dt><b>help</b><i> COMMAND</i></dt> 
<dd>To get basic help on the meaning and syntax of a command.</dd> 
<dt><b>--ignore_errors</b>, <b>ignore_errors</b></dt> 
<dd>Ignore errors during script processing.</dd> 
<dt><b>--list-commands</b></dt> 
<dd>Output a list of the commands supported by the lctl utility.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Output the build version of the utility itself.</dd> 
<dt><b>exit</b>, <b>quit</b></dt> 
<dd>Quit an interactive session.</dd>
</dl> <h2>BASH COMPLETION</h2>
<p>The <b>lfs</b> command supports <b>bash-completion</b>(1) for tab completion of sub-command names and their options, with proper package installation and supporing shell usage. This can greatly simplify finding available commands, their options, and in many cases option arguments.</p>
<p>To list commands, type '<b>lfs TAB</b>', or after partially completing a command name. To list long options (more descriptive and easily understood) type '<i>COMMAND</i> <b>--TAB</b>', and to list short options type '<i>COMMAND</i> <b>-TAB</b>'. Some commands also allow context-specific completion of arguments to the command-line option, for example generating a list of mountpoints for the <b>df</b> command, or a list of OST pools for the <b>--pool</b> option.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>check</b> {<b>mgts</b>|<b>mdts</b>|<b>osts</b>|<b>all</b>} [<b><i>PATH</i></b><i>]</i></dt> 
<dd>Display the status of the MGTs, MDTs or OSTs (as specified in the command) or all the servers (MGTs, MDTs and OSTs). If <i>PATH</i> is provided, display the status of the lustre file system mounted at specified <i>PATH</i> only. This command will make an RPC to all the servers in scope to discover the server status. NOTE: <b>lfs osts</b> may be preferable for some use cases.</dd> 
<dt><b>data_version</b></dt> 
<dd>Show the last modified version code for a file. See <b>lfs-data_version</b>(1).</dd> 
<dt><b>flushctx</b></dt> 
<dd>Flush security context of a user. See <b>lfs-flushctx</b>(1).</dd> 
<dt><b>migrate</b></dt> 
<dd>Migrate a file to new OST(s), or directory to new MDTs. See <b>lfs-migrate</b>(1).</dd> 
<dt><b>mkdir</b>|<b>setdirstripe</b></dt> 
<dd>Create a directory with a specific layout or MDTs. See <b>lfs-mkdir</b>(1).</dd> 
<dt><b>mdts</b> [<b>PATH</b>]</dt> 
<dd>List all the MDTs for all mounted filesystems. If a <i>PATH</i> is provided that is located on a lustre mounted file system then only the MDTs belonging to that filesystem are displayed.</dd> 
<dt><b>osts</b> [<b>PATH</b>]</dt> 
<dd>List all the OSTs for all mounted filesystems. If a <i>PATH</i> is provided that is located on a lustre mounted file system then only the OSTs belonging to that filesystem are displayed. This command will use a cached value for the OST status and will not make a RPC to discover status. The cached value will be updated by the client during the course of normal operations and would typically be less than 30 seconds old. NOTE: <b>lfs check osts</b> may be preferable for some use cases.</dd> 
<dt><b>pool_list</b> {<b><i>FILESYSTEM</i></b><i>}[</i><b><i>.</i><i>POOLNAME</i></b><i>] | {</i><b><i></i><i>PATHNAME</i></b><i>}</i></dt> 
<dd>List the pools in <i>FILESYSTEM</i> or <i>PATHNAME</i>, or the OSTs in <i>FILESYSTEM.POOL</i>.</dd> 
<dt><b>project</b></dt> 
<dd>Shows or sets the PROJECT ID of a file or directory. See <b>lfs-project</b>(1).</dd> 
<dt><b>rm_entry</b> | <b>rmentry</b></dt> 
<dd>Remove the name entry of a remote directory. This command will only delete the name entry, making the remote directory inaccessible. This can only be done by the administrator.</dd> 
<dt><b>swap_layouts</b><i>FILENAME1 FILENAME2</i></dt> 
<dd>Swap the data (layout and OST objects) of two regular files. The two files have to be in the same filesystem, owned by the same user, reside on the same MDT and writable by the user.</dd>
</dl>
<p>Swapping the layout of two directories is not permitted.</p>
<dl> 
<dt><b>setstripe</b></dt> 
<dd>Set the layout on a new file, or default on a directory. See <b>lfs-setstripe</b>(1).</dd> 
<dt><b>unlink_foreign</b></dt> 
<dd>Remove the foreign files/dirs that are prevented to be using regular unlink/rmdir commands/syscalls. Works also for regular files/dirs.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Check the status of all servers (MGT, MDT, OST):</p> <pre><b># lfs check all</b>
</pre> <p>List all the OSTs:</p> <pre><b># lfs osts</b>
</pre> <p>List all the MDTs:</p> <pre><b># lfs mdts</b>
</pre> <h2>AVAILABILITY</h2>
<p>The <b>lfs</b> command is part of the <b>lustre</b>(7) filesystem package since release 0.10.0</p> <h2>SEE ALSO</h2>
<p><b>lfs-changelog</b>(1), <b>lfs-changelog_clear</b>(1), <b>lfs-data_version</b>(1), <b>lfs-df</b>(1), <b>lfs-fid2path</b>(1), <b>lfs-find</b>(1), <b>lfs-flushctx</b>(1), <b>lfs-getdirstripe</b>(1), <b>lfs-getname</b>(1), <b>lfs-getsom</b>(1), <b>lfs-getstripe</b>(1), <b>lfs-heat_get</b>(1), <b>lfs-heat_set</b>(1), <b>lfs-hsm</b>(1), <b>lfs-ladvise</b>(1), <b>lfs-migrate</b>(1), <b>lfs-mirror</b>(1), <b>lfs-mkdir</b>(1), <b>lfs-path2fid</b>(1), <b>lfs-pcc</b>(1), <b>lfs-project</b>(1), <b>lfs-quota</b>(1), <b>lfs-rm_entry</b>(8), <b>lfs-rmfid</b>(1), <b>lfs-setdirstripe</b>(1), <b>lfs-setquota</b>(1), <b>lfs-setstripe</b>(1), <b>lfs-somsync</b>(1), <b>lfs-swap_layouts</b>(1), <b>lfs-unlink_foreign</b>(1), <b>lustre</b>(7), <b>lctl</b>(8)</p>
