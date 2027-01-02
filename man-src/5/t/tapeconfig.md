---
title: "tapeconfig(5)"
name: "tapeconfig"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tapeconfig/"
description: "tapeconfig – Defines parameters for tape devices and backup data files"
---

<p>tapeconfig – Defines parameters for tape devices and backup data files</p> <h2>DESCRIPTION</h2>
<p>The <i>tapeconfig</i> file defines basic configuration parameters for all of the tape devices or backup data files available for backup operations on a Tape Coordinator machine. The file is in ASCII format and must reside in the local <i>/var/lib/openafs/backup</i> directory. The instruction for each tape device or backup data file appears on its own line and each has the following format:</p>

<pre>   [&lt;capacity&gt; &lt;filemark_size&gt;] &lt;device_name&gt; &lt;port_offset&gt;
</pre>
<p>where</p>
<dl> 
<dt>&lt;capacity&gt;</dt> 
<dd>Specifies the capacity of the tapes used with a tape device, or the amount of data to write into a backup data file. The Tape Coordinator refers to this value in two circumstances:</dd>
</dl> <ul> <li>When the capacity field of a tape or backup data file's label is empty (because the tape has never been labeled). The Tape Coordinator records this value on the label and uses it when determining how much data it can write to the tape or file during a <b>backup dump</b> or <b>backup savedb</b> operation. If there is already a capacity value on the label, the Tape Coordinator uses it instead.</li> <li>When the <b>-size</b> argument is omitted the first time the <b>backup</b> <b>labeltape</b> command is used on a given tape or file. The Tape Coordinator copies this value into the label's capacity field.</li>
</ul> <p>The Tape Coordinator uses this capacity value or the one on the Backup System tape label to track how much space remains as it writes data to a tape or backup data file. The appropriate value to record for a tape depends on the size of the tapes usually used in the device and whether it has a compression mode; for suggested values, see the <i>OpenAFS</i> <i>Administration Guide</i> chapter on configuring the Backup System. If using a value obtained from the <b>fms</b> command, reduce it by 10% to 15% before recording it in the file.</p>
<p>For a backup data file, it is best to provide a value that helps the Tape Coordinator avoid reaching the end-of-file (EOF) unexpectedly. Make it at least somewhat smaller than the amount of space available on the partition housing the file when the dump operation begins, and never larger than the maximum file size allowed by the operating system.</p>
<p>Specify a (positive) integer or decimal value followed by a letter than indicates units, with no intervening space. In a decimal number, the number of digits after the decimal point must not translate to fractions of bytes. The maximum acceptable value is 2048 GB (2 TB). The acceptable units letters are as follows; if the letter is omitted, the default is kilobytes.</p>
<ul> <li>&quot;k&quot; or &quot;K&quot; for kilobytes (KB).</li> <li>&quot;m&quot; or &quot;M&quot; for megabytes (MB).</li> <li>&quot;g&quot; or &quot;G&quot; for gigabytes (GB).</li> <li>&quot;t&quot; or &quot;T&quot; for terabytes (TB).</li>
</ul> <p>If this field is omitted, the Tape Coordinator uses the maximum acceptable value (2048 GB or 2 TB). Either leave both this field and the &lt;filemark_size&gt; field empty, or provide a value in both of them.</p> <dl> 
<dt>&lt;filemark_size&gt;</dt> 
<dd>Specifies the size of a tape device's filemarks (also called end-of-file or EOF marks), which is set by the device's manufacturer. In a dump to tape, the Tape Coordinator inserts filemarks at the boundary between the data from each volume, so the filemark size affects how much space is available for actual data. <p>The appropriate value to record for a tape depends on the size of the tapes usually used in the device and whether it has a compression mode; for suggested values, see the <i>OpenAFS Administration Guide</i> chapter on configuring the Backup System. If using a value obtained from the <b>fms</b> command, increase it by 10% to 15% before recording it in the file.</p> <p>For backup data files, record a value of 0 (zero). The Tape Coordinator actually ignores this field for backup data files, because it does not use filemarks when writing to a file.</p> <p>Use the same notation as for the &lt;capacity&gt; field, but note that the default units is bytes rather than kilobytes. The maximum acceptable value is 2048 GB.</p> <p>If this field is empty, the Tape Coordinator uses the value 0 (zero). Either leave both this field and the &lt;capacity&gt; field empty, or provide a value in both of them.</p> </dd> 
<dt>&lt;device_name&gt;</dt> 
<dd>Specifies the complete pathname of the tape device or backup data file. The format of tape device names depends on the operating system, but on UNIX systems device names generally begin with the string <i>/dev/</i>. For a backup data file, this field defines the complete pathname; for a discussion of suggested naming conventions see the description of the &quot;FILE&quot; instruction in <b>butc</b>(5).</dd> 
<dt>&lt;port_offset&gt;</dt> 
<dd>Specifies the port offset number associated with this combination of Tape Coordinator and tape device or backup data file. <p>Acceptable values are the integers 0 through 58510 (the Backup System can track a maximum of 58,511 port offset numbers). Each value must be unique among the cell's Tape Coordinators, but any number of them can be associated with a single machine. Port offset numbers need not be assigned sequentially, and can appear in any order in the <i>tapeconfig</i> file. Assign port offset 0 to the Tape Coordinator for the tape device or backup data file used most often for backup operations; doing so will allow the operator to omit the <b>-portoffset</b> argument from the largest possible number of <b>backup</b> commands.</p> </dd>
</dl> <h2>PRIVILEGE REQUIRED</h2>
<p>Creating the file requires UNIX &quot;w&quot; (write) and &quot;x&quot; (execute) permissions on the <i>/var/lib/openafs/backup</i> directory. Editing the file requires UNIX &quot;w&quot; (write) permission on the file.</p> <h2>EXAMPLES</h2>
<p>The following example tapeconfig file configures three tape devices and a backup data file. The first device has device name <i>/dev/rmt/0h</i>, and is assigned port offset 0 because it will be the most frequently used device for all backup operations in the cell. Its default tape capacity is 2 GB and filemark size is 1 MB. The <i>/dev/rmt/3h</i> drive has half the capacity but a much smaller filemark size; its port offset is 3. The third device listed, <i>/dev/rmt/4h</i>, has the same capacity and filemark size as the first device and is assigned port offset 2. Port offset 4 is assigned to the backup data file <i>/dev/FILE</i>, which is actually a symbolic link to the actual file located elsewhere on the local disk. The Tape Coordinator writes up to 1.5 GB into the file; as recommended, the filemark size is set to zero.</p>

<pre>   2G 1M /dev/rmt/0h 0
   1g 4k /dev/rmt/3h 3
   2G 1m /dev/rmt/4h 2
   1.5G 0 /dev/FILE 4
</pre> <h2>SEE ALSO</h2>
<p><b>backup_addhost</b>(8), <b>backup_dump</b>(8), <b>backup_labeltape</b>(8), <b>backup_savedb</b>(8), <b>butc</b>(8), <b>fms</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
