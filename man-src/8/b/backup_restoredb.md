---
title: "backup_restoredb(8)"
name: "backup_restoredb"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_restoredb/"
description: "backup_restoredb – Restores a saved copy of the Backup Database"
---

<p>backup_restoredb – Restores a saved copy of the Backup Database</p> <h2>SYNOPSIS</h2>
<p>backup restoredb [-portoffset &lt;TC port offset&gt;] [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup res [-p &lt;TC port offset&gt;] [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup restoredb</b> command restores to the Backup Server machine's local disk a version of the Backup Database previously written to tape by using the <b>backup savedb</b> command.</p>
<p>(If the &quot;FILE YES&quot; instruction appears in the <i>/var/lib/openafs/backup/CFG_device_name</i> file associated with the specified port offset, then the <b>backup restoredb</b> command restores data from the backup data file listed for that port offset in the Tape Coordinator's <i>/var/lib/openafs/backup/tapeconfig</i> file, instead of from tape. For the sake of clarity, the following text refers to tapes only, but the Backup System handles backup data files in much the same way.)</p>
<p>The most common reason to run this command is to replace a corrupted or otherwise damaged Backup Database; use the <b>backup dbverify</b> command to determine the database's status. The command can also be used to restore records that were removed from the database when the <b>-archive</b> argument was included on a previous <b>backup savedb</b> command.</p>
<p>The command completely overwrites the existing Backup Database records for volume sets, Tape Coordinators, and the dump hierarchy with the corresponding information from the saved version. It does not overwrite existing dump records, but instead interleaves the records from the copy being restored. If both the existing database (on the Backup Server machine's disk) and the copy being restored include a record about the same dump, the Backup System retains the one in the existing database.</p>
<p>The Tape Coordinator's default response to this command is to access the first tape it needs by invoking the &quot;MOUNT&quot; instruction in the local <i>/var/lib/openafs/backup/CFG_device_name</i> file, or by prompting the backup operator to insert the tape if there is no &quot;MOUNT&quot; instruction. However, if the &quot;AUTOQUERY NO&quot; instruction appears in the <i>CFG_device_name</i> file, or if the issuer of the <b>butc</b> command included the <b>-noautoquery</b> flag, the Tape Coordinator instead expects the tape to be in the device already. If it is not, or is the wrong tape, the Tape Coordinator invokes the &quot;MOUNT&quot; instruction or prompts the operator. It also invokes the &quot;MOUNT&quot; instruction or prompts for any additional tapes needed to complete the restore operation; the backup operator must arrange to provide them.</p> <h2>CAUTIONS</h2>
<p>If the database is corrupted, do not attempt to restore a saved database on top of it. Instead, use the instructions for repairing a corrupted database in the <i>OpenAFS Administration Guide</i> chapter about performing backup operations.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-portoffset</b> &lt;<i>TC port offset</i>&gt;</dt> 
<dd>Specifies the port offset number of the Tape Coordinator handling the tapes for this operation.</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example shows the Backup Database being restored from the Tape Coordinator with port offset 0:</p>

<pre>   % backup restoredb
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server is running, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>butc</b>(5), <b>backup</b>(8), <b>backup_dbverify</b>(8), <b>backup_savedb</b>(8), <b>butc</b>(8)</p>
<p>The <i>OpenAFS Administration Guide</i> at &lt;http://docs.openafs.org/AdminGuide/&gt;.</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
