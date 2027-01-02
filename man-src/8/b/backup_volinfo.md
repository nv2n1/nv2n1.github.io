---
title: "backup_volinfo(8)"
name: "backup_volinfo"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_volinfo/"
description: "backup_volinfo – Displays a volume's dump history from the Backup Database"
---

<p>backup_volinfo – Displays a volume's dump history from the Backup Database</p> <h2>SYNOPSIS</h2>
<p>backup volinfo -volume &lt;volume name&gt; [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup voli -v &lt;volume name&gt; [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup volinfo</b> command displays a dump history of the specified volume, reporting information such as the date on which the volume was dumped and the tapes that contain it. Include the &quot;.backup&quot; extension on the volume name if the backup version of the volume was dumped.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-volume</b> &lt;<i>volume name</i>&gt;</dt> 
<dd>Names the volume for which to display the dump history. Include the &quot;.backup&quot; or &quot;.readonly&quot; extension if the backup or read-only version of the volume was dumped.</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output includes a line for each Backup Database dump record that mentions the specified volume, order from most to least recent. The output for each record appears in a table with six columns:</p>
<dl> 
<dt>dumpID</dt> 
<dd>The dump ID of the dump that includes the volume.</dd> 
<dt>lvl</dt> 
<dd>The depth in the dump hierarchy of the dump level at which the volume was dumped. A value of 0 indicates a full dump. A value of 1 or greater indicates an incremental dump made at the specified depth in the dump hierarchy.</dd> 
<dt>parentid</dt> 
<dd>The dump ID of the dump's parent dump. A value of 0 indicates a full dump, which has no parent; in this case, the value in the &quot;lvl&quot; column is also 0.</dd> 
<dt>creation date</dt> 
<dd>The date and time at which the Backup System started the dump operation that created the dump.</dd> 
<dt>clone date</dt> 
<dd>For a backup or read-only volume, the time at which it was cloned from its read/write source. For a read/write volume, the same as the value in the &quot;creation date&quot; field.</dd> 
<dt>tape name</dt> 
<dd>The name of the tape containing the dump: either the permanent tape name, or an AFS tape name in the format <i>volume_set_name</i>.<i>dump_level_name</i>.<i>tape_index</i> where <i>volume_set_name</i> is the name of the volume set associated with the initial dump in the dump set of which this tape is a part; <i>dump_level_name</i> is the name of the dump level at which the initial dump was backed up; <i>tape_index</i> is the ordinal of the tape in the dump set. Either type of name can be followed by a dump ID in parentheses; if it appears, it is the dump ID of the initial dump in the dump set to which this appended dump belongs.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example shows part of the dump history of the Backup volume &quot;user.smith.backup&quot;:</p>

<pre>   % backup volinfo -volume user.smith.backup
   DumpID    lvl parentID  creation date    clone date       tape name
   924600000 1   924427600 04/20/1999 05:20 04/20/1999 05:01 user_incr_2 (924514392)
   924514392 1   924427600 04/19/1999 05:33 04/19/1999 05:08 user_incr_2
   924427600 0           0 04/18/1999 05:26 04/18/1999 04:58 user_full_6
       .     .      .         .       .       .      .         .
       .     .      .         .       .       .      .         .
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>backup_dumpinfo</b>(8), <b>backup_volrestore</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
