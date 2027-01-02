---
title: "butc(5)"
name: "butc"
section: "5"
letter: "b"
url: "/docs/linux/man/5-butc/"
description: "butc – Defines Tape Coordinator instructions for automated tape devices"
---

<p>butc – Defines Tape Coordinator instructions for automated tape devices</p> <h2>DESCRIPTION</h2>
<p>The <i>CFG_device_name</i> file includes instructions that configure a Tape Coordinator (<b>butc</b>) for use with automated backup devices such as tape stackers and jukeboxes, enable the Tape Coordinator to dump and restore data to a <i>backup data file</i> on a local disk device, and enable greater automation of other aspects of the backup process.</p>
<p>There is a separate configuration file for each tape device or backup data file. Creating the file is optional, and unnecessary if none of the instructions it can include pertain to a given tape device. The ASCII-format file must reside in the <i>/var/lib/openafs/backup</i> directory on the Tape Coordinator machine if it exists.</p>
<p>The <i>CFG_device_name</i> file does not replace the <i>/var/lib/openafs/backup/tapeconfig</i> file, a single copy of which still must exist on every Tape Coordinator machine.</p>
<p>To enable the Tape Coordinator to locate the configuration file, construct the variable part of the filename, <i>device_name</i>, as follows:</p>
<ul> <li>For a tape device, strip off the initial &quot;/dev/&quot; string from the device name, and replace any other slashes in the name with underscores. For example, <i>CFG_rmt_4m</i> is the appropriate filename for a device called <i>/dev/rmt/4m</i>.</li> <li>For a backup data file, strip off the initial slash (&quot;/&quot;) and replace any other slashes in the name with underscores. For example, <i>CFG_var_tmp_FILE</i> is the appropriate filename for a backup data file called <i>/var/tmp/FILE</i>.</li>
</ul>
<p>The <i>CFG_device_name</i> file lists one or more of the following instructions, each on its own line. All are optional, and they can appear in any order. A more detailed description of each instruction follows the list:</p>
<dl> 
<dt>ASK</dt> 
<dd>Controls whether the Tape Coordinator prompts for guidance when it encounters error conditions.</dd> 
<dt>AUTOQUERY</dt> 
<dd>Controls whether the Tape Coordinator prompts for the first tape.</dd> 
<dt>BUFFERSIZE</dt> 
<dd>Sets the size of the memory buffer the Tape Coordinator uses when transferring data.</dd> 
<dt>FILE</dt> 
<dd>Controls whether the dump is written to a tape device or a file.</dd> 
<dt>MOUNT</dt> 
<dd>Identifies the file that contains routines for inserting tapes into the device's drive.</dd> 
<dt>NAME_CHECK</dt> 
<dd>Controls whether the Tape Coordinator verifies that a tape's AFS tape name matches the dump being written.</dd> 
<dt>UNMOUNT</dt> 
<dd>Identifies the file that contains routines for removing tapes from the device's drive.</dd>
</dl> <h3>The ASK Instruction</h3>
<p>The &quot;ASK&quot; instruction takes a boolean value as its argument, in the following format:</p>

