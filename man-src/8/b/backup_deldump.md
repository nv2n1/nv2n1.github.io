---
title: "backup_deldump(8)"
name: "backup_deldump"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_deldump/"
description: "backup_deldump – Deletes a dump level from the Backup Database"
---

<p>backup_deldump – Deletes a dump level from the Backup Database</p> <h2>SYNOPSIS</h2>
<p>backup deldump -dump &lt;dump level name&gt; [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup deld -d &lt;dump level name&gt; [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup deldump</b> command deletes the indicated dump level and all of its child dump levels from the dump hierarchy in the Backup Database. Use the <b>backup listdumps</b> command to display the dump hierarchy.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-dump</b> &lt;<i>dump level name</i>&gt;</dt> 
<dd>Specifies the complete pathname of the dump level to delete.</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command deletes the dump level &quot;/sunday1/monday1&quot; from the dump hierarchy, along with any of its child dump levels.</p>

<pre>   % backup deldump /sunday1/monday1
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server is running, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>backup_adddump</b>(8), <b>backup_listdumps</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
