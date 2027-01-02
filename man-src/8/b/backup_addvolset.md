---
title: "backup_addvolset(8)"
name: "backup_addvolset"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_addvolset/"
description: "backup_addvolset – Creates a new (empty) volume set"
---

<p>backup_addvolset – Creates a new (empty) volume set</p> <h2>SYNOPSIS</h2>
<p>backup addvolset -name &lt;volume set name&gt; [-temporary] [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup addvols -n &lt;volume set name&gt; [-t] [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup addvolset</b> command creates a new volume set, by default adding it to the Backup Database. It is best that the volume set's name indicate the volume set's contents; for example, define the volume entries in the &quot;user&quot; volume set to match all user volumes. The volume set name must be unique within the Backup Database of the local cell.</p>
<p>After issuing this command, issue the <b>backup addvolentry</b> command to define the volume entries in the volume set.</p>
<p>Sometimes it is convenient to create volume sets without recording them permanently in the Backup Database, for example when using the <b>backup</b> <b>volsetrestore</b> command to restore a group of volumes that were not necessarily backed up together. To create a <i>temporary</i> volume set, include the <b>-temporary</b> flag. A temporary volume set exists only during the lifetime of the current interactive session, so the flag is effective only when used during an interactive session (opened by issuing the <b>backup interactive</b> command). If it is included when the command is issued at the regular command shell prompt, the command appears to succeed, but the volume set is not created. As noted, a temporary volume set ceases to exist when the current interactive session ends, or use the <b>backup delvolset</b> command to delete it before that.</p>
<p>One advantage of temporary volume sets is that the <b>backup addvolset</b> command, and any <b>backup addvolentry</b> commands subsequently used to add volume entries to it, complete more quickly than for regular volume sets, because no records are created in the Backup Database.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-name</b> &lt;<i>volume set name</i>&gt;</dt> 
<dd>Names the new volume set. The name can include up to 31 of any character other than the period. Avoid other metacharacters as well.</dd> 
<dt><b>-temporary</b></dt> 
<dd>Creates a volume set that exists only within the context of the current interactive session. It is not added to the Backup Database.</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command creates a volume set called &quot;sys&quot;:</p>

<pre>   % backup addvolset sys
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server is running, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>backup_addvolentry</b>(8), <b>backup_delvolentry</b>(8), <b>backup_delvolset</b>(8), <b>backup_listvolsets</b>(8), <b>backup_volsetrestore</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