<pre>   ASK (YES | NO)
</pre>
<p>When the value is &quot;YES&quot;, the Tape Coordinator generates a prompt in its window, requesting a response to the error cases described in the following list. This is the default behavior if the &quot;ASK&quot; instruction does not appear in the <i>CFG_device_name</i> file.</p>
<p>When the value is &quot;NO&quot;, the Tape Coordinator does not prompt in error cases, but instead uses the automatic default responses described in the following list. The Tape Coordinator also logs the error in the <i>TE_device_name</i> file. Suppressing the prompts enables the Tape Coordinator to run unattended, though it still prompts for insertion of tapes unless the &quot;MOUNT&quot; instruction is used.</p>
<p>The error cases controlled by this instruction are the following:</p>
<ul> <li>The Backup System is unable to dump a volume while running the backup dump command. With a &quot;YES&quot; value, the Tape Coordinator prompts to offer three choices: try to dump the volume again immediately, omit the volume from the dump but continue the operation, or terminate the operation. With a &quot;NO&quot; value, the Tape Coordinator omits the volume from the dump and continues the operation.</li> <li>The Backup System is unable to restore a volume while running the <b>backup</b> <b>diskrestore</b>, <b>backup volrestore</b>, or <b>backup volsetrestore</b> command. With a &quot;YES&quot; value, the Tape Coordinator prompts to offer two choices: omit the volume and continue restoring the other volumes, or terminate the operation. With a &quot;NO&quot; value, it continues the operation without prompting, omitting the problematic volume but restoring the remaining ones.</li> <li>The Backup System cannot determine if the dump set includes any more tapes, while running the <b>backup scantape</b> command (the reference page for that command discusses possible reasons for this problem). With a &quot;YES&quot; value, the Tape Coordinator prompts to ask if there are more tapes to scan. With a &quot;NO&quot; value, it proceeds as though there are more tapes and invokes the routine named by the &quot;MOUNT&quot; instruction in the configuration file, or prompts the operator to insert the next tape.</li> <li>The Backup System determines that the tape contains an unexpired dump while running the <b>backup labeltape</b> command. With a &quot;YES&quot; value, the Tape Coordinator prompts to offer two choices: continue or terminate the labeling operation. With a &quot;NO&quot; value, it terminates the operation without relabeling the tape.</li>
</ul> <h3>The AUTOQUERY Instruction</h3>
<p>The &quot;AUTOQUERY&quot; instruction takes a boolean value as its argument, in the following format:</p>

<pre>   AUTOQUERY (YES | NO)
</pre>
<p>When the value is &quot;YES&quot;, the Tape Coordinator checks for the &quot;MOUNT&quot; instruction in the configuration file when it needs to read the first tape involved in an operation. As described for that instruction, it then either prompts for the tape or invokes the specified routine to mount the tape. This is the default behavior if the &quot;AUTOQUERY&quot; instruction does not appear in the configuration file.</p>
<p>When the value is &quot;NO&quot;, the Tape Coordinator assumes that the first tape required for an operation is already in the drive. It does not prompt the operator or invoke the &quot;MOUNT&quot; routine unless there is an error in accessing the first tape. This setting is equivalent in effect to including the <b>-noautoquery</b> flag to the <b>butc</b> command.</p>
<p>Note that the setting of the &quot;AUTOQUERY&quot; instruction controls the Tape Coordinator's behavior only with respect to the first tape required for an operation. For subsequent tapes, the Tape Coordinator always checks for the &quot;MOUNT&quot; instruction. It also refers to the &quot;MOUNT&quot; instruction if it encounters an error while attempting to access the first tape.</p> <h3>The BUFFERSIZE Instruction</h3>
<p>The &quot;BUFFERSIZE&quot; instruction takes an integer value, and optionally units, in the following format:</p>

<pre>   BUFFERSIZE &lt;size&gt;[(k | K | m | M | g | G)]
</pre>
<p>where &lt;size&gt; specifies the amount of memory the Tape Coordinator allocates to use as a buffer during both dump and restore operations. The default unit is bytes, but use &quot;k&quot; or &quot;K&quot; to specify kilobytes, &quot;m&quot; or &quot;M&quot; for megabytes, and &quot;g&quot; or &quot;G&quot; for gigabytes. There is no space between the &lt;size&gt; value and the units letter.</p>
<p>By default, the Tape Coordinator uses a 16 KB buffer during dump operations. As it receives volume data from the Volume Server, the Tape Coordinator gathers 16 KB of data in the buffer before transferring the entire 16 KB to the tape device or backup data file. Similarly, during a restore operation the Tape Coordinator by default buffers 32 KB of data from the tape device or backup data file before transferring the entire 32 KB to the Volume Server for restoration into the file system. Buffering makes the volume of data flowing to and from a tape device more even and so promotes tape streaming, which is the most efficient way for a tape device to operate.</p>
<p>In a normal network configuration, the default buffer sizes are usually large enough to promote tape streaming. If the network between the Tape Coordinator machine and file server machines is slow, it can help to increase the buffer size.</p> <h3>The FILE Instruction</h3>
<p>The &quot;FILE&quot; instruction takes a boolean value as its argument, in the following format:</p>

