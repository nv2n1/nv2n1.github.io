---
title: "volscan(8)"
name: "volscan"
section: "8"
letter: "v"
url: "/docs/linux/man/8-volscan/"
description: "volscan – Produces detailed information about AFS volumes"
---

<p>volscan – Produces detailed information about AFS volumes</p> <h2>SYNOPSIS</h2>
<pre><code>volscan
[-checkout]
[-partition &lt;AFS partition name or id&gt;]
[-volumeid &lt;Volume id&gt;]
[-type &lt;Volume types (rw, ro, bk)&gt;+]
[-find &lt;Objects to find (file, dir, mount, symlink, acl)&gt;+]
[-output &lt;Column&gt;+]
[-delim &lt;Output field delimiter&gt;]
[-noheading]
[-ignore-magic]
[-help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>volscan</b> command displays volume meta-data stored on AFS file servers. The output is intended for debugging purposes and is meaningful to someone familiar with the internal structure of AFS volumes. The <b>volscan</b> command must be issued directly on a file server machine as the root superuser. The <b>volscan</b> command does not modify volume information.</p>
<p>The <b>volscan</b> command will produce output for all the volumes on the file server by default. To display output for the volumes in one partition only, include the <b>-partition</b> argument. To display output for one volume only, include the <b>-partition</b> and <b>-volumeid</b> arguments.</p>
<p>The <b>volscan</b> command will produce output for read-write, read-only, and backup volumes by default. To limit the output to particular types of volumes, include the <b>-type</b> argument with one or more volume types (&quot;rw&quot;, &quot;ro&quot;, &quot;bk&quot;).</p>
<p>The <b>volscan</b> command will produce output for each type of vnode object found in the volumes scanned. The command will output information for files, directories, AFS mount points, and symbolic links by default. The <b>volscan</b> command can output access control lists (ACLs) for directory vnode objects scanned. To limit the output to particular types of vnode objects, or to output access control lists (ACLs), include the <b>-find</b> argument with one or more object types (&quot;file&quot;, &quot;dir&quot;, &quot;mount&quot;, &quot;symlink&quot;, &quot;acl&quot;).</p>
<p>The output of the <b>volscan</b> command is tabular. The output consists of an optional heading line, followed by zero or more lines of delimiter separated values. By default, the output values are the file server hostname (&quot;host&quot;), the object type (&quot;desc&quot;), the vnode FID (&quot;fid&quot;), the vnode data version (&quot;dv&quot;), and the directory path (&quot;path&quot;). The directory path is relative to the root directory of the volume. When &quot;acl&quot; is included as an argument to &quot;-find&quot;, the default output values also include the user/group id (&quot;aid&quot;) and the access rights (&quot;arights&quot;). To specify different output values, include the &quot;-output&quot; argument with one or more column names. See OUTPUT for the column names.</p>
<p>Values are space delimited by default. To use a different delimiter character, include the <b>-delim</b> argument. Include the <b>-noheading</b> flag to suppress the output heading line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-checkout</b></dt> 
<dd>Checkout the specified volume from the running file server. This ensures that the file server or other processes will not be modifying volume meta-data at the same time we are trying to read it, leading to invalid or incorrect results.</dd> 
<dt><b>-partition</b> &lt;<i>partition name or id</i>&gt;+</dt> 
<dd>Specifies the partition that houses each volume for which to produce output. Use the format <i>/vicepxx</i> or <i>xx</i>, where <i>xx</i> is one or two lowercase letters. <p>This argument can be omitted if the current working directory is the mount location for an AFS server partition. If the current working directory is not the mount location for an AFS server partition, the command produces output for every volume on all local AFS server partitions.</p> </dd> 
<dt><b>-volumeid</b> &lt;<i>volume id</i>&gt;+</dt> 
<dd>Specifies the ID number of one volume for which to produce output. The <b>-partition</b> argument must be provided along with this one unless the current working directory is the mount location for the AFS server partition that houses the volume.</dd> 
<dt><b>-type</b> &lt;<i>Volume types: rw, ro, bk</i>&gt;+</dt> 
<dd>Limit the volumes to be scanned by read/write, read-only, or backup volumes. Specify one or more of &quot;rw&quot;&lt;rw&gt;, &quot;ro&quot;, &quot;bk&quot;. The <b>volscan</b> command will scan all types of volumes by default.</dd> 
<dt><b>-find</b> &lt;<i>Objects to find: file, dir, mount, symlink, acl</i>&gt;+</dt> 
<dd>Output the specified volume objects within the scanned volumes. Specify one or more of &quot;file&quot;, &quot;dir&quot;, &quot;mount&quot;, &quot;symlink&quot;, &quot;acl&quot;. By default, the <b>volscan</b> command will find &quot;file&quot;, &quot;dir&quot;, &quot;mount&quot;, &quot;symlink&quot; objects.</dd> 
<dt><b>-output</b> &lt;<i>Column</i>&gt;+</dt> 
<dd>The <b>-output</b> argument specifies the output columns produced by the <b>volscan</b> command. See the OUTPUT section for &lt;<i>Column</i>&gt; names. <p>The default output columns are the file server hostname (&quot;host&quot;), the object type (&quot;desc&quot;), the vnode FID (&quot;fid&quot;), the vnode data version (&quot;dv&quot;), and the directory path (&quot;path&quot;). When &quot;acl&quot; is included as an argument to &quot;-find&quot;, the default output values also include the user/group id (&quot;aid&quot;) and the access rights (&quot;arights&quot;).</p> </dd> 
<dt><b>-delim</b> &lt;<i>Output field delimiter</i>&gt;</dt> 
<dd>The <b>-delim</b> argument specifies the record delimiter character. The default value is the space (' ') character.</dd> 
<dt><b>-noheading</b></dt> 
<dd>The <b>-noheading</b> flags prevents the <b>volscan</b> command from printing the heading line.</dd> 
<dt><b>-ignore-magic</b></dt> 
<dd>Display vnodes even with incorrect vnode magic numbers. By default, the <b>volscan</b> command will not process vnodes objects with incorrect vnode magic numbers.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The following column names are valid for the <b>-output</b> argument:</p>
<dl> 
<dt>&quot;host&quot;</dt> 
<dd>The hostname of the current machine. This field may be useful when combining the <b>volscan</b> output from several hosts.</dd> 
<dt>&quot;desc&quot;</dt> 
<dd>The descriptive name of the type of volume object. Values are &quot;file&quot;, &quot;dir&quot;, &quot;symlink&quot;, &quot;mount&quot;, and &quot;acl&quot;.</dd> 
<dt>&quot;vid&quot;</dt> 
<dd>The numeric volume id.</dd> 
<dt>&quot;offset&quot;</dt> 
<dd>The vnode index table offset.</dd> 
<dt>&quot;vtype&quot;</dt> 
<dd>The volume type. Values are &quot;RW&quot;, &quot;RO&quot;, &quot;BK&quot;.</dd> 
<dt>&quot;vname&quot;</dt> 
<dd>The volume name.</dd> 
<dt>&quot;part&quot;</dt> 
<dd>The partition path.</dd> 
<dt>&quot;partid&quot;</dt> 
<dd>The AFS partition id.</dd> 
<dt>&quot;fid&quot;</dt> 
<dd>The AFS File Identifier (FID).</dd> 
<dt>&quot;path&quot;</dt> 
<dd>The directory path and filename. The path is relative to the volume root directory.</dd> 
<dt>&quot;target&quot;</dt> 
<dd>The symlink target. Empty if the vnode is not a symlink.</dd> 
<dt>&quot;mount&quot;</dt> 
<dd>The mount point value. Empty if the vnode is not a mount point. See &quot;fs lsmount&quot; for the mount point value format.</dd> 
<dt>&quot;mtype&quot;</dt> 
<dd>The mount point type. Empty if the vnode is not a mount point. Values are '#' for regular mount points and '%' for read-write mount points.</dd> 
<dt>&quot;mcell&quot;</dt> 
<dd>The mount point target cell. Empty if the vnode is not a cellular mount point.</dd> 
<dt>&quot;mvol&quot;</dt> 
<dd>The mount point target volume. Empty if the vnode is not a mount point.</dd> 
<dt>&quot;aid&quot;</dt> 
<dd>Access entry user or group id. Empty if the object is not an ACL.</dd> 
<dt>&quot;arights&quot;</dt> 
<dd>Access entry rights. Empty if the object is not an ACL.</dd> 
<dt>&quot;vntype&quot;</dt> 
<dd>The vnode type. Values are &quot;file&quot;, &quot;dir&quot;, &quot;symlink&quot;.</dd> 
<dt>&quot;cloned&quot;</dt> 
<dd>The vnode cloned flag. Values are &quot;y&quot; or &quot;n&quot;.</dd> 
<dt>&quot;mode&quot;</dt> 
<dd>The vnode Unix mode bits, as an octal number.</dd> 
<dt>&quot;links&quot;</dt> 
<dd>The vnode link count.</dd> 
<dt>&quot;length&quot;</dt> 
<dd>The vnode data length.</dd> 
<dt>&quot;uniq&quot;</dt> 
<dd>The vnode uniquifier number.</dd> 
<dt>&quot;dv&quot;</dt> 
<dd>The vnode data version number.</dd> 
<dt>&quot;inode&quot;</dt> 
<dd>The vnode inode number. This is an internally used number on namei file servers.</dd> 
<dt>&quot;namei&quot;</dt> 
<dd>The vnode namei path.</dd> 
<dt>&quot;modtime&quot;</dt> 
<dd>The vnode modification time.</dd> 
<dt>&quot;author&quot;</dt> 
<dd>The vnode author user id.</dd> 
<dt>&quot;owner&quot;</dt> 
<dd>The vnode Unix owner id.</dd> 
<dt>&quot;parent&quot;</dt> 
<dd>The parent directory vnode number.</dd> 
<dt>&quot;magic&quot;</dt> 
<dd>The vnode magic number.</dd> 
<dt>&quot;lock&quot;</dt> 
<dd>The vnode lock count and time. The format is &lt;<i>count</i>&gt;.&lt;<i>time</i>&gt;, where &lt;<i>time</i>&gt; is the epoch time.</dd> 
<dt>&quot;smodtime&quot;</dt> 
<dd>The vnode server modify time.</dd> 
<dt>&quot;group&quot;</dt> 
<dd>The vnode unix group id.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command displays the FID, data version, and relative path for each vnode object in a volume.</p>

<pre>    # volscan -partition a -volumeid 536870916
    HOST DESC FID DV PATH
    fs1 dir 536870916.1.1 3 /
    fs1 mount 536870916.2.2 0 /test
    fs1 mount 536870916.4.3 0 /xyzzy
</pre>
<p>The following command displays the AFS mount points in all the read-write volumes on the file server. For each mount point the following is shown: the volume containing the mount point, the type of mount point, regular (&quot;#&quot;) or read-write (&quot;%&quot;), the target cell (or &quot;-&quot; if not a cellular mount point), the name of the target volume, the path of the mount point within the volume (relative to the volume root directory).</p>

<pre>    # volscan -type rw -find mount -output vid mtype mcell mvol path -noheading
    536870915 # - test /test
    536870912 # example.com root.cell /example.com
    536870912 % example.com root.cell /.example.com
</pre>
<p>The following command displays access control lists for a volume.</p>

<pre>    # volscan -partition a -volumeid 536870918 -find acl \
        -output fid aid arights path -delim : -noheading
    536870918.1.1:-204:+rlidwka:/
    536870918.1.1:-101:+rl:/
    536870918.3.3:-204:+rlidwka:/xyzzy
    536870918.3.3:-101:+rl:/xyzzy
    536870918.3.3:1027:+rlidwk:/xyzzy
</pre>
<p>The following commands find files which have unix permissions bit 04000 (&quot;suid&quot;) or 02000 (&quot;sgid&quot;):</p>

<pre>    # volscan -find file -output fid mode -noheading | \
       perl -lane 'print if oct($F[1]) &amp; 06000'
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>volinfo</b>(8), <b>vldb.DB0</b>(5), <b>volserver</b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2014 Sine Nomine Associates. All Rights Reserved.</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Michael Meffie for OpenAFS.</p>
