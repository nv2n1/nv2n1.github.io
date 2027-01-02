---
title: "salvageserver(8)"
name: "salvageserver"
section: "8"
letter: "s"
url: "/docs/linux/man/8-salvageserver/"
description: "salvageserver – Initializes the Salvageserver component of the dafs process"
---

<p>salvageserver – Initializes the Salvageserver component of the dafs process</p> <h2>SYNOPSIS</h2>
<pre><code>salvageserver [initcmd] [-partition &lt;name of partition to salvage&gt;]
[-volumeid &lt;volume id to salvage&gt;] [-debug] [-nowrite]
[-inodes] [-force] [-oktozap] [-rootinodes]
[-salvagedirs] [-blockreads]
[-parallel &lt;# of max parallel partition salvaging&gt;]
[-tmpdir &lt;name of dir to place tmp files&gt;]
[-orphans (ignore | remove | attach)]
[-syslog]
[-syslogfacility &lt;Syslog facility number to use&gt;]
[-client] [-help]</code></pre><h2>DESCRIPTION</h2>
<p>In its typical mode of operation, the <b>salvageserver</b> is a daemon process responsible for salvaging volumes. It is a component of the &quot;dafs&quot; process type. In the conventional configuration, its binary file is located in the <i>/usr/lib/openafs</i> directory on a file server machine.</p>
<p>The Salvageserver daemon is responsible for scheduling and executing volume salvage operations on behalf of client processes. The fileserver acts as the primary salvageserver client: any failed volume attach operation results in a salvageserver scheduling request. The salvageserver also accepts periodic volume activity messages in order to update its salvage request priority queue. Other clients of the salvageserver daemon include the <b>salvsync-debug</b> utility, and the salvageserver command itself by passing the <b>-client</b> flag.</p>
<p>The salvage operations performed on vice partition data are nearly identical to those performed by the standalone Salvager command. The key differences between the two commands are:</p>
<ul> <li>The Salvageserver is a daemon process which runs concurrently with the fileserver. In contrast, the Salvager is a stand-alone application which is invoked when the fileserver and volserver are not running.</li> <li>The Salvageserver is incapable of performing whole partition salvage operations; it operates at volume group granularity.</li>
</ul>
<p>The Salvageserver normally creates new inodes as it repairs damage. If the partition is so full that there is no room for new inodes, use the <b>-nowrite</b> argument to bringing undamaged volumes online without attempting to salvage damaged volumes. Then use the <b>vos move</b> command to move one or more of the undamaged volumes to other partitions, freeing up the space that the Salvageserver needs to create new inodes.</p>
<p>By default, multiple Salvageserver subprocesses run in parallel: one for each volume group. By default, four concurrent salvage operations are permitted. You may alter this default by providing a positive integer value for the <b>-parallel</b> argument. The maximum permitted value is 32 concurrent salvageserver subprocesses.</p>
<p>By default, the salvageserver enables a heuristic which attempts to stop disk head thrashing by concurrent salvageserver subprocesses. Unfortunately, this heuristic significantly degrades performance in many cases. In at least the following environments, passing the &quot;all&quot; string to the <b>-parallel</b> argument is strongly encouraged:</p>
<ul> <li>On NAMEI fileservers</li> <li>When a vice partition is backed by multiple disks (e.g. RAID)</li> <li>When a vice partition is backed by SAN-attached storage, LVM, or some other form of storage virtualization which would cause unix device id numbers to be unpredictable.</li>
</ul>
<p>The Salvageserver creates temporary files as it runs, by default writing them to the partition it is salvaging. The number of files can be quite large, and if the partition is too full to accommodate them, the Salvageserver terminates without completing the salvage operation (it always removes the temporary files before exiting). Other Salvageserver subprocesses running at the same time continue until they finish salvaging all other partitions where there is enough disk space for temporary files. To complete the interrupted salvage, reissue the command against the appropriate partitions, adding the <b>-tmpdir</b> argument to redirect the temporary files to a local disk directory that has enough space.</p>
<p>The <b>-orphans</b> argument controls how the Salvageserver handles orphaned files and directories that it finds on server partitions it is salvaging. An <i>orphaned</i> element is completely inaccessible because it is not referenced by the vnode of any directory that can act as its parent (is higher in the filespace). Orphaned objects occupy space on the server partition, but do not count against the volume's quota.</p>
<p>This command does not use the syntax conventions of the AFS command suites. Provide the command name and all option names in full.</p> <h2>OPTIONS</h2>
<dl> 
<dt>[<i>initcmd</i>]</dt> 
<dd>Accommodates the command's use of the AFS command parser, and is optional.</dd> 
<dt><b>-partition</b> &lt;<i>name of partition to salvage</i>&gt;</dt> 
<dd>Specifies the name of the partition to salvage. Specify the full partition name using the form <i>/vicepx</i> or <i>/vicepxx</i>. Omit this argument to salvage every partition on the file server machine.</dd> 
<dt><b>-volumeid</b> &lt;<i>volume id to salvage</i>&gt;</dt> 
<dd>Specifies the volume ID of a specific read/write volume to salvage. The <b>-partition</b> argument must be provided along with this one and specify the volume's actual site.</dd> 
<dt><b>-debug</b></dt> 
<dd>This flag should be considered deprecated. Its primary purpose was to disable forking and parallelization of the Salvager so that log messages were not interleaved. Due to the manner in which <i>/var/log/openafs/SalsrvLog</i> is written, log messages from subprocesses are never interleaved; the entire log for a volume group salvage is appended to the master log as one atomic transaction.</dd> 
<dt><b>-nowrite</b></dt> 
<dd>Brings all undamaged volumes online without attempting to salvage any damaged volumes.</dd> 
<dt><b>-inodes</b></dt> 
<dd>Records in the <i>/var/log/openafs/SalsrvLog</i> file a list of all AFS inodes that the Salvageserver modified.</dd> 
<dt><b>-force</b></dt> 
<dd>Inspects all volumes for corruption, not just those that are marked as having been active when a crash occurred.</dd> 
<dt><b>-oktozap</b></dt> 
<dd>Removes a volume that is so damaged that even issuing the <b>vos zap</b> command with the <b>-force</b> flag is ineffective. Combine it with the <b>-partition</b> and <b>-volumeid</b> arguments to identify the volume to remove. Using this flag will destroy data that cannot be read, so use only with caution and when you're certain that nothing in that volume is still needed.</dd> 
<dt><b>-rootinodes</b></dt> 
<dd>Records in the <i>/var/log/openafs/SalsrvLog</i> file a list of all AFS inodes owned by the local superuser &quot;root&quot;.</dd> 
<dt><b>-salvagedirs</b></dt> 
<dd>Salvages entire directory structures, even if they do not appear to be damaged. By default, the Salvageserver salvages a directory only if it is flagged as corrupted.</dd> 
<dt><b>-blockreads</b></dt> 
<dd>Forces the Salvageserver to read a partition one disk block (512 bytes) at a time and to skip any blocks that are too badly damaged to be salvaged. This allows it to salvage as many volumes as possible. By default, the Salvageserver reads large disk blocks, which can cause it to exit prematurely if it encounters disk errors. Use this flag if the partition to be salvaged has disk errors.</dd> 
<dt><b>-parallel</b> &lt;<i># of max parallel partition salvaging</i>&gt;</dt> 
<dd>Specifies the maximum number of Salvageserver subprocesses to run in parallel. Provide one of three values:</dd>
</dl> <ul> <li>An integer from the range 1 to 32. A value of 1 means that a single Salvageserver subprocess salvages the volume groups sequentially. The disk partition heuristic (see above) based upon unix device ids is enabled.</li> <li>The disk partition heuristic (see above) based upon unix device ids is disabled.</li> <li>The string &quot;all&quot; followed immediately (with no intervening space) by an integer from the range 1 to 32, to run the specified number of Salvageserver subprocesses in parallel on volume groups. The disk partition heuristic (see above) based upon unix device ids is disabled.</li>
</ul> <p>If this argument is omitted, up to four Salvageserver subprocesses run in parallel.</p> <dl> 
<dt><b>-tmpdir</b> &lt;<i>name of dir to place tmp files</i>&gt;</dt> 
<dd>Names a local disk directory in which the Salvageserver places the temporary files it creates during a salvage operation, instead of writing them to the partition being salvaged (the default). If the Salvageserver cannot write to the specified directory, it attempts to write to the partition being salvaged.</dd> 
<dt><b>-orphans</b> (ignore | remove | attach)</dt> 
<dd>Controls how the Salvageserver handles orphaned files and directories. Choose one of the following three values:</dd>
</dl> <dl> 
<dt>ignore</dt> 
<dd>Leaves the orphaned objects on the disk, but prints a message to the <i>/var/log/openafs/SalsrvLog</i> file reporting how many orphans were found and the approximate number of kilobytes they are consuming. This is the default if the <b>-orphans</b> argument is omitted.</dd> 
<dt>remove</dt> 
<dd>Removes the orphaned objects, and prints a message to the <i>/var/log/openafs/SalsrvLog</i> file reporting how many orphans were removed and the approximate number of kilobytes they were consuming.</dd> 
<dt>attach</dt> 
<dd>Attaches the orphaned objects by creating a reference to them in the vnode of the volume's root directory. Since each object's actual name is now lost, the Salvageserver assigns each one a name of the following form:</dd>
</dl> <dl> 
<dt>&quot;__ORPHANFILE__.<i>index</i>&quot; for files.</dt> 
 
<dt>&quot;__ORPHANDIR__.<i>index</i>&quot; for directories.</dt> 

</dl> <p>where <i>index</i> is a two-digit number that uniquely identifies each object. The orphans are charged against the volume's quota and appear in the output of the <b>ls</b> command issued against the volume's root directory.</p> 
<dl> 
<dt><b>-syslog</b></dt> 
<dd>Specifies that logging output should go to syslog instead of the log file.</dd> 
<dt><b>-syslogfacility</b> &lt;<i>Syslog facility number to use</i>&gt;</dt> 
<dd>Specify to which facility log messages should be sent when <b>-syslog</b> is given.</dd> 
<dt><b>-client</b></dt> 
<dd>Salvageserver runs in client Mode. The requested volume on the requested partition will be scheduled for salvaging by the Salvageserver daemon.</dd> 
<dt><b>-logfile</b> &lt;<i>log file</i>&gt;</dt> 
<dd>Sets the file to use for server logging. If logfile is not specified and no other logging options are supplied, this will be <i>/var/log/openafs/SalsrvLog</i>. Note that this option is intended for debugging and testing purposes. Changing the location of the log file from the command line may result in undesirable interactions with tools such as <b>bos</b>.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command instructs the Salvageserver to schedule the salvage of the volume with volume ID 258347486 on <i>/vicepg</i> on the local machine.</p>

<pre>   % /usr/lib/openafs/salvageserver -partition /vicepg -volumeid 258347486 -client
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>To issue the command at the shell prompt, the issuer must be logged in as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>SalvageLog</b>(5), <b>salvager</b>(8), <b>bos_create</b>(8), <b>bos_getlog</b>(8), <b>bos_salvage</b>(8), <b>vos_move</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved. Sine Nomine Associates 2008. All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell. This document was adapted from the Salvager POD documentation.</p>