<pre>   FILE (NO | YES)
</pre>
<p>When the value is &quot;NO&quot;, the Tape Coordinator writes to a tape device during a dump operation and reads from one during a restore operation. This is the default behavior if the &quot;FILE&quot; instruction does not appear in the configuration file.</p>
<p>When the value is &quot;YES&quot;, the Tape Coordinator writes volume data to a backup data file on the local disk during a dump operation and reads volume data from a file during a restore operation. If the file does not exist when the Tape Coordinator attempts to access it to write a dump, the Tape Coordinator creates it. For a restore operation to succeed, the file must exist and contain volume data previously written to it by a <b>backup</b> <b>dump</b> operation.</p>
<p>When the value is &quot;YES&quot;, the backup data file's complete pathname must appear (instead of a tape drive device name) in the third field of the corresponding port offset entry in the local <i>/var/lib/openafs/backup/tapeconfig</i> file. If the field instead refers to a tape device, dump operations appear to succeed but are inoperative. It is not possible to restore data that was accidently dumped to a tape device while the &quot;FILE&quot; instruction was set to &quot;YES&quot;. (In the same way, if the &quot;FILE&quot; instruction is set to &quot;NO&quot;, the <i>tapeconfig</i> entry must refer to an actual tape device.)</p>
<p>Rather than put an actual file pathname in the third field of the <i>tapeconfig</i> file, however, the recommended configuration is to create a symbolic link in the <i>/dev</i> directory that points to the actual file pathname, and record the symbolic link in this field. This configuration has a couple of advantages:</p>
<ul> <li>It makes the <i>device_name</i> portion of the <i>CFG_device_name</i>, <i>TE_device_name</i>, and <i>TL_device_name</i> names as short as possible. Because the symbolic link is in the <i>/dev</i> directory as though it were a tape device, the device configuration file's name is constructed by stripping off the entire <i>/dev/</i> prefix, instead of just the initial slash. If, for example, the symbolic link is called <i>/dev/FILE</i>, the device configuration file name is <i>CFG_FILE</i>, whereas if the actual pathname <i>/var/tmp/FILE</i> appears in the <b>tapeconfig</b> file, the file's name must be <i>CFG_var_tmp_FILE</i>.</li> <li>It provides for a more graceful, and potentially automated, recovery if the Tape Coordinator cannot write a complete dump into the backup data file (because the partition housing the backup data file becomes full, for example). The Tape Coordinator's reaction to this problem is to invoke the &quot;MOUNT&quot; script, or to prompt the operator if the &quot;MOUNT&quot; instruction does not appear in the configuration file.</li>
</ul> <ul> <li>If there is a &quot;MOUNT&quot; routine, the operator can prepare for this situation by adding a subroutine that changes the symbolic link to point to another backup data file on a partition where there is space available.</li> <li>If there is no &quot;MOUNT&quot; instruction, the prompt enables the operator manually to change the symbolic link to point to another backup data file, then press Return to signal that the Tape Coordinator can continue the operation.</li>
</ul> 
<p>If the third field in the <i>tapeconfig</i> file names the actual file, there is no way to recover from exhausting the space on the partition that houses the backup data file. It is not possible to change the <i>tapeconfig</i> file in the middle of an operation.</p>
<p>When writing to a backup data file, the Tape Coordinator writes data at 16 KB offsets. If a given block of data (such as the marker that signals the beginning or end of a volume) does not fill the entire 16 KB, the Tape Coordinator still skips to the next offset before writing the next block. In the output of a <b>backup dumpinfo</b> command issued with the <b>-id</b> option, the value in the &quot;Pos&quot; column is the ordinal of the 16-KB offset at which the volume data begins, and so is not generally only one higher than the position number on the previous line, as it is for dumps to tape.</p> <h3>The MOUNT Instruction</h3>
<p>The &quot;MOUNT&quot; instruction takes a pathname as its argument, in the following format:</p>

