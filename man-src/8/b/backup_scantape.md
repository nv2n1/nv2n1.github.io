---
title: "backup_scantape(8)"
name: "backup_scantape"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_scantape/"
description: "backup_scantape – Extracts dump information from a tape"
---

<p>backup_scantape – Extracts dump information from a tape</p> <h2>SYNOPSIS</h2>
<p>backup scantape [-dbadd] [-portoffset &lt;TC port offset&gt;] [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup sc [-d] [-p &lt;TC port offset&gt;] [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup scantape</b> command extracts information from the dump labels and volume headers on the tape in the device controlled by the Tape Coordinator indicated by the <b>-portoffset</b> argument. The Tape Coordinator displays the information for each volume in its window as soon as it extracts it (rather than waiting until it has scanned the entire tape).</p>
<p>(If the &quot;FILE YES&quot; instruction appears in the <i>/var/lib/openafs/backup/CFG_device_name</i> file associated with the specified port offset, then the <b>backup scantape</b> command extracts dump information from the backup data file named in that port offset's entry in the <i>/var/lib/openafs/backup/tapeconfig</i> file on the Tape Coordinator machine, rather than from a tape. For the sake of clarity, the following text refers to tapes only, but the Backup System handles backup data files in much the same way.)</p>
<p>If the <b>-dbadd</b> flag is provided, the backup scantape command creates new dump and volume records in the Backup Database for the scanned information. However, if it finds that a record already exists in the database for the same dump, it terminates the scanning operation.</p>
<p>The scanning operation works only on tapes containing volume data. The command fails with an error message if the tape contains a copy of the Backup Database (was created with the <b>backup savedb</b> command, or has the AFS tape name &quot;Ubik_db_dump.1&quot;).</p>
<p>The Tape Coordinator's default response to this command is to access the tape by invoking the &quot;MOUNT&quot; instruction in the <i>CFG_device_name</i> file, or by prompting the backup operator to insert the tape if there is no &quot;MOUNT&quot; instruction. However, if the &quot;AUTOQUERY NO&quot; instruction appears in the <i>CFG_device_name</i> file, or if the issuer of the <b>butc</b> command included the <b>-noautoquery</b> flag, the Tape Coordinator instead expects the tape to be in the device already. If it is not, the Tape Coordinator invokes the &quot;MOUNT&quot; instruction or prompts the operator.</p>
<p>To terminate a tape scanning operation in interactive mode, issue the <b>backup kill</b> command. In noninteractive mode, the only choice is to use a termination signal such as Ctrl-C to halt the Tape Coordinator completely.</p> <h2>CAUTIONS</h2>
<p>A scanning operation does not have to begin with the first tape in a dump set, but the Backup System can process tapes only in sequential order after the initial tape provided. The Tape Coordinator automatically requests any subsequent tapes by invoking the &quot;MOUNT&quot; instruction in the local <i>/var/lib/openafs/backup/CFG_device_name</i> file, or by prompting the operator if there is no &quot;MOUNT&quot; instruction.</p>
<p>The Tape Coordinator's success in scanning a tape that is corrupted or damaged depends on the extent of the damage and what type of data is corrupted. It can almost always scan the tape successfully up to the point of damage. If the damage is minor, the Tape Coordinator can usually skip over it and scan the rest of the tape, but more major damage can prevent further scanning. Because a scanning operation can start on any tape in a dump set, damage on one tape does not prevent scanning of the others in the dump set. However, it is possible to scan either the tapes that precede the damaged one or the ones that follow it, but not both.</p>
<p>If a tape is relabeled with the backup labeltape command, it is not possible to recover data from it for the purposes of rebuilding the Backup Database.</p>
<p>If the <b>-dbadd</b> flag is included on the command, it is best not to terminate the tape scanning operation before it completes (for example, by issuing the <b>backup kill</b> command in interactive mode). The Backup System writes a new record in the Backup Database for each dump as soon as it scans the relevant information on the tape, and so it possibly has already written new records. If the operator wants to rerun the scanning operation, he or she must locate and remove the records created during the terminated operation: the second operation exits automatically if it finds that a record that it needs to create already exists.</p>
<p>If the <b>-dbadd</b> flag is included and the first tape provided is not the first tape in the dump set, the following restrictions apply:</p>
<ul> <li>If the first data on the tape is a continuation of a volume that begins on the previous (unscanned) tape in the dump set, the Backup System does not add a record for that volume to the Backup Database.</li> <li>The Backup System must read the marker that indicates the start of an appended dump to add database records for the volumes in it. If the first volume on the tape belongs to an appended dump, but is not immediately preceded by the appended-dump marker, the Backup System does not create a Backup Database record for it or any subsequent volumes that belong to that appended dump.</li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-dbadd</b></dt> 
<dd>Adds the information extracted from the tape to the Backup Database (but only if the database does not already contain an entry with the same dump ID number).</dd> 
<dt><b>-portoffset</b> &lt;<i>TC port offset</i>&gt;</dt> 
<dd>Specifies the port offset number of the Tape Coordinator handling the tapes for this operation.</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>For every dump on a tape, the backup scantape command displays in the Tape Coordinator window the dump label and the volume header of each volume in the dump. If a dump spans more than one tape, the dump label does not repeat at the beginning of subsequent tapes.</p>
<p>A dump label contains the following fields, which are the same as in the output from the <b>backup readlabel</b> command:</p>
<dl> 
<dt>tape name</dt> 
<dd>The permanent name assigned by using the <b>-pname</b> argument of the <b>backup labeltape</b> command. This name remains on the tape until that argument is used again, no matter how many times the tape is recycled or otherwise relabeled. If the tape does not have a permanent name, the value &quot;&lt;NULL&gt;&quot; appears in this field.</dd> 
<dt>AFS tape name</dt> 
<dd>A tape name in one of the following prescribed formats. The Backup System automatically writes the appropriate AFS tape name to the label as part of a <b>backup dump</b> operation, or the operator can assign it with the <b>-name</b> argument to the <b>backup labeltape</b> command.</dd>
</dl> <ul> <li><i>volume_set_name</i>.<i>dump_level_name</i>.<i>tape_index</i>, if the tape contains volume data. The <i>volume_set_name</i> is the name of the volume set that was dumped to create the initial dump in the dump set of which this tape is a part; <i>dump_level_name</i> is the last pathname element of the dump level at which the initial dump was backed up; and <i>tape_index</i> is the numerical position of the tape in the dump set.</li> <li>&quot;&lt;NULL&gt;&quot; if the tape has no AFS tape name. This is normally the case if the <b>-name</b> argument was not included the last time the <b>backup</b> <b>labeltape</b> command was used on this tape, and no data has been written to it since.</li>
</ul> 
<dl> 
<dt>creationTime</dt> 
<dd>The date and time at which the Backup System started performing the dump operation that created the initial dump.</dd> 
<dt>cell</dt> 
<dd>The cell in which the dump set was created. This is the cell whose Backup Database contains a record of the dump set.</dd> 
<dt>size</dt> 
<dd>The tape's capacity (in kilobytes) as recorded on the label, rather than the amount of data on the tape. The value is assigned by the <b>-size</b> argument to the <b>backup labeltape</b> command or derived from the <i>/var/lib/openafs/backup/tapeconfig</i> file on the Tape Coordinator machine, not from a measurement of the tape.</dd> 
<dt>dump path</dt> 
<dd>The dump level of the initial dump in the dump set.</dd> 
<dt>dump id</dt> 
<dd>The dump ID number of the initial dump in the dump set, as recorded in the Backup Database.</dd> 
<dt>useCount</dt> 
<dd>The number of times a dump has been written to the tape, or it has been relabeled.</dd>
</dl>
<p>The volume header contains the following fields:</p>
<dl> 
<dt>volume name</dt> 
<dd>The volume name, complete with a &quot;.backup&quot; or &quot;.readonly&quot; extension, if appropriate.</dd> 
<dt>volume ID</dt> 
<dd>The volume's volume ID.</dd> 
<dt>dumpSetName</dt> 
<dd>The dump to which the volume belongs. The dump name is of the form <i>volume_set_name</i>.<i>dump_level_name</i> and matches the name displayed in the dump label.</dd> 
<dt>dumpID</dt> 
<dd>The dump ID of the dump named in the &quot;dumpSetName&quot; field.</dd> 
<dt>level</dt> 
<dd>The depth in the dump hierarchy of the dump level used in creating the dump. A value of 0 indicates a full dump. A value of 1 or greater indicates an incremental dump made at the indicated depth in the hierarchy. The value reported is for the entire dump, not necessarily for the volume itself; for example, it is possible for a dump performed at an incremental level to include a full dump of an individual volume if the volume was omitted from previous dumps.</dd> 
<dt>parentID</dt> 
<dd>The dump ID number of &quot;dumpSetName&quot;'s parent dump. It is 0 if the value in the &quot;level&quot; field is 0.</dd> 
<dt>endTime</dt> 
<dd>Is always 0; it is reserved for internal use.</dd> 
<dt>cloneDate</dt> 
<dd>The date and time at which the volume was created. For a backup or read-only volume, this represents the time at which it was cloned from its read/write source. For a read/write volume, it indicates the time at which the Backup System locked the volume for purposes of including it in the dump named in the &quot;dumpSetName&quot; field.</dd>
</dl>
<p>The message &quot;Scantape: Finished&quot; indicates the completion of the output.</p>
<p>In normal circumstances, the Backup System writes a marker to indicate that a volume is the last one on a tape, or that the volume continues on the next tape. However, if a backup operation terminated abnormally (for example, because the operator terminated the Tape Coordinator by issuing the Ctrl-C command during the operation), then there is no such marker. Some very early versions of the Backup System also did not write these markers. If a tape does not conclude with one of the expected markers, the Tape Coordinator cannot determine if there is a subsequent tape in the dump set and so generates the following message in its window:</p>

<pre>   Are there more tapes? (y/n)
</pre> <h2>EXAMPLES</h2>
<p>The following example shows the output for the first two volumes on a tape in the device with port offset 0:</p>

<pre>   % backup scantape
   Dump label
   ----------
   tape name = monthly_guest
   AFS tape name = guests.monthly.3
   creationTime =  Mon Feb  1 04:06:40 1999
   cell = example.com
   size = 2150000 Kbytes
   dump path = /monthly
   dump id = 917860000
   useCount = 44
   -- End of dump label --
   -- volume --
   volume name: user.guest10.backup
   volume ID 1937573829
   dumpSetName: guests.monthly
   dumpID 917860000
   level 0
   parentID 0
   endTime 0
   clonedate Mon Feb  1 03:03:23 1999
   -- volume --
   volume name: user.guest11.backup
   volume ID 1938519386
   dumpSetName: guests.monthly
   dumpID 917860000
   level 0
   parentID 0
   endTime 0
   clonedate Mon Feb  1 03:05:15 1999
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server is running, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>butc</b>(5), <b>backup</b>(8), <b>backup_dump</b>(8), <b>backup_dumpinfo</b>(8), <b>butc</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
