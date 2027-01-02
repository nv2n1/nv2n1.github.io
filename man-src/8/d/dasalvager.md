---
title: "dasalvager(8)"
name: "dasalvager"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dasalvager/"
description: "dasalvager – Initializes the Salvager component of the dafs process"
---

<p>dasalvager – Initializes the Salvager component of the dafs process</p> <h2>SYNOPSIS</h2>
<pre><code>dasalvager
[initcmd] [-partition &lt;name of partition to salvage&gt;]
[-volumeid &lt;volume id to salvage&gt;] [-debug] [-nowrite]
[-inodes] [-force] [-oktozap] [-rootinodes]
[-salvagedirs] [-blockreads]
[-parallel &lt;# of max parallel partition salvaging&gt;]
[-tmpdir &lt;name of dir to place tmp files&gt;]
[-showlog] [-showsuid] [-showmounts]
[-orphans (ignore | remove | attach)] [-help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dasalvager</b> command initializes the Salvager component of the &quot;dafs&quot; process. In the conventional configuration, its binary file is located in the <i>/usr/lib/openafs</i> directory on a file server machine.</p>
<p>The Salvager restores internal consistency to corrupted read/write volumes on the local file server machine where possible. For read-only or backup volumes, it inspects only the volume header:</p>
<ul> <li>If the volume header is corrupted, the Salvager removes the volume completely and records the removal in its log file, <i>/var/log/openafs/SalvageLog</i>. Issue the <b>vos release</b> or <b>vos backup</b> command to create the read-only or backup volume again.</li> <li>If the volume header is intact, the Salvager skips the volume (does not check for corruption in the contents). However, if the File Server notices corruption as it initializes, it sometimes refuses to attach the volume or bring it online. In this case, it is simplest to remove the volume by issuing the <b>vos remove</b> or <b>vos zap</b> command. Then issue the <b>vos</b> <b>release</b> or <b>vos backup</b> command to create it again.</li>
</ul>
<p>Unlike other server process initialization commands, the Salvager command is designed to be issued at the command shell prompt, as well as being placed into a file server machine's <i>/etc/openafs/BosConfig</i> file with the <b>bos create</b> command. It is also possible to invoke the Salvager remotely by issuing the <b>bos salvage</b> command.</p>
<p>Combine the command's options as indicated to salvage different numbers of read/write volumes:</p>
<ul> <li>To salvage all volumes on the file server machine, provide no arguments. No volumes on the machine are accessible to Cache Managers during the salvage, because the BOS Server stops the File Server and Volume Server processes while the Salvager runs.</li> <li>To salvage all of the volumes on one partition, provide the <b>-partition</b> argument. As for a salvage of all volumes on the machine, no volumes on the machine are accessible to Cache Managers during the salvage operation.</li> <li>To salvage only one volume, combine the <b>-partition</b> and <b>-volumeid</b> arguments. Only that volume is inaccessible to Cache Managers, because the BOS Server does not shutdown the File Server and Volume Server processes.</li>
</ul>
<p>The Salvager normally salvages only those read/write volumes that are marked as having been active when a crash occurred. To have it salvage all relevant read/write volumes, add the <b>-force</b> flag.</p>
<p>The Salvager normally creates new inodes as it repairs damage. If the partition is so full that there is no room for new inodes, use the <b>-nowrite</b> argument to bringing undamaged volumes online without attempting to salvage damaged volumes. Then use the <b>vos move</b> command to move one or more of the undamaged volumes to other partitions, freeing up the space that the Salvager needs to create new inodes.</p>
<p>By default, multiple Salvager subprocesses run in parallel: one for each partition up to four, and four subprocesses for four or more partitions. To increase or decrease the number of subprocesses running in parallel, provide a positive integer value for the <b>-parallel</b> argument.</p>
<p>If there is more than one server partition on a physical disk, the Salvager by default salvages them serially to avoid the inefficiency of constantly moving the disk head from one partition to another. However, this strategy is often not ideal if the partitions are configured as logical volumes that span multiple disks. To force the Salvager to salvage logical volumes in parallel as if they were on separate disks, provide the string &quot;all&quot; as the value for the <b>-parallel</b> argument.</p>
<p>To set both parameters at the same time, append the number of Salvager processes to the string &quot;all&quot;. For example, &quot;-parallel all5&quot; treats each partition as a separate disk and runs five Salvager processes, thus salvaging five partitions at a time.</p>
<p>The Salvager creates temporary files as it runs, by default writing them to the partition it is salvaging. The number of files can be quite large, and if the partition is too full to accommodate them, the Salvager terminates without completing the salvage operation (it always removes the temporary files before exiting). Other Salvager subprocesses running at the same time continue until they finish salvaging all other partitions where there is enough disk space for temporary files. To complete the interrupted salvage, reissue the command against the appropriate partitions, adding the <b>-tmpdir</b> argument to redirect the temporary files to a local disk directory that has enough space.</p>
<p>The <b>-orphans</b> argument controls how the Salvager handles orphaned files and directories that it finds on server partitions it is salvaging. An <i>orphaned</i> element is completely inaccessible because it is not referenced by the vnode of any directory that can act as its parent (is higher in the filespace). Orphaned objects occupy space on the server partition, but do not count against the volume's quota.</p>
<p>To generate a list of all mount points that reside in one or more volumes, rather than actually salvaging them, include the <b>-showmounts</b> flag.</p>
<p>This command does not use the syntax conventions of the AFS command suites. Provide the command name and all option names in full.</p> <h2>OPTIONS</h2>
<dl> 
<dt>[<i>initcmd</i>]</dt> 
<dd>Accommodates the command's use of the AFS command parser, and is optional.</dd> 
<dt><b>-partition</b> &lt;<i>name of partition to salvage</i>&gt;</dt> 
<dd>Specifies the name of the partition to salvage. Specify the full partition name using the form <i>/vicepx</i> or <i>/vicepxx</i>. Omit this argument to salvage every partition on the file server machine.</dd> 
<dt><b>-volumeid</b> &lt;<i>volume id to salvage</i>&gt;</dt> 
<dd>Specifies the volume ID of a specific read/write volume to salvage. The <b>-partition</b> argument must be provided along with this one and specify the volume's actual site.</dd> 
<dt><b>-debug</b></dt> 
<dd>Allows only one Salvager subprocess to run at a time, regardless of the setting of the <b>-parallel</b> option. Include it when running the Salvager in a debugger to make the trace easier to interpret.</dd> 
<dt><b>-nowrite</b></dt> 
<dd>Brings all undamaged volumes online without attempting to salvage any damaged volumes.</dd> 
<dt><b>-inodes</b></dt> 
<dd>Records in the <i>/var/log/openafs/SalvageLog</i> file a list of all AFS inodes that the Salvager modified.</dd> 
<dt><b>-force</b></dt> 
<dd>Inspects all volumes for corruption, not just those that are marked as having been active when a crash occurred.</dd> 
<dt><b>-oktozap</b></dt> 
<dd>Removes a volume that is so damaged that even issuing the <b>vos zap</b> command with the <b>-force</b> flag is ineffective. Combine it with the <b>-partition</b> and <b>-volumeid</b> arguments to identify the volume to remove. Using this flag will destroy data that cannot be read, so use only with caution and when you're certain that nothing in that volume is still needed.</dd> 
<dt><b>-rootinodes</b></dt> 
<dd>Records in the <i>/var/log/openafs/SalvageLog</i> file a list of all AFS inodes owned by the local superuser &quot;root&quot;.</dd> 
<dt><b>-salvagedirs</b></dt> 
<dd>Salvages entire directory structures, even if they do not appear to be damaged. By default, the Salvager salvages a directory only if it is flagged as corrupted.</dd> 
<dt><b>-blockreads</b></dt> 
<dd>Forces the Salvager to read a partition one disk block (512 bytes) at a time and to skip any blocks that are too badly damaged to be salvaged. This allows it to salvage as many volumes as possible. By default, the Salvager reads large disk blocks, which can cause it to exit prematurely if it encounters disk errors. Use this flag if the partition to be salvaged has disk errors.</dd> 
<dt><b>-parallel</b> &lt;<i># of max parallel partition salvaging</i>&gt;</dt> 
<dd>Specifies the maximum number of Salvager subprocesses to run in parallel. Provide one of three values:</dd>
</dl> <ul> <li>An integer from the range 1 to 32. A value of 1 means that a single Salvager process salvages the partitions sequentially.</li> <li>The string &quot;all&quot; to run up to four Salvager subprocesses in parallel on partitions formatted as logical volumes that span multiple physical disks. Use this value only with such logical volumes.</li> <li>The string &quot;all&quot; followed immediately (with no intervening space) by an integer from the range 1 to 32, to run the specified number of Salvager subprocesses in parallel on partitions formatted as logical volumes. Use this value only with such logical volumes.</li>
</ul> <p>The BOS Server never starts more Salvager subprocesses than there are partitions, and always starts only one process to salvage a single volume. If this argument is omitted, up to four Salvager subprocesses run in parallel but partitions on the same device are salvaged serially.</p> <dl> 
<dt><b>-tmpdir</b> &lt;<i>name of dir to place tmp files</i>&gt;</dt> 
<dd>Names a local disk directory in which the Salvager places the temporary files it creates during a salvage operation, instead of writing them to the partition being salvaged (the default). If the Salvager cannot write to the specified directory, it attempts to write to the partition being salvaged.</dd> 
<dt><b>-showlog</b></dt> 
<dd>Displays on the standard output stream all log data that is being written to the <i>/var/log/openafs/SalvageLog</i> file.</dd> 
<dt><b>-showsuid</b></dt> 
<dd>Displays a list of the pathnames for all files that have the setuid or setgid mode bit set.</dd> 
<dt><b>-showmounts</b></dt> 
<dd>Records in the <i>/var/log/openafs/SalvageLog</i> file all mount points found in each volume. The Salvager does not repair corruption in the volumes, if any exists.</dd> 
<dt><b>-orphans</b> (ignore | remove | attach)</dt> 
<dd>Controls how the Salvager handles orphaned files and directories. Choose one of the following three values:</dd>
</dl> <dl> 
<dt>ignore</dt> 
<dd>Leaves the orphaned objects on the disk, but prints a message to the <i>/var/log/openafs/SalvageLog</i> file reporting how many orphans were found and the approximate number of kilobytes they are consuming. This is the default if the <b>-orphans</b> argument is omitted.</dd> 
<dt>remove</dt> 
<dd>Removes the orphaned objects, and prints a message to the <i>/var/log/openafs/SalvageLog</i> file reporting how many orphans were removed and the approximate number of kilobytes they were consuming.</dd> 
<dt>attach</dt> 
<dd>Attaches the orphaned objects by creating a reference to them in the vnode of the volume's root directory. Since each object's actual name is now lost, the Salvager assigns each one a name of the following form:</dd>
</dl> <dl> 
<dt>&quot;__ORPHANFILE__.<i>index</i>&quot; for files.</dt> 
 
<dt>&quot;__ORPHANDIR__.<i>index</i>&quot; for directories.</dt> 

</dl> <p>where <i>index</i> is a two-digit number that uniquely identifies each object. The orphans are charged against the volume's quota and appear in the output of the <b>ls</b> command issued against the volume's root directory.</p> 
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command instructs the Salvager to attempt to salvage the volume with volume ID 258347486 on <i>/vicepg</i> on the local machine.</p>

<pre>   % /usr/lib/openafs/dasalvager -partition /vicepg -volumeid 258347486
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>To issue the command at the shell prompt, the issuer must be logged in as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>SalvageLog</b>(5), <b>bos_create</b>(8), <b>bos_getlog</b>(8), <b>bos_salvage</b>(8), <b>vos_move</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
