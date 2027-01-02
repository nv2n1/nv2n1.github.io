---
title: "fs_mkmount(1)"
name: "fs_mkmount"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_mkmount/"
description: "fs_mkmount – Creates a mount point for a volume"
---

<p>fs_mkmount – Creates a mount point for a volume</p> <h2>SYNOPSIS</h2>
<p>fs mkmount -dir &lt;directory&gt; -vol &lt;volume name&gt; [-cell &lt;cell name&gt;] [-rw] [-fast] [-help]</p><p>fs mk -d &lt;directory&gt; -v &lt;volume name&gt; [-c &lt;cell name&gt;] [-r] [-f] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs mkmount</b> command creates a mount point for the volume named by the <b>-vol</b> argument at the location in the AFS file space specified by the <b>-dir</b> argument. The mount point looks like a standard directory element, and serves as the volume's root directory, but is actually a special file system object that refers to an AFS volume. When the Cache Manager first encounters a given mount point during pathname traversal, it contacts the VL Server to learn which file server machines house the indicated volume, then fetches a copy of the volume's root directory from the appropriate file server machine.</p>
<p>It is possible, although not recommended, to create more than one mount point to a volume. The Cache Manager can become confused if a volume is mounted in two places along the same path through the filespace.</p>
<p>The Cache Manager observes three basic rules as it traverses the AFS filespace and encounters mount points:</p>
<dl> 
<dt>Rule 1: Access Backup and Read-only Volumes When Specified</dt> 
<dd>When the Cache Manager encounters a mount point that specifies a volume with either a &quot;.readonly&quot; or a &quot;.backup&quot; extension, it accesses that type of volume only. If a mount point does not have either a &quot;.backup&quot; or &quot;.readonly&quot; extension, the Cache Manager uses Rules 2 and 3. <p>For example, the Cache Manager never accesses the read/write version of a volume if the mount point names the backup version. If the specified version is inaccessible, the Cache Manager reports an error.</p> </dd> 
<dt>Rule 2: Follow the Read-only Path When Possible</dt> 
<dd>If a mount point resides in a read-only volume and the volume that it references is replicated, the Cache Manager attempts to access a read-only copy of the volume; if the referenced volume is not replicated, the Cache Manager accesses the read/write copy. The Cache Manager is thus said to prefer a <i>read-only path</i> through the filespace, accessing read-only volumes when they are available. <p>The Cache Manager starts on the read-only path in the first place because it always accesses a read-only copy of the <b>root.afs</b> volume if it exists; the volume is mounted at the root of a cell's AFS filespace (named <i>/afs</i> by convention). That is, if the &quot;root.afs&quot; volume is replicated, the Cache Manager attempts to access a read-only copy of it rather than the read/write copy. This rule then keeps the Cache Manager on a read-only path as long as each successive volume is replicated. The implication is that both the &quot;root.afs&quot; and &quot;root.cell&quot; volumes must be replicated for the Cache Manager to access replicated volumes mounted below them in the AFS filespace. The volumes are conventionally mounted at the <i>/afs</i> and <i>/afs/cellname</i> directories, respectively.</p> </dd> 
<dt>Rule 3: Once on a Read/write Path, Stay There</dt> 
<dd>If a mount point resides in a read/write volume and the volume name does not have a &quot;.readonly&quot; or a &quot;.backup&quot; extension, the Cache Manager attempts to access only the read/write version of the volume. The access attempt fails with an error if the read/write version is inaccessible, even if a read-only version is accessible. In this situation the Cache Manager is said to be on a <i>read/write path</i> and cannot switch back to the read-only path unless mount point explicitly names a volume with a &quot;.readonly&quot; extension. (Cellular mount points are an important exception to this rule, as explained in the following discussion.</dd>
</dl>
<p>There are three types of mount points, each appropriate for a different purpose because of the manner in which the Cache Manager interprets them.</p>
<ul> <li>When the Cache Manager crosses a <i>regular</i> mount point, it obeys all three of the mount point traversal rules previously described. To create a regular mount point, include only the required <b>-dir</b> and <b>-vol</b> arguments to the <b>fs mkmount</b> command.</li> <li>When the Cache Manager crosses a <i>read/write</i> mount point, it attempts to access only the volume version named in the mount point. If the volume name is the base (read/write) form, without a &quot;.readonly&quot; or &quot;.backup&quot; extension, the Cache Manager accesses the read/write version of the volume, even if it is replicated. In other words, the Cache Manager disregards the second mount point traversal rule when crossing a read/write mount point: it switches to the read/write path through the filespace. <p>To create a read/write mount point, include the <b>-rw</b> flag on the <b>fs</b> <b>mkmount</b> command. It is conventional to create only one read/write mount point in a cell's filespace, using it to mount the cell's &quot;root.cell&quot; volume just below the AFS filespace root (by convention, <i>/afs/.cellname</i>). See the <i>OpenAFS Quick Start Guide</i> for instructions and the chapter about volume management in the <i>OpenAFS</i> <i>Administration Guide</i> for further discussion.</p> <p>Creating a read/write mount point for a read-only or backup volume is acceptable, but unnecessary. The first rule of mount point traversal already specifies that the Cache Manager accesses them if the volume name in a regular mount point has a &quot;.readonly&quot; or &quot;.backup&quot; extension.</p> </li> <li>When the Cache Manager crosses a <i>cellular</i> mount point, it accesses the indicated volume in the specified cell, which is normally a foreign cell. (If the mount point does not name a cell along with the volume, the Cache Manager accesses the volume in the cell where the mount point resides.) The Cache Manager disregards the third mount point traversal rule when crossing a regular cellular mount point: it accesses a read-only version of the volume if it is replicated, even if the volume that houses the mount point is read/write. Switching to the read-only path in this way is designed to avoid imposing undue load on the file server machines in foreign cells. <p>To create a regular cellular mount point, include the <b>-cell</b> argument on the <b>fs mkmount</b> command. It is conventional to create cellular mount points only at the second level in a cell's filespace, using them to mount foreign cells' <b>root.cell</b> volumes just below the AFS filespace root (by convention, at <i>/afs/foreign_cellname</i>). The mount point enables local users to access the foreign cell's filespace, assuming they have the necessary permissions on the ACL of the volume's root directory and that there is an entry for the foreign cell in each local client machine's <i>/etc/openafs/CellServDB</i> file. In the output of the <b>fs lsmount</b> command, the cell name and a colon (&quot;:&quot;) appear between the initial number sign and the volume name in a regular cellular mount point name.</p> </li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-dir</b> &lt;<i>directory</i>&gt;+</dt> 
<dd>Names the directory to create as a mount point. The directory must not already exist. Relative pathnames are interpreted with respect to the current working directory. <p>Specify the read/write path to the directory, to avoid the failure that results from attempting to create a new mount point in a read-only volume. By convention, the read/write path is indicated by placing a period before the cell name at the pathname's second level (for example, <i>/afs/.example.com</i>). For further discussion of the concept of read/write and read-only paths through the filespace, see &quot;DESCRIPTION&quot;.</p> </dd> 
<dt><b>-vol</b> &lt;<i>volume name</i>&gt;</dt> 
<dd>Specifies the name or volume ID number of the volume to mount. If appropriate, add the &quot;.readonly&quot; or &quot;.backup&quot; extension to the name, or specify the appropriate volume ID number.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which the volume resides (creates a cellular mount point). Provide the fully qualified domain name, or a shortened form that disambiguates it from the other cells listed in the local <i>/etc/openafs/CellServDB</i> file. <p>If this argument is omitted, no cell indicator appears in the mount point. When the Cache Manager interprets it, it assumes that the volume named in the mount point resides in the same cell as the volume that houses the mount point.</p> </dd> 
<dt><b>-rw</b></dt> 
<dd>Creates a read/write mount point. Omit this flag to create a regular mount point.</dd> 
<dt><b>-fast</b></dt> 
<dd>Prevents the Volume Location (VL) Server from checking that the volume has a VLDB entry and printing a warning message if it does not. Whether or not this flag is included, the File Server creates the mount point even when the volume has no VLDB entry.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command creates a regular mount point, mounting the volume &quot;user.smith&quot; at <i>/afs/example.com/usr/smith</i>:</p>

<pre>   % cd /afs/example.com/usr
   % fs mkmount -dir smith -vol user.smith
</pre>
<p>The following commands create a read/write mount point and a regular mount point for the Example Corporation cell's &quot;root.cell&quot; volume in that cell's file tree. The second command follows the convention of putting a period at the beginning of the read/write mount point's name.</p>

<pre>   % fs mkmount -dir /afs/example.com -vol root.cell
   % fs mkmount -dir /afs/.example.com -vol root.cell -rw
</pre>
<p>The following command mounts the Example Organization cell's &quot;root.cell&quot; volume in the Example Corporation cell's file tree, creating a regular cellular mount point called <i>/afs/example.org</i>. When a Example Corporation Cache Manager encounters this mount point, it crosses into the Example Organization cell on a read-only path.</p>

<pre>   % fs mkmount -dir /afs/example.org -vol root.cell -c example.org
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have the &quot;i&quot; (insert) and &quot;a&quot; (administer) permissions on the ACL of the directory that is to house the mount point.</p> <h2>SEE ALSO</h2>
<p><b>CellServDB</b>(5), <b>fs_lsmount</b>(1), <b>fs_rmmount</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
