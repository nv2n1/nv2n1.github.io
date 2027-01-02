---
title: "restorevol(1)"
name: "restorevol"
section: "1"
letter: "r"
url: "/docs/linux/man/1-restorevol/"
description: "restorevol – Restore a volume from vos dump to the local file system"
---

<p>restorevol – Restore a volume from vos dump to the local file system</p> <h2>SYNOPSIS</h2>
<pre><code>restorevol [-file &lt;dump file&gt;] [-dir &lt;restore dir&gt; ]
[-extension &lt;name extension&gt;]
[-mountpoint &lt;mount point root&gt;]
[-umask &lt;mode mask&gt;] [-help]</code></pre><h2>DESCRIPTION</h2>
<p><b>restorevol</b> takes an AFS volume in the format produced by <b>vos dump</b> and restores it to the local file system. Normally, the contents of a volume are maintained by the AFS File Server in an opaque format and copying a volume's raw data does not make it easily accessible. This utility will produce a directory tree that is equivalent to that seen via an AFS client, but without preserving the AFS-specific Access Control Lists (ACLs). It's primary use is to recover data from a volume dump or backup and make it available via a filesystem other than AFS.</p>
<p>The dump output will read from standard input, or from a file if <b>-file</b> is specified.</p>
<p>The restore process is as follows:</p>
<dl> 
<dt>1.</dt> 
<dd>The dump file will be restored within the current directory or that specified with <b>-dir</b>.</dd> 
<dt>2.</dt> 
<dd>Within this directory, a subdir is created. It's name is the RW volume name that was dumped. An extension can be appended to this directory name with <b>-extension</b>.</dd> 
<dt>3.</dt> 
<dd>All mountpoints will appear as symbolic links to the volume name. The path name to the volume will be either that in <b>-mountpoint</b>, or <b>-dir</b>. Symbolic links remain untouched.</dd> 
<dt>4.</dt> 
<dd>You can change your umask during the restore with <b>-umask</b>. Otherwise, <b>restorevol</b> uses your current umask. Mode bits for directories are 0777 (then AND'ed with the umask). Mode bits for files are the owner mode bits duplicated accross group and user (then AND'ed with the umask).</dd> 
<dt>5.</dt> 
<dd>For restores of full dumps, if a directory says it has a file and the file is not found, then a symbolic link <i>AFSFile-&lt;#&gt;</i> will appear in that restored tree. Restores of incremental dumps remove all these files at the end (expensive because it is a tree search).</dd> 
<dt>6.</dt> 
<dd>If a file or directory was found in the dump but found not to be connected to the hierarchical tree, then the file or directory will be connected at the root of the tree as <i>__ORPHANEDIR__.&lt;#&gt;</i> or <i>__ORPHANFILE__.&lt;#&gt;</i>.</dd> 
<dt>7.</dt> 
<dd>ACLs are not restored.</dd>
</dl> <h2>CAUTIONS</h2>
<p>Normally, use <b>vos_restore</b>(1) instead of this command. <b>restorevol</b> is a tool of last resort to try to extract data from the data structures stored in a volume dumpfile and is not as regularly tested or used as the normal <b>vos_restore</b>(1) implementation. Using <b>restorevol</b> bypasses checks done by the <b>fileserver</b>(8) and <b>salvager</b>(8).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-file</b> &lt;<i>dump file</i>&gt;</dt> 
<dd>Specifies the volume dump file to be read and restored to the local filesystem. If this option is not given, the volume dump will be read from standard input.</dd> 
<dt><b>-dir</b> &lt;<i>restore dir</i>&gt;</dt> 
<dd>Names the directory in which to create the restored filesystem. The current directory is used by default. Note that any mountpoints inside the volume will point to the same directory unless the <b>-mountpoint</b> option is also specified.</dd> 
<dt><b>-extension</b> &lt;<i>name extension</i>&gt;</dt> 
<dd>By default, the name of the directory created matches the RW volume name of the volume in the dump file. If this option is used, the directory name will be the RW volume name <i>name extension</i> as the suffix.</dd> 
<dt><b>-mountpoint</b> &lt;<i>mount point root</i>&gt;</dt> 
<dd>By default, mountpoints inside the volume being restored point to the value given by <i>-dir</i>. This option allows mountpoints to be resolved relative to another path. A common use for this would be to specify a path under <i>/afs</i> as the mount point root so that mountpoints inside the restored volume would be resolved via AFS. <p>The <i>mount point root</i> must exist, and the process running the command have read access to that directory, or the command will fail.</p> </dd> 
<dt><b>-umask</b> &lt;<i>mode mask</i>&gt;</dt> 
<dd>Sets the umask while creating files. If not specified, the current process umask is used. All directories are created with mode 0777 (ANDed with the umask), and files are created with the owner, group, and user mode bits set to the owner mode bits of the relevant AFS file (ANDed with the umask).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command restores the contents of the dumpfile in <i>sample.dump</i> to the directory <i>/tmp/sample.2009-05-17</i>, but having all mountpoints inside the volume point to AFS (note that this requires knowledge of where <i>sample</i> is mounted in AFS):</p>

<pre>   % restorevol -file sample.dump -dir /tmp -extension .2009-05-17 \
       -mountpoint /afs/example.com/sample
   Restoring volume dump of 'sample' to directory '/tmp/sample.2009-05-17'
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have read access to the dump file and write access to the directory into which the dump is restored. If the <b>-mountpoint</b> flag is given, the issuer must also have read access to that directory.</p> <h2>SEE ALSO</h2>
<p><b>salvager</b>(8), <b>voldump</b>(8), <b>vos_dump</b>(1), <b>vos_restore</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009 Steven Jenkins &lt;steven@endpoint.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Steven Jenkins for OpenAFS.</p>
