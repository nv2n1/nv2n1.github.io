---
title: "backup_labeltape(8)"
name: "backup_labeltape"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_labeltape/"
description: "backup_labeltape – Creates the magnetic label on a tape"
---

<p>backup_labeltape – Creates the magnetic label on a tape</p> <h2>SYNOPSIS</h2>
<p>backup labeltape [-name &lt;AFS tape name, defaults to NULL&gt;] [-size &lt;tape size in Kbytes, defaults to size in tapeconfig&gt;] [-portoffset &lt;TC port offset&gt;] [-pname &lt;permanent tape name&gt;] [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup la [-n &lt;AFS tape name, defaults to NULL&gt;] [-s &lt;tape size in Kbytes, defaults to size in tapeconfig&gt;] [-po &lt;TC port offset&gt;] [-pn &lt;permanent tape name&gt;] [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup labeltape</b> command creates a magnetic label, readable by the Backup System, at the beginning of a tape. The label records the tape's name (either a <i>permanent name</i>, or an <i>AFS tape name</i> that reflects the tape's contents in a prescribed format) and its capacity.</p>
<p>(If the &quot;FILE YES&quot; instruction appears in the <i>/var/lib/openafs/backup/CFG_device_name</i> file on the Tape Coordinator machine associated with the specified port offset, then the <b>backup</b> command writes label information to the first 16 KB block in the backup data file listed for that port offset in the Tape Coordinator's <i>/var/lib/openafs/backup/tapeconfig</i> file, rather than at the beginning of a tape. For the sake of clarity, the following text refers to tapes only, but the Backup System handles backup data files in much the same way.)</p>
<p>Relabeling a tape that already contains AFS backup data effectively makes the data unusable, because the command removes the Backup Database record of the complete dump set of which the tape is a part. Use this command to enable recycling of a tape that contains unexpired dumps that are not actually still needed.</p>
<p>To write a permanent name on the label, include the <b>-pname</b> argument to specify a string of up to 32 characters. The permanent name persists until the <b>-pname</b> argument is again included on the <b>backup labeltape</b> command, regardless of the tape's contents and of how often the tape is otherwise relabeled or recycled. Include this argument or the <b>-name</b> argument, but not both. If this argument is included, the AFS tape name is set to &quot;&lt;NULL&gt;&quot;. The permanent name is set to &quot;&lt;NULL&gt;&quot; if this argument is omitted and no permanent name already exists.</p>
<p>The issuer must ensure that a permanent name is unique among the tapes used for AFS backup in the cell, because the <b>backup</b> command interpreter does not verify that another tape does not already have the same permanent name. When a tape has a permanent name, the Backup System uses it instead of the AFS tape name in most prompts and when referring to the tape in output from <b>backup</b> commands. The permanent name appears in the &quot;tape name&quot; field of the output from the <b>backup readlabel</b> command.</p>
<p>To write an AFS tape name on the label, provide a value for the <b>-name</b> argument in the required format described in &quot;OPTIONS&quot;. Include the <b>-name</b> argument or the <b>-pname</b> argument, but not both. If this argument is omitted, the AFS tape name is set to &quot;&lt;NULL&gt;&quot;, but the Backup System automatically assigns the appropriate name when the tape is used in a future <b>backup dump</b> or <b>backup savedb</b> operation. The AFS tape name appears in the &quot;AFS tape name&quot; field of the output from the <b>backup readlabel</b> and <b>backup scantape</b> commands.</p>
<p>The backup command interpreter does not accept the <b>-name</b> argument if the tape already has a permanent name. To erase a tape's permanent name, provide a null value to the <b>-pname</b> argument by issuing the following command:</p>

<pre>   % backup labeltape -pname &quot;&quot;
</pre>
<p>To record the tape's capacity on the label, specify a number of kilobytes as the <b>-size</b> argument. If the argument is omitted the first time a tape is labeled, the Backup System records the default tape capacity recorded for the specified port offset in the <i>/var/lib/openafs/backup/tapeconfig</i> file on the Tape Coordinator machine. Subsequently, the value in the size field persists until the <b>-size</b> argument is again included on the <b>backup</b> <b>labeltape</b> command.</p>
<p>To determine how much data can be written to a tape during a backup dump or <b>backup savedb</b> operation, the Tape Coordinator reads the capacity recorded on the tape's label (or uses the value associated with its port offset in the <i>/var/lib/openafs/backup/tapeconfig</i> file, if the tape was never labeled). For further description, see the <b>backup dump</b> reference page.</p>
<p>The Tape Coordinator's default response to this command is to access the tape by invoking the &quot;MOUNT&quot; instruction in the local <i>/var/lib/openafs/backup/CFG_device_name</i> file, or by prompting the backup operator to insert the tape if there is no &quot;MOUNT&quot; instruction. However, if the &quot;AUTOQUERY NO&quot; instruction appears in the <i>CFG_device_name</i> file, or if the issuer of the <b>butc</b> command included the <b>-noautoquery</b> flag, the Tape Coordinator instead expects the tape to be in the device already. If it is not, the Tape Coordinator invokes the &quot;MOUNT&quot; instruction or prompts the operator.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-name</b> &lt;<i>AFS tape name</i>&gt;</dt> 
<dd>Specifies the AFS tape name to record on the label. Include this argument or the <b>-pname</b> argument, but not both. If this argument is omitted, the AFS tape name is set to &quot;&lt;NULL&gt;&quot;. If this argument is provided, it must have the following format:  <pre>   &lt;volume_set_name&gt;.&lt;dump_level_name&gt;.&lt;tape_index&gt;
    </pre> <p>for the tape to be acceptable for use in a future backup dump operation. The &lt;volume_set_name&gt; must match the volume set name of the initial dump to be written to the tape, &lt;dump_level_name&gt; must match the last element of the dump level pathname at which the volume set will be dumped, and &lt;tape_index&gt; indicates the order of the tape in the dump set (indexing begins with 1). To disable this type of name checking, include the &quot;NAME_CHECK NO&quot; instruction in the <i>CFG_device_name</i> file.</p> <p>For the tape to be acceptable for use in a future backup savedb operation, the value specified for the <b>-name</b> argument must have the following format:</p>  <pre>   Ubik_db_dump.&lt;tape_index&gt;
    </pre> <p>where &lt;tape_index&gt; indicates the order of the tape in the set of tapes that house the Backup Database dump; indexing begins with 1 (one).</p> </dd> 
<dt><b>-size</b> &lt;<i>tape size</i>&gt;</dt> 
<dd>Specifies the tape capacity to record on the label. Provide an integer value followed by a letter that indicates units, with no intervening space. A unit value of &quot;k&quot; or &quot;K&quot; indicates kilobytes, &quot;m&quot; or &quot;M&quot; indicates megabytes, and &quot;g&quot; or &quot;G&quot; indicates gigabytes. If the units letter is omitted, the default is kilobytes. <p>If this argument is omitted the first time a tape is labeled, the Backup System records the capacity that is associated with the specified port offset in the <i>/var/lib/openafs/backup/tapeconfig</i> file on the Tape Coordinator machine. The value recorded the first time then persists until the <b>-size</b> argument is provided on a future issuance of the command.</p> </dd> 
<dt><b>-portoffset</b> &lt;<i>TC port offset</i>&gt;</dt> 
<dd>Specifies the port offset number of the Tape Coordinator handling the tape for this operation.</dd> 
<dt><b>-pname</b> &lt;<i>permanent tape name</i>&gt;</dt> 
<dd>Specifies the permanent name to record on the label. It can be up to 32 characters in length, and include any alphanumeric characters. Avoid metacharacters that have a special meaning to the shell, to avoid having to mark them as literal in commands issued at the shell prompt. <p>Include this argument or the <b>-name</b> argument, but not both. If this argument is provided, the AFS tape name is set to &quot;&lt;NULL&gt;&quot;. If this argument is omitted, any existing permanent name is retained.</p> </dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command records the AFS tape name &quot;user.monthly.1&quot; on the label of the tape in the device with port offset 3:</p>

<pre>   % backup labeltape -name user.monthly.1 -portoffset 3
</pre>
<p>The following three commands are equivalent in effect: they all record a capacity of 2 GB on the label of the tape in the device with port offset 4. They set the AFS tape name to &quot;&lt;NULL&gt;&quot; and leave the permanent name unchanged.</p>

<pre>   % backup labeltape -size 2g -portoffset 4
   % backup labeltape -size 2048M -portoffset 4
   % backup labeltape -size 2097152 -portoffset 4
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server is running, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>butc</b>(5), <b>backup</b>(8), <b>backup_readlabel</b>(8), <b>butc</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
