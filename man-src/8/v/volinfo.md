---
title: "volinfo(8)"
name: "volinfo"
section: "8"
letter: "v"
url: "/docs/linux/man/8-volinfo/"
description: "volinfo – Produces detailed statistics about AFS volume headers"
---

<p>volinfo – Produces detailed statistics about AFS volume headers</p> <h2>SYNOPSIS</h2>
<pre><code>volinfo [-checkout] [-vnode] [-date] [-inode] [-itime]
[-part &lt;AFS partition name (default current partition)&gt;+]
[-volumeid &lt;volume id&gt;+] [-header] [-sizeonly]
[-fixheader] [-saveinodes] [-orphaned] [-filenames] [-help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>volinfo</b> command displays detailed statistics about one or more volume headers and the partition that houses them. The command must be issued on a file server machine and by default produces output for every volume on every AFS server partition on the machine. To display output for the volumes on one partition only, include the <b>-part</b> argument. To display output for one volume only, include the <b>-volumeid</b> argument.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-checkout</b></dt> 
<dd>Checkout the specified volume from the running fileserver. This ensures that the fileserver or other processes will not be modifying volume metadata at the same time we are trying to read it, leading to invalid or incorrect results.</dd> 
<dt><b>-vnode</b></dt> 
<dd>Displays a table for each volume which lists the large (directory) and small (file) vnodes in it, in addition to the default output.</dd> 
<dt><b>-date</b></dt> 
<dd>When combined with the <b>-vnode</b> flag, adds the &quot;ServerModTime&quot; field to each vnode entry in the large vnode and small vnode tables, reporting its most recent modification time.</dd> 
<dt><b>-inode</b></dt> 
<dd>When combined with the <b>-vnode</b> flag, adds the &quot;inode&quot; field to each vnode entry in the large vnode and small vnode tables, reporting the associated inode number.</dd> 
<dt><b>-itime</b></dt> 
<dd>When combined with the <b>-vnode</b> flag, displays a change, modification, and access timestamp for each of the large vnode and small vnode tables.</dd> 
<dt><b>-part</b> &lt;<i>partition name or id</i>&gt;+</dt> 
<dd>Specifies the partition that houses each volume for which to produce output. Use the format <i>/vicepxx</i> or <i>xx</i>, where <i>xx</i> is one or two lowercase letters. This argument can be omitted if the current working directory is the mount location for an AFS server partition. If it is not the mount location for an AFS server partition, the command produces output for every volume on all local AFS server partitions.</dd> 
<dt><b>-volumeid</b> &lt;<i>volume id</i>&gt;+</dt> 
<dd>Specifies the ID number of one volume for which to produce output. The <b>-part</b> argument must be provided along with this one unless the current working directory is the mount location for the AFS server partition that houses the volume.</dd> 
<dt><b>-header</b></dt> 
<dd>Displays statistics about the volume header of each volume, in addition to the default output.</dd> 
<dt><b>-sizeonly</b></dt> 
<dd>Displays a single line of output for each volume, reporting the size of various structures associated with it. The default output is suppressed and any flags that modify it (such as <b>-vnode</b>) are ignored.</dd> 
<dt><b>-fixheader</b></dt> 
<dd>Repairs damaged inodes in each volume if possible. If there are any, it reports the action it is taking to repair them. Otherwise, it produces no output in addition to the default output.</dd> 
<dt><b>-saveinodes</b></dt> 
<dd>Creates a file in the current working directory for each inode in each volume. Each file is called <i>TmpInode.vnode_number</i> and contains the inode's contents. The default output is suppressed and any flags that modify it (such as <b>-vnode</b>) are ignored.</dd> 
<dt><b>-orphaned</b></dt> 
<dd>Displays a large vnode and small vnode table for each volume, which lists only orphaned vnodes (vnodes that have no parent). If there are none, the tables are empty (only the headers appear).</dd> 
<dt><b>-filenames</b></dt> 
<dd>When combined with the <b>-vnode</b> flag, adds the full path and file name of the &quot;namei&quot; file which stores the vnode data to each vnode entry in the large vnode and small vnode tables. This option is only available on fileservers which use the &quot;namei&quot; storage format for storing data.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>By default, the command produces several line of statistics for each volume. Adding other options produces or substitutes additional information as described in &quot;OPTIONS&quot;. The output is intended for debugging purposes and is meaningful to someone familiar with the internal structure of volume headers.</p> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>volscan</b>(8), <b>vldb.DB0</b>(5), <b>volserver</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