<pre>   MOUNT &lt;filename&gt;
</pre>
<p>The referenced executable file must reside on the local disk and contain a shell script or program that directs an automated tape device, such as a jukebox or stacker, to mount a tape (insert it into the tape reader). The operator must write the routine to invoke the mount command specified by the device's manufacturer; AFS does not include any scripts, although an example appears in &quot;EXAMPLES&quot;. The script or program inherits the Tape Coordinator's AFS authentication status.</p>
<p>When the Tape Coordinator needs to mount a tape, it checks the configuration file for a &quot;MOUNT&quot; instruction. If there is no &quot;MOUNT&quot; instruction, the Tape Coordinator prompts the operator to insert a tape before it attempts to open the tape device. If there is a &quot;MOUNT&quot; instruction, the Tape Coordinator executes the routine in the referenced file. The routine invoked by the &quot;MOUNT&quot; instruction inherits the local identity (UNIX UID) and AFS tokens of the <b>butc</b> command's issuer.</p>
<p>There is an exception to this sequence: if the &quot;AUTOQUERY NO&quot; instruction appears in the configuration file, or the <b>-noautoquery</b> flag was included on the <b>butc</b> command, then the Tape Coordinator assumes that the operator has already inserted the first tape needed for a given operation. It attempts to read the tape immediately, and only checks for the &quot;MOUNT&quot; instruction or prompts the operator if the tape is missing or is not the required one.</p>
<p>When the Tape Coordinator invokes the routine indicated by the &quot;MOUNT&quot; instruction, it passes the following parameters to the routine in the indicated order:</p>
<ul> <li>The tape device or backup data file's pathname, as recorded in the <i>/var/lib/openafs/backup/tapeconfig</i> file.</li> <li>The tape operation, which (except for the exceptions noted in the following list) matches the <b>backup</b> command operation code used to initiate the operation:</li>
</ul> <ul> <li>&quot;appenddump&quot; (when a backup dump command includes the <b>-append</b> flag).</li> <li>&quot;dump&quot; (when a backup dump command does not include the <b>-append</b> flag).</li> <li>&quot;labeltape&quot;</li> <li>&quot;readlabel&quot;</li> <li>&quot;restore&quot; (for a <b>backup diskrestore</b>, backup volrestore, or <b>backup</b> <b>volsetrestore</b> command).</li> <li>&quot;restoredb&quot;</li> <li>&quot;savedb&quot;</li> <li>&quot;scantape&quot;</li>
</ul> 
<ul> <li>The number of times the Tape Coordinator has attempted to open the tape device or backup data file. If the open attempt returns an error, the Tape Coordinator increments this value by one and again invokes the &quot;MOUNT&quot; instruction.</li> <li>The tape name. For some operations, the Tape Coordinator passes the string &quot;none&quot;, because it does not know the tape name (when running the <b>backup</b> <b>scantape</b> or <b>backup readlabel</b>, for example), or because the tape does not necessarily have a name (when running the <b>backup labeltape</b> command, for example).</li> <li>The tape ID recorded in the Backup Database. As with the tape name, the Backup System passes the string &quot;none&quot; for operations where it does not know the tape ID or the tape does not necessarily have an ID.</li>
</ul>
<p>The routine invoked by the &quot;MOUNT&quot; instruction must return an exit code to the Tape Coordinator:</p>
<ul> <li>Code 0 (zero) indicates that the routine successfully mounted the tape. The Tape Coordinator continues the backup operation. If the routine invoked by the &quot;MOUNT&quot; instruction does not return this exit code, the Tape Coordinator never calls the &quot;UNMOUNT&quot; instruction.</li> <li>Code 1 (one) indicates that the routine failed to mount the tape. The Tape Coordinator terminates the operation.</li> <li>Any other code indicates that the routine was not able to access the correct tape. The Tape Coordinator prompts the operator to insert the correct tape.</li>
</ul>
<p>If the backup command was issued in interactive mode and the operator issues the <b>backup kill</b> command while the &quot;MOUNT&quot; routine is running, the Tape Coordinator passes the termination signal to the routine; the entire operation terminates.</p> <h3>The NAME_CHECK Instruction</h3>
<p>The &quot;NAME_CHECK&quot; instruction takes a boolean value as its argument, in the following format:</p>

<pre>   NAME_CHECK (YES | NO)
</pre>
<p>When the value is &quot;YES&quot; and the tape does not have a permanent name, the Tape Coordinator checks the AFS tape name when dumping a volume in response to the <b>backup dump</b> command. The AFS tape name must be &quot;&lt;NULL&gt;&quot; or match the tape name that the <b>backup dump</b> operation assigns based on the volume set and dump level names. This is the default behavior if the &quot;NAME_CHECK&quot; instruction does not appear in the configuration file.</p>
<p>When the value is &quot;NO&quot;, the Tape Coordinator does not check the AFS tape name before writing to the tape.</p>
<p>The Tape Coordinator always checks that all dumps on the tape are expired, and refuses to write to a tape that contains unexpired dumps.</p> <h3>The UNMOUNT Instruction</h3>
<p>The &quot;UNMOUNT&quot; instruction takes a pathname as its argument, in the following format:</p>

