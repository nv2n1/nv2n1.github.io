---
title: "backup_dbverify(8)"
name: "backup_dbverify"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_dbverify/"
description: "backup_dbverify – Checks the integrity of the Backup Database"
---

<p>backup_dbverify – Checks the integrity of the Backup Database</p> <h2>SYNOPSIS</h2>
<p>backup dbverify [-detail] [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup db [-d] [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup dbverify</b> command checks the integrity of the Backup Database. The command's output indicates whether the Backup Database is damaged (data is corrupted) or not. If the Backup Database is undamaged, it is safe to continue using it. If it is corrupted, discontinue any backup operations until it is repaired.</p> <h2>CAUTIONS</h2>
<p>While this command runs, no other backup operation can access the Backup Database; the other commands do not run until this command completes. Avoid issuing this command when other backup operations are likely to run. The <b>backup savedb</b> command repairs some types of corruption.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-detail</b></dt> 
<dd>Reports the number of orphaned blocks found, any inconsistencies, and the name of the server machine running the Backup Server that is checking its copy of the database.</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The command displays one of the following two messages:</p>
<dl> 
<dt>Database OK</dt> 
<dd>The database is undamaged and can be used.</dd> 
<dt>Database not OK</dt> 
<dd>The database is damaged. You can use the backup savedb command to repair many kinds of corruption as it creates a backup copy. For more detailed instructions, see the <i>OpenAFS Administration Guide</i> chapter about performing backup operations.</dd>
</dl>
<p>The <b>-detail</b> flag provides additional information:</p>
<ul> <li>The number of <i>orphan blocks</i> found. These are ranges of memory that the Backup Server preallocated in the database but cannot use. Orphan blocks do not interfere with database access, but do waste disk space. To free the unusable space, dump the database to tape by using the <b>backup</b> <b>savedb</b> command, and then restore it by using the <b>backup restoredb</b> command.</li> <li>Any inconsistencies in the database, such as invalid hostnames for Tape Coordinator machines.</li> <li>The name of the database server machine on which the Backup Database was checked, designated as the &quot;Database checker&quot;. For a detailed trace of the verification operation, see the <i>/var/log/openafs/BackupLog</i> file on the indicated machine. You can use the <b>bos getlog</b> command to display it.</li>
</ul> <h2>EXAMPLES</h2>
<p>The following command confirms that the Backup Database is undamaged:</p>

<pre>   % backup dbverify
   Database OK
</pre>
<p>The following command confirms that the Backup Database is undamaged and that it has no orphan blocks or invalid Tape Coordinator entries. The Backup Server running on the machine &quot;db1.example.com&quot; checked its copy of the Database.</p>

<pre>   % backup dbverify -detail
   Database OK
   Orphan blocks 0
   Database checker was db1.example.com
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server is running, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>BackupLog</b>(5), <b>backup</b>(8), <b>backup_restoredb</b>(8), <b>backup_savedb</b>(8), <b>bos_getlog</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
