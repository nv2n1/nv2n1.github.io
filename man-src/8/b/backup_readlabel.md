---
title: "backup_readlabel(8)"
name: "backup_readlabel"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_readlabel/"
description: "backup_readlabel – Reads and displays a tape's label"
---

<p>backup_readlabel – Reads and displays a tape's label</p> <h2>SYNOPSIS</h2>
<p>backup readlabel [-portoffset &lt;TC port offset&gt;] [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup rea [-p &lt;TC port offset&gt;] [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup readlabel</b> command displays information from the magnetic tape label of a tape. The information includes the tape's name (either a <i>permanent name</i>, or an <i>AFS tape name</i> that reflects the tape's contents in a prescribed format) and its capacity.</p>
<p>If the &quot;FILE YES&quot; instruction appears in the <i>/var/lib/openafs/backup/CFG_device_name</i> file associated with the specified port offset, then the <b>backup readlabel</b> command reads the label information from the first 16 KB block in the backup data file listed for that port offset in the Tape Coordinator's <i>/var/lib/openafs/backup/tapeconfig</i> file, rather than from the beginning of a tape.</p>
<p>The Tape Coordinator's default response to this command is to access the tape by invoking the &quot;MOUNT&quot; instruction in the local <i>/var/lib/openafs/backup/CFG_device_name</i> file, or by prompting the backup operator to insert the tape if there is no &quot;MOUNT&quot; instruction. However, if the &quot;AUTOQUERY NO&quot; instruction appears in the <i>CFG_device_name</i> file, or if the issuer of the <b>butc</b> command included the <b>-noautoquery</b> flag, the Tape Coordinator instead expects the tape to be in the device already. If it is not, the Tape Coordinator invokes the &quot;MOUNT&quot; instruction or prompts the operator.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-portoffset</b> &lt;<i>TC port offset</i>&gt;</dt> 
<dd>Specifies the port offset number of the Tape Coordinator handling the tapes for this operation.</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>Output from this command appears in both the shell window where the command is issued, and in the Tape Coordinator window.</p>
<p>If the tape is unlabeled or if the specified tape device is empty, the output reads</p>

<pre>   Failed to read tape label.
</pre>
<p>Otherwise, the output in the shell window has the following format:</p>

<pre>   Tape read was labelled: &lt;tape name&gt; (&lt;dump id&gt;)
        size: &lt;size&gt; Kbytes
</pre>
<p>where &lt;tape name&gt; is the permanent name if the tape has one, or the AFS tape name otherwise. The &lt;dump ID&gt; is dump ID of the initial dump on the tape, and &lt;size&gt; is the recorded capacity of the tape in kilobytes.</p>
<p>The output in the Tape Coordinator windows is bounded by an underlined &quot;Tape label&quot; header at the top, and the following string at the bottom:</p>

<pre>   -- End of tape label --
</pre>
<p>In between are lines reporting the following information:</p>
<dl> 
<dt>tape name</dt> 
<dd>The permanent name assigned by using the -pname argument of the <b>backup</b> <b>labeltape</b> command. This name remains on the tape until that argument is used again, no matter how many times the tape is recycled or otherwise relabeled. If the tape does not have a permanent name, the value &quot;&lt;NULL&gt;&quot; appears in this field.</dd> 
<dt>AFS tape name</dt> 
<dd>A tape name in one of the following prescribed formats. The Backup System automatically writes the appropriate AFS tape name to the label as part of a <b>backup dump</b> or <b>backup savedb</b> operation, or the operator can assign it with the <b>-name</b> argument to the <b>backup labeltape</b> command.</dd>
</dl> <ul> <li><i>volume_set_name</i><b>.</b><i>dump_level_name</i>.<i>tape_index</i>, if the tape contains volume data. The <i>volume_set_name</i> is the name of the volume set that was dumped to create the initial dump in the dump set of to which this tape belongs; <i>dump_level_name</i> is the last pathname element of the dump level at which the initial dump was backed up; and <i>tape_index</i> is the numerical position of the tape in the dump set.</li> <li>&quot;Ubik.db.dump.&quot;<i>tape_index</i> if the tape contains a dump of the Backup Database, created with the <b>backup savedb</b> command. The <i>tape_index</i> is the ordinal of the tape in the dump set.</li> <li>&quot;&lt;NULL&gt;&quot; if the tape has no AFS tape name. This is normally the case if the <b>-name</b> argument was not included the last time the <b>backup</b> <b>labeltape</b> command was used on this tape, and no data has been written to it since.</li>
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
<p>The message &quot;ReadLabel: Finished&quot; indicates the completion of the output.</p> <h2>EXAMPLES</h2>
<p>The following example shows the output for the tape with permanent name &quot;oct.guest.dump&quot; and capacity 2 MB, expressed in kilobyte units (2097152 equals 2 times 10242).</p>

<pre>   % backup readlabel -portoffset 6
   Tape read was labelled: oct.guest.dump (907215000)
        size: 2097152 Kbytes
</pre>
<p>The output in the Tape Coordinator window reads:</p>

<pre>   Tape label
   ----------
   tape name = oct.guest.dump
   AFS tape name = guests.monthly.3
   creationTime = Thu Oct 1 00:10:00 1998
   cell = example.com
   size = 2097152 Kbytes
   dump path = /monthly
   dump id = 907215000
   useCount = 5
   ---- End of tape label ----
</pre>
<p>The following example is for a tape that does not have a permanent tape.</p>

<pre>   % backup readlabel -portoffset 6
   Tape read was labelled: guests.monthly.2 (909899900)
        size: 2097152 Kbytes
</pre>
<p>The output in the Tape Coordinator window reads:</p>

<pre>   Tape label
   ----------
   tape name = &lt;NULL&gt;
   AFS tape name = guests.monthly.2
   creationTime = Sun Nov 1 00:58:20 1998
   cell = example.com
   size = 2097152 Kbytes
   dump path = /monthly
   dump id = 909899900
   useCount = 1
   ---- End of tape label ----
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server is running, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>butc</b>(5), <b>backup</b>(8), <b>backup_labeltape</b>(8), <b>butc</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