<pre>   UNMOUNT &lt;filename&gt;
</pre>
<p>The referenced executable file must reside on the local disk and contain a shell script or program that directs an automated tape device, such as a jukebox or stacker, to unmount a tape (remove it from the tape reader). The operator must write the routine to invoke the unmount command specified by the device's manufacturer; AFS does not include any scripts, although an example appears in &quot;EXAMPLES&quot;. The script or program inherits the Tape Coordinator's AFS authentication status.</p>
<p>After closing a tape device, the Tape Coordinator checks the configuration file for an &quot;UNMOUNT&quot; instruction, whether or not the <b>close</b> operation succeeds. If there is no &quot;UNMOUNT&quot; instruction, the Tape Coordinator takes no action, in which case the operator must take the action necessary to remove the current tape from the drive before another can be inserted. If there is an &quot;UNMOUNT&quot; instruction, the Tape Coordinator executes the referenced file. It invokes the routine only once, passing in the following parameters:</p>
<ul> <li>The tape device pathname (as specified in the <i>/var/lib/openafs/backup/tapeconfig</i> file).</li> <li>The tape operation (always unmount).</li>
</ul> <h2>PRIVILEGE REQUIRED</h2>
<p>The file is protected by UNIX mode bits. Creating the file requires the &quot;w&quot; (write) and &quot;x&quot; (execute) permissions on the <i>/var/lib/openafs/backup</i> directory. Editing the file requires the &quot;w&quot; (write) permission on the file.</p> <h2>EXAMPLES</h2>
<p>The following example configuration files demonstrate one way to structure a configuration file for a stacker or backup dump file. The examples are not necessarily appropriate for a specific cell; if using them as models, be sure to adapt them to the cell's needs and equipment.</p> <h3>Example <i>CFG_device_name</i> File for Stackers</h3>
<p>In this example, the administrator creates the following entry for a tape stacker called &quot;stacker0.1&quot; in the <i>/var/lib/openafs/backup/tapeconfig</i> file. It has port offset 0.</p>

<pre>   2G   5K   /dev/stacker0.1   0
</pre>
<p>The administrator includes the following five lines in the <i>/var/lib/openafs/backup/CFG_stacker0.1</i> file. To review the meaning of each instruction, see &quot;DESCRIPTION&quot;.</p>

<pre>   MOUNT /var/lib/openafs/backup/stacker0.1
   UNMOUNT /var/lib/openafs/backup/stacker0.1
   AUTOQUERY NO
   ASK NO
   NAME_CHECK NO
</pre>
<p>Finally, the administrator writes the following executable routine in the <i>/var/lib/openafs/backup/stacker0.1</i> file referenced by the &quot;MOUNT&quot; and &quot;UNMOUNT&quot; instructions in the <i>CFG_stacker0.1</i> file.</p>

<pre>   #! /bin/csh -f
   set devicefile = $1
   set operation = $2
   set tries = $3
   set tapename = $4
   set tapeid = $5
   set exit_continue = 0
   set exit_abort = 1
   set exit_interactive = 2
   #--------------------------------------------
   if (${tries} &gt; 1) then
      echo &quot;Too many tries&quot;
      exit ${exit_interactive}
   endif
   if (${operation} == &quot;unmount&quot;) then
      echo &quot;UnMount: Will leave tape in drive&quot;
      exit ${exit_continue}
   endif
   if ((${operation} == &quot;dump&quot;)     |\
       (${operation} == &quot;appenddump&quot;)     |\
       (${operation} == &quot;savedb&quot;))  then
       stackerCmd_NextTape ${devicefile}
       if (${status} != 0)exit${exit_interactive}
       echo &quot;Will continue&quot;
       exit ${exit_continue}
   endif
   if ((${operation} == &quot;labeltape&quot;)    |\
       (${operation} == &quot;readlabel&quot;)) then
      echo &quot;Will continue&quot;
      exit ${exit_continue}
   endif
   echo &quot;Prompt for tape&quot;
   exit ${exit_interactive}
