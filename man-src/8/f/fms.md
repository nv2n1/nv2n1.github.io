---
title: "fms(8)"
name: "fms"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fms/"
description: "fms – Determine a tape's capacity and a tape device's filemark size"
---

<p>fms – Determine a tape's capacity and a tape device's filemark size</p> <h2>SYNOPSIS</h2>
<p>fms -tape &lt;tape special file&gt; [-help]</p><p>fms -t &lt;tape special file&gt; [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fms</b> command determines the capacity of the tape currently in the tape device identified by the <b>-tape</b> argument, along with the size of the filemark for the device. The filemark is also referred to as the device's end-of-file (EOF) marker, and can differ for each combination of tape and tape device.</p>
<p>As the Tape Coordinator writes a dump, it writes a filemark between the data included from each volume and also tracks the amount of space left before the end of the tape (EOT). For some tape devices, the filemark is large enough (multiple megabytes) that failure to consider it leads the Tape Coordinator significantly to overestimate the available space.</p>
<p>The intended use of this command is to determine tape capacity and filemark size values that can be specified in a tape device's entry in the <i>/var/lib/openafs/backup/tapeconfig</i> file. For certain types of tape drives, the Tape Coordinator operates more efficiently when the <i>tapeconfig</i> file lists accurate values. For further discussion, see the <i>OpenAFS</i> <i>Administration Guide</i> chapter on configuring the Backup System.</p>
<p>Insert a tape in the drive before issuing this command.</p> <h2>CAUTIONS</h2>
<p>Do not use this command on compressing tape devices in compression mode or with tape devices that handle tapes of multigigabyte (or multiterabyte) capacity. It does not produce accurate results in those cases. For alternate suggestions on the values to record in the <b>tapeconfig</b> file for compressing drives, see the <i>OpenAFS Administration Guide</i> chapter on configuring the Backup System.</p>
<p>Running the command completely overwrites the tape, so use a blank one or one that can be recycled.</p>
<p>Because it writes filemarks to the complete length of the tape, the command can take from several hours to more than a day to complete.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-tape</b> &lt;<i>tape special file</i>&gt;</dt> 
<dd>Specifies the UNIX device name of the tape device for which to determine filemark size and the capacity of the tape it currently contains. The format varies on different system types, but usually begins with <i>/dev</i>; an example is <i>/dev/sd0a</i>.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The command generates output both on the standard output stream and in the <i>fms.log</i> file that it creates in the current working directory. The output reports the capacity of the tape in the device and the device's filemark size.</p>
<p>The first few lines of output include status information about the execution of the command, including such information as the number of blocks and the number of file marks written to the tape by the command. The last two lines of both screen and file output provide the following information:</p>
<ul> <li>&quot;Tape capacity is <i>number</i> bytes&quot;: specifies the size, in bytes, of the tape in the device.</li> <li>&quot;File marks are <i>number</i> bytes&quot;: specifies the device's filemark size in bytes.</li>
</ul>
<p>The following message indicates that the fms command interpreter cannot access the tape device. The command halts.</p>

<pre>   Can't open tape drive I&lt;device&gt;
</pre>
<p>The following message indicates that the command interpreter cannot create the <i>fms.log</i> log file. Again, the command halts.</p>

<pre>   Can't open log file
</pre> <h2>EXAMPLES</h2>
<p>The following command illustrates the output for the device called <i>/dev/rmt1h</i>:</p>

<pre>   % fms /dev/rmt1h
   wrote block: 130408
   Finished data capacity test - rewinding
   wrote 1109 blocks, 1109 file marks
   Finished file mark test
   Tape capacity is 2136604672 bytes
   File marks are 1910205 bytes
</pre>
<p>The following appears in the <i>fms.log</i> file:</p>

<pre>   fms test started
   wrote 9230 blocks
   Finished file mark test
   Tape capacity is 151224320 bytes
   File marks are 2375680 bytes
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be able to insert and write to files in the currently working directory, if the <i>fms.log</i> file does not already exist. If it already exists, the issuer need only be able to write to it.</p> <h2>SEE ALSO</h2>
<p><b>fms.log</b>(5), <b>tapeconfig</b>(5)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
