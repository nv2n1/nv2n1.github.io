---
title: "backup_savedb(8)"
name: "backup_savedb"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_savedb/"
description: "backup_savedb – Creates a saved copy of the Backup Database"
---

<p>backup_savedb – Creates a saved copy of the Backup Database</p> <h2>SYNOPSIS</h2>
<p>backup savedb [-portoffset &lt;TC port offset&gt;] [-archive &lt;date time&gt;+] [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup sa [-p &lt;TC port offset&gt;] [-a &lt;date time&gt;+] [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup savedb</b> command creates a backup copy of the entire Backup Database and writes it to the tape in the device controlled by the Tape Coordinator indicated with the <b>-portoffset</b> argument. If the database is damaged (as reported by the <b>backup dbverify</b> command), this command repairs as much of the corruption as possible as it creates the saved copy. The Backup Server creates a dump record for the saved database in the Backup Database (but in the disk version of the database only, not in the version written to tape).</p>
<p>If the &quot;FILE YES&quot; instruction appears in the <i>/var/lib/openafs/backup/CFG_device_name</i> file associated with the specified port offset, then the <b>backup savedb</b> command dumps the database copy to the backup data file listed for that port offset in the Tape Coordinator's <i>/var/lib/openafs/backup/tapeconfig</i> file, instead of to tape. For the sake of clarity, the following text refers to tapes only, but the Backup System handles backup data files in much the same way.</p>
<p>If the <b>-archive</b> flag is provided, after writing the saved copy of the database the Backup System truncates the copy of the database on disk by deleting volume dump records with timestamps prior to the specified date and time (it does not delete the dump records created by previous <b>backup</b> <b>savedb</b> commands, however).</p>
<p>If the tape to which the database copy is written has an AFS tape name, it must be &quot;Ubik_db_dump.1&quot; or &quot;&lt;NULL&gt;&quot;. Any permanent name is acceptable.</p>
<p>The Tape Coordinator's default response to this command is to access the first tape by invoking the &quot;MOUNT&quot; instruction in the local <i>/var/lib/openafs/backup/CFG_device_name</i> file, or by prompting the backup operator to insert the tape if there is no &quot;MOUNT&quot; instruction. However, if the &quot;AUTOQUERY NO&quot; instruction appears in the <i>CFG_device_name</i> file, or if the issuer of the <b>butc</b> command included the <b>-noautoquery</b> flag, the Tape Coordinator instead expects the tape to be in the device already. If it is not, the Tape Coordinator invokes the &quot;MOUNT&quot; instruction or prompts the operator. It also invokes the &quot;MOUNT&quot; instruction or prompts for any additional tapes needed to complete the operation; the backup operator must arrange to provide them.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-portoffset</b> &lt;<i>TC port offset</i>&gt;</dt> 
<dd>Specifies the port offset number of the Tape Coordinator handling the tapes for this operation.</dd> 
<dt><b>-archive</b> &lt;<i>date time</i>&gt;+</dt> 
<dd>Specifies a date and time; volume dump records with earlier timestamps are deleted from the disk copy of the Backup Database after the Backup System dumps the database (a dump's timestamp appears in the &quot;created&quot; field of the output from the <b>backup dumpinfo</b> command). However, if a dump set contains any dump created after the specified date, none of the dump records associated with the dump set are deleted. Dump records for previous dumps of the database (created with the <b>backup savedb</b> command) are never deleted; use the <b>backup deletedump</b> command to remove them. <p>Provide one of two values:</p> </dd>
</dl> <ul> <li>The string &quot;NOW&quot; to indicate the current date and time, in which case the Backup System deletes all dump records except those for dumps of the Backup Database itself.</li> <li>A date value in the format <i>mm/dd/yyyy</i> [<i>hh:MM</i>]. The month (<i>mm</i>), day (<i>dd</i>), and year (<i>yyyy</i>) are required, and valid values for the year range from 1970 to 2037; higher values are not valid because the latest possible date in the standard UNIX representation is in February 2038. The Backup System automatically reduces any later date to the maximum value. <p>The hour and minutes (<i>hh:MM</i>) are optional, but if provided must be in 24-hour format (for example, the value &quot;14:36&quot; represents 2:36 p.m.). If omitted, the time defaults to 59 seconds after midnight (00:00:59 hours). Similarly, the <b>backup</b> command interpreter automatically adds 59 seconds to any time value provided. In both cases, adding 59 seconds compensates for how the Backup Database and <b>backup dumpinfo</b> command represent dump creation times in hours and minutes only. That is, the Database records a creation timestamp of &quot;20:55&quot; for any dump created between 20:55:00 and 20:55:59. Automatically adding 59 seconds to a time thus includes the records for all dumps created during that minute.</p> </li>
</ul> 
<dl> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example writes a copy of the Backup Database to the tape device controlled by the Tape Coordinator with port offset 1:</p>

<pre>   % backup savedb -portoffset 1
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server is running, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>butc</b>(5), <b>backup</b>(8), <b>backup_dbverify</b>(8), <b>backup_restoredb</b>(8), <b>butc</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
