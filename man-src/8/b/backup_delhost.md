---
title: "backup_delhost(8)"
name: "backup_delhost"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_delhost/"
description: "backup_delhost – Deletes a Tape Coordinator entry from the Backup Database"
---

<p>backup_delhost – Deletes a Tape Coordinator entry from the Backup Database</p> <h2>SYNOPSIS</h2>
<p>backup delhost -tapehost &lt;tape machine name&gt; [-portoffset &lt;TC port offset&gt;] [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup delh -t &lt;tape machine name&gt; [-p &lt;TC port offset&gt;] [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup delhost</b> command deletes the indicated Tape Coordinator entry from the Backup Database. It is then impossible to submit backup operations to that Tape Coordinator, even if it is still running. To keep configuration information consistent, also remove the corresponding entry from the <i>/var/lib/openafs/backup/tapeconfig</i> file on the Tape Coordinator machine.</p>
<p>To list the Tape Coordinator machines and port offsets defined in the Backup Database, issue the <b>backup listhosts</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-tapehost</b> &lt;<i>tape machine name</i>&gt;</dt> 
<dd>Specifies the hostname of the machine housing the Tape Coordinator to delete.</dd> 
<dt><b>-portoffset</b> &lt;<i>TC port offset</i>&gt;</dt> 
<dd>Specifies the port offset number of the Tape Coordinator to delete. If omitted, it defaults to 0. If provided, it is an integer between 0 (zero) and 58510, and must match the port offset number assigned to the same combination of Tape Coordinator and tape device or file in the <i>/var/lib/openafs/backup/tapeconfig</i> file on the Tape Coordinator machine indicated by the <b>-tapehost</b> argument.</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command deletes the Backup Database entry for the Tape Coordinator with port offset 2 on the Tape Coordinator machine &quot;backup3.example.com&quot;:</p>

<pre>   % backup delhost -tapehost backup3.example.com -portoffset 2
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server is running, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>backup_addhost</b>(8), <b>backup_listhosts</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
