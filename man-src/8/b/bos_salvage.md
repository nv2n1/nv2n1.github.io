---
title: "bos_salvage(8)"
name: "bos_salvage"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_salvage/"
description: "bos_salvage – Restores internal consistency to a file system or volume"
---

<p>bos_salvage – Restores internal consistency to a file system or volume</p> <h2>SYNOPSIS</h2>
<p>bos salvage -server &lt;machine name&gt; [-partition &lt;salvage partition&gt;] [-volume &lt;salvage volume number or volume name&gt;] [-file &lt;salvage log output file&gt;] [-all] [-showlog] [-parallel &lt;# of max parallel partition salvaging&gt;] [-tmpdir &lt;directory to place tmp files&gt;] [-orphans (ignore | remove | attach)] [-cell &lt;cell name&gt;] [-forceDAFS] [-noauth] [-localauth] [-help]</p><p>bos sa -se &lt;machine name&gt; [-part &lt;salvage partition&gt;] [-v &lt;salvage volume number or volume name&gt;] [-f &lt;salvage log output file&gt;] [-a] [-sh] [&lt;-para&gt; &lt;# of max parallel partition salvaging&gt;] [-t &lt;directory to place tmp files&gt;] [-o (ignore | remove | attach)] [-c &lt;cell name&gt;] [-n] [-force] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>bos salvage</b> command salvages (restores internal consistency to) one or more volumes on the file server machine named by the <b>-server</b> argument. When processing one or more partitions, the command restores consistency to corrupted read/write volumes where possible. For read-only or backup volumes, it inspects only the volume header:</p>
<ul> <li>If the volume header is corrupted, the Salvager removes the volume completely and records the removal in its log file, <i>/var/log/openafs/SalvageLog</i>. Issue the <b>vos release</b> or <b>vos backup</b> command to create the read-only or backup volume again.</li> <li>If the volume header is intact, the Salvager skips the volume (does not check for corruption in the contents). However, if the File Server notices corruption as it initializes, it sometimes refuses to attach the volume or bring it online. In this case, it is simplest to remove the volume by issuing the <b>vos remove</b> or <b>vos zap</b> command. Then issue the <b>vos</b> <b>release</b> or <b>vos backup</b> command to create it again.</li>
</ul>
<p>Use the indicated arguments to salvage a specific number of volumes:</p>
<ul> <li>To process all volumes on a file server machine, provide the <b>-server</b> argument and the <b>-all</b> flag. No volumes on the machine are accessible to Cache Managers during the salvage operation, because the BOS Server stops the File Server and Volume Server processes while the Salvager runs. The BOS Server automatically restarts them when the operation completes.</li> <li>To process all volumes on one partition, provide the <b>-server</b> and <b>-partition</b> arguments. As for a salvage of the entire machine, no volumes on the machine are accessible to Cache Managers during the salvage operation. The BOS Server automatically restarts the File Server and Volume Server when the operation completes.</li> <li>To salvage only one read/write volume, combine the <b>-server</b>, <b>-partition</b>, and <b>-volume</b> arguments. Only that volume is inaccessible to Cache Managers, because the BOS Server does not shutdown the File Server and Volume Server processes during the salvage of a single volume. Do not name a read-only or backup volume with the <b>-volume</b> argument. Instead, remove the volume, using the <b>vos remove</b> or <b>vos</b> <b>zap</b> command. Then create a new copy of the volume with the <b>vos release</b> or <b>vos backup</b> command.</li>
</ul>
<p>During the salvage of an entire machine or partition, the <b>bos status</b> command reports the &quot;fs&quot; process's auxiliary status as &quot;Salvaging file system&quot;.</p>
<p>The Salvager always writes a trace to the <i>/var/log/openafs/SalvageLog</i> file on the file server machine where it runs. To record the trace in another file as well (either in AFS or on the local disk of the machine where the <b>bos salvage</b> command is issued), name the file with the <b>-file</b> argument. To display the trace on the standard output stream as it is written to the <i>/var/log/openafs/SalvageLog</i> file, include the <b>-showlog</b> flag.</p>
<p>By default, multiple Salvager subprocesses run in parallel: one for each partition up to four, and four subprocesses for four or more partitions. To increase or decrease the number of subprocesses running in parallel, provide a positive integer value for the <b>-parallel</b> argument.</p>
<p>If there is more than one server partition on a physical disk, the Salvager by default salvages them serially to avoid the inefficiency of constantly moving the disk head from one partition to another. However, this strategy is often not ideal if the partitions are configured as logical volumes that span multiple disks. To force the Salvager to salvage logical volumes in parallel, provide the string &quot;all&quot; as the value for the <b>-parallel</b> argument. Provide a positive integer to specify the number of subprocesses to run in parallel (for example, &quot;-parallel 5all&quot; for five subprocesses), or omit the integer to run up to four subprocesses, depending on the number of logical volumes being salvaged.</p>
<p>The Salvager creates temporary files as it runs, by default writing them to the partition it is salvaging. The number of files can be quite large, and if the partition is too full to accommodate them, the Salvager terminates without completing the salvage operation (it always removes the temporary files before exiting). Other Salvager subprocesses running at the same time continue until they finish salvaging all other partitions where there is enough disk space for temporary files. To complete the interrupted salvage, reissue the command against the appropriate partitions, adding the <b>-tmpdir</b> argument to redirect the temporary files to a local disk directory that has enough space.</p>
<p>The <b>-orphans</b> argument controls how the Salvager handles orphaned files and directories that it finds on server partitions it is salvaging. An <i>orphaned</i> element is completely inaccessible because it is not referenced by the vnode of any directory that can act as its parent (is higher in the filespace). Orphaned objects occupy space on the server partition, but do not count against the volume's quota.</p> <h2>CAUTIONS</h2>
<p>Running this command can result in data loss if the Salvager process can repair corruption only by removing the offending data. Consult the <i>OpenAFS Administration Guide</i> for more information.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the file server machine on which to salvage volumes. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8).</dd> 
<dt><b>-partition</b> &lt;<i>salvage partition</i>&gt;</dt> 
<dd>Specifies a single partition on which to salvage all volumes. Provide the complete partition name (for example <i>/vicepa</i>) or one of the following abbreviated forms:  <pre>   /vicepa     =     vicepa      =      a      =      0
   /vicepb     =     vicepb      =      b      =      1
    </pre> <p>After <i>/vicepz</i> (for which the index is 25) comes</p>  <pre>   /vicepaa    =     vicepaa     =      aa     =      26
   /vicepab    =     vicepab     =      ab     =      27
    </pre> <p>and so on through</p>  <pre>   /vicepiv    =     vicepiv     =      iv     =      255
    </pre> </dd> 
