---
title: "backup_delvolset(8)"
name: "backup_delvolset"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_delvolset/"
description: "backup_delvolset – Deletes one or more volume sets from the Backup Database"
---

<p>backup_delvolset – Deletes one or more volume sets from the Backup Database</p> <h2>SYNOPSIS</h2>
<p>backup delvolset -name &lt;volume set name&gt;+ [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup delvols -n &lt;volume set name&gt;+ [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup delvolset</b> command deletes each volume set named by the <b>-name</b> argument, and the volume entries each contains, from the Backup Database. The <b>backup listvolsets</b> command lists the volume sets (and their volume entries) currently defined in the Backup Database.</p> <h2>CAUTIONS</h2>
<p>Deleting a temporary volume set is possible only within the interactive session in which it was created. Exiting the interactive session also destroys the temporary volume set automatically.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-name</b> &lt;<i>volume set name</i>&gt;+</dt> 
<dd>Names each volume set to delete.</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command deletes the volume set called user and all volume entries in it:</p>

<pre>   % backup delvolset user
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server is running, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>backup_addvolentry</b>(8), <b>backup_addvolset</b>(8), <b>backup_delvolentry</b>(8), <b>backup_listvolsets</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