</pre>
<p>This routine uses two of the parameters passed to it by the Backup System: &quot;tries&quot; and &quot;operation&quot;. It follows the recommended practice of prompting for a tape if the value of the &quot;tries&quot; parameter exceeds one, because that implies that the stacker is out of tapes.</p>
<p>For a <b>backup dump</b> or backup savedb operation, the routine calls the example &quot;stackerCmd_NextTape&quot; function provided by the stacker's manufacturer. Note that the final lines in the file return the exit code that prompts the operator to insert a tape; these lines are invoked when either the stacker cannot load a tape or a the operation being performed is not one of those explicitly mentioned in the file (such as a restore operation).</p> <h3>Example <i>CFG_device_name</i> File for Dumping to a Data File</h3>
<p>In this example, the administrator creates the following entry for a backup data file called <i>HSM_device</i> in the <i>/var/lib/openafs/backup/tapeconfig</i> file. It has port offset 20.</p>

<pre>   1G   0K   /dev/HSM_device   20
</pre>
<p>The administrator includes the following lines in the <i>/var/lib/openafs/backup/CFG_HSM_device</i> file. To review the meaning of each instruction, see &quot;DESCRIPTION&quot;.</p>

<pre>   MOUNT /var/lib/openafs/backup/file
   FILE YES
   ASK NO
</pre>
<p>Finally, the administrator writes the following executable routine in the <i>/var/lib/openafs/backup/file</i> file referenced by the &quot;MOUNT&quot; instruction in the <i>CFG_HSM_device</i> file, to control how the Tape Coordinator handles the file.</p>

<pre>   #! /bin/csh -f
   set devicefile = $1
   set operation = $2
   set tries = $3
   set tapename = $4
   set tapeid = $5
   set exit_continue = 0
   set exit_abort = 1
   set exit_interactive = 2
   #--------------------------------------------
   if (${tries} &gt; 1) then
      echo &quot;Too many tries&quot;
      exit ${exit_interactive}
   endif
   if (${operation} == &quot;labeltape&quot;) then
      echo &quot;Won't label a tape/file&quot;
      exit ${exit_abort}
   endif
   if ((${operation} == &quot;dump&quot;)   |\
       (${operation} == &quot;appenddump&quot;)   |\
       (${operation} == &quot;restore&quot;)   |\
       (${operation} == &quot;savedb&quot;)    |\
       (${operation} == &quot;restoredb&quot;)) then
      /bin/rm -f ${devicefile}
      /bin/ln -s /hsm/${tapename}_${tapeid} ${devicefile}
      if (${status} != 0) exit ${exit_abort}
   endif
   exit ${exit_continue}
</pre>
<p>Like the example routine for a tape stacker, this routine uses the &quot;tries&quot; and &quot;operation&quot; parameters passed to it by the Backup System. The &quot;tries&quot; parameter tracks how many times the Tape Coordinator has attempted to access the file. A value greater than one indicates that the Tape Coordinator cannot access it, and the routine returns exit code 2 (&quot;exit_interactive&quot;), which results in a prompt for the operator to load a tape. The operator can use this opportunity to change the name of the backup data file specified in the <b>tapeconfig</b> file.</p>
<p>The primary function of this routine is to establish a link between the device file and the file to be dumped or restored. When the Tape Coordinator is executing a <b>backup dump</b>, <b>backup restore</b>, <b>backup</b> <b>savedb</b>, or <b>backup restoredb</b> operation, the routine invokes the UNIX &quot;ln -s&quot; command to create a symbolic link from the backup data file named in the <i>tapeconfig</i> file to the actual file to use (this is the recommended method). It uses the value of the &quot;tapename&quot; and &quot;tapeid&quot; parameters to construct the file name.</p> <h2>SEE ALSO</h2>
<p><b>tapeconfig</b>(5), <b>backup_diskrestore</b>(8), <b>backup_dump</b>(8), <b>backup_restoredb</b>(8), <b>backup_savedb</b>(8), <b>backup_volrestore</b>(8), <b>backup_volsetrestore</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