<dt><b>-volume</b> &lt;<i>salvage volume id or name</i>&gt;</dt> 
<dd>Specifies the name or volume ID number of a read/write volume to salvage. The <b>-partition</b> argument must be provided along with this one.</dd> 
<dt><b>-file</b> &lt;<i>salvage log output file</i>&gt;</dt> 
<dd>Specifies the complete pathname of a file into which to write a trace of the salvage operation, in addition to the <i>/var/log/openafs/SalvageLog</i> file on the server machine. If the file pathname is local, the trace is written to the specified file on the local disk of the machine where the <b>bos</b> <b>salvage</b> command is issued. If the <b>-volume</b> argument is included, the file can be in AFS, though not in the volume being salvaged. Do not combine this argument with the <b>-showlog</b> flag.</dd> 
<dt><b>-all</b></dt> 
<dd>Salvages all volumes on all of the partitions on the machine named by the <b>-server</b> argument.</dd> 
<dt><b>-showlog</b></dt> 
<dd>Displays the trace of the salvage operation on the standard output stream, as well as writing it to the <i>/var/log/openafs/SalvageLog</i> file. Do not combine this flag with the <b>-file</b> argument.</dd> 
<dt><b>-parallel</b> &lt;<i># of max parallel partition salvaging</i>&gt;</dt> 
<dd>Specifies the maximum number of Salvager subprocesses to run in parallel. Provide one of three values:</dd>
</dl> <ul> <li>An integer from the range 1 to 32. A value of 1 means that a single Salvager process salvages the partitions sequentially.</li> <li>The string &quot;all&quot; to run up to four Salvager subprocesses in parallel on partitions formatted as logical volumes that span multiple physical disks. Use this value only with such logical volumes.</li> <li>The string all followed immediately (with no intervening space) by an integer from the range 1 to 32, to run the specified number of Salvager subprocesses in parallel on partitions formatted as logical volumes. Use this value only with such logical volumes.</li>
</ul> <p>The BOS Server never starts more Salvager subprocesses than there are partitions, and always starts only one process to salvage a single volume. If this argument is omitted, up to four Salvager subprocesses run in parallel.</p> <dl> 
<dt><b>-tmpdir</b> &lt;<i>directory to place tmp files</i>&gt;</dt> 
<dd>Specifies the full pathname of a local disk directory to which the Salvager process writes temporary files as it runs. If this argument is omitted, or specifies an ineligible or nonexistent directory, the Salvager process writes the files to the partition it is currently salvaging.</dd> 
<dt><b>-orphans</b> (ignore | remove | attach)</dt> 
<dd>Controls how the Salvager handles orphaned files and directories. Choose one of the following three values:</dd>
</dl> <dl> 
<dt>ignore</dt> 
<dd>Leaves the orphaned objects on the disk, but prints a message to the <i>/var/log/openafs/SalvageLog</i> file reporting how many orphans were found and the approximate number of kilobytes they are consuming. This is the default if the <b>-orphans</b> argument is omitted.</dd> 
<dt>remove</dt> 
<dd>Removes the orphaned objects, and prints a message to the <i>/var/log/openafs/SalvageLog</i> file reporting how many orphans were removed and the approximate number of kilobytes they were consuming.</dd> 
<dt>attach</dt> 
<dd>Attaches the orphaned objects by creating a reference to them in the vnode of the volume's root directory. Since each object's actual name is now lost, the Salvager assigns each one a name of the following form:</dd>
</dl> <ul> <li>&quot;__ORPHANFILE__.<i>index</i>&quot; for files.</li> <li>&quot;__ORPHANDIR__.<i>index</i>&quot; for directories.</li>
</ul> <p>where <i>index</i> is a two-digit number that uniquely identifies each object. The orphans are charged against the volume's quota and appear in the output of the <b>ls</b> command issued against the volume's root directory.</p> 
<dl> 
<dt><b>-forceDAFS</b></dt> 
<dd>If the fileserver is a Demand Attach File Server, then the <b>-forceDAFS</b> flag must be provided in order for the <b>salvager</b> to run.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command salvages all volumes on the <i>/vicepd</i> partition of the machine &quot;db3.example.com&quot;:</p>

<pre>   % bos salvage -server db3.example.com -partition /vicepd
</pre>
<p>The following command salvages the volume with volume ID number 536870988 on partition <i>/vicepb</i> of the machine &quot;fs2.example.com&quot;:</p>

<pre>   % bos salvage -server fs2.example.com -partition /vicepb -volume 536870988
</pre>
<p>The following command salvages all volumes on the machine &quot;fs4.example.com&quot;. Six Salvager processes run in parallel rather than the default four.</p>

<pre>   % bos salvage -server fs4.example.com -all -parallel 6
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine named by the <b>-server</b> argument, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>SalvageLog</b>(5), <b>UserList</b>(5), <b>bos</b>(8), <b>salvager</b>(8), <b>salvageserver</b>(8), <b>vos_backup</b>(1), <b>vos_release</b>(1), <b>vos_remove</b>(1), <b>vos_zap</b>(1)</p>
<p>The <i>OpenAFS Administration Guide</i> at &lt;http://docs.openafs.org/AdminGuide/&gt;.</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
