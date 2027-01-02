---
title: "fs_setcell(1)"
name: "fs_setcell"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_setcell/"
description: "fs_setcell – Configures permissions for setuid programs from specified cells"
---

<p>fs_setcell – Configures permissions for setuid programs from specified cells</p> <h2>SYNOPSIS</h2>
<p>fs setcell -cell &lt;cell name&gt;+ [-suid] [-nosuid] [-help]</p><p>fs setce -c &lt;cell name&gt;+ [-s] [-n] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs setcell</b> command sets whether the Cache Manager allows programs (and other executable files) from each cell named by the <b>-cell</b> argument to run with setuid permission. By default, the Cache Manager allows programs from its home cell to run with setuid permission, but not programs from any foreign cells. A program belongs to the same cell as the file server machine that houses the volume in which the program's binary file resides, as specified in the file server machine's <i>/etc/openafs/server/ThisCell</i> file. The Cache Manager determines its own home cell by reading the <i>/etc/openafs/ThisCell</i> file at initialization.</p>
<p>To enable programs from each specified cell to run with setuid permission, include the <b>-suid</b> flag. To prohibit programs from running with setuid permission, include the <b>-nosuid</b> flag, or omit both flags.</p>
<p>The <b>fs setcell</b> command directly alters a cell's setuid status as recorded in kernel memory, so rebooting the machine is unnecessary. However, non-default settings do not persist across reboots of the machine unless the appropriate <b>fs setcell</b> command appears in the machine's AFS initialization file.</p>
<p>To display a cell's setuid status, issue the <b>fs getcellstatus</b> command.</p> <h2>CAUTIONS</h2>
<p>AFS does not recognize effective UID: if a setuid program accesses AFS files and directories, it does so using the current AFS identity of the AFS user who initialized the program, not of the program's owner. Only the local file system recognizes effective UID.</p>
<p>Only members of the system:administrators group can turn on the setuid mode bit on an AFS file or directory.</p>
<p>When the setuid mode bit is turned on, the UNIX &quot;ls -l&quot; command displays the third user mode bit as an &quot;s&quot; instead of an &quot;x&quot;. However, the &quot;s&quot; does not appear on an AFS file or directory unless setuid permission is enabled for the cell in which the file resides.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;+</dt> 
<dd>Names each cell for which to set setuid status. Provide the fully qualified domain name, or a shortened form that disambiguates it from the other cells listed in the local <i>/etc/openafs/CellServDB</i> file.</dd> 
<dt><b>-suid</b></dt> 
<dd>Allows programs from each specified cell to run with setuid privilege. Provide it or the <b>-nosuid</b> flag, or omit both flags to disallow programs from running with setuid privilege.</dd> 
<dt><b>-nosuid</b></dt> 
<dd>Prevents programs from each specified cell from running with setuid privilege. Provide it or the <b>-suid</b> flag, or omit both flags to disallow programs form running with setuid privilege.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command enables executable files from the Example Organization cell to run with setuid privilege on the local machine:</p>

<pre>   % fs setcell -cell example.org -suid
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser root.</p> <h2>SEE ALSO</h2>
<p><b>fs_getcellstatus</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
