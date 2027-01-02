---
title: "backup_listhosts(8)"
name: "backup_listhosts"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_listhosts/"
description: "backup_listhosts – Lists Tape Coordinators registered in the Backup Database"
---

<p>backup_listhosts – Lists Tape Coordinators registered in the Backup Database</p> <h2>SYNOPSIS</h2>
<p>backup listhosts [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup listh [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup listhosts</b> command displays the Backup Database record of the port offset numbers defined for Tape Coordinator machines. A Tape Coordinator must have an entry in the list to be available for backup operations.</p>
<p>The existence of an entry does not necessarily indicate that the Tape Coordinator process (<b>butc</b>) is currently running at that port offset. To check, issue the <b>backup status</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>After a &quot;Tape hosts:&quot; header, the output reports two things about each Tape Coordinator currently defined in the Backup Database:</p>
<ul> <li>The hostname of the machine housing the Tape Coordinator. The format of this name depends on the hostname format used when the <b>backup addhost</b> command was issued.</li> <li>The Tape Coordinator's port offset number.</li>
</ul>
<p>The Tape Coordinators appear in the order in which they were added to the Backup Database.</p> <h2>EXAMPLES</h2>
<p>The following example shows the result of the command in the Example Corporation cell:</p>

<pre>   % backup listhosts
   Tape hosts:
       Host backup1.example.com, port offset 0
       Host backup1.example.com, port offset 1
       Host backup3.example.com, port offset 4
       Host backup2.example.com, port offset 3
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server is running, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>backup_addhost</b>(8), <b>backup_delhost</b>(8), <b>backup_status</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
