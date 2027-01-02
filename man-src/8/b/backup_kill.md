---
title: "backup_kill(8)"
name: "backup_kill"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_kill/"
description: "backup_kill – Terminates a pending or running operation"
---

<p>backup_kill – Terminates a pending or running operation</p> <h2>SYNOPSIS</h2>
<p>backup kill -id &lt;job ID or dump set name&gt; [-help]</p><p>backup k k -i &lt;job ID or dump set name&gt; [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup kill</b> command dequeues a Backup System operation that is pending, or terminates an operation that is running, in the current interactive session. It is available only in interactive mode. If the issuer of the <b>backup interactive</b> command included the <b>-localauth</b> flag, the <b>-cell</b> argument, or both, then those settings apply to this command also.</p>
<p>To terminate a dump operation, specify either the dump name (<i>volume_set_name</i>.<i>dump_level_name</i>) or its job ID number, which appears in the output from the <b>backup jobs</b> command. To terminate any other type of operation, provide the job ID number.</p>
<p>The effect of terminating an operation depends on the type and current state of the operation:</p>
<ul> <li>If an operation is still pending, the Tape Coordinator removes it from the queue with no other lasting effects.</li> <li>If the Tape Coordinator is unable to process the termination signal before an operation completes, it simply confirms the operation's completion. The operator must take the action necessary to undo the effects of the incorrect operation.</li> <li>If a tape labeling operation is running, the effect depends on when the Tape Coordinator receives the termination signal. The labeling operation is atomic, so it either completes or does not begin at all. Use the <b>backup readlabel</b> command to determine if the labeling operation completed, and reissue the <b>backup labeltape</b> command to overwrite the incorrect label if necessary.</li> <li>If a tape scanning operation is running, it terminates with no other effects unless the <b>-dbadd</b> flag was included on the <b>backup</b> command. In that case, the Backup System possibly has already written new Backup Database records to represent dumps on the scanned tape. If planning to restart the scanning operation, first locate and remove the records created during the terminated operation: a repeated <b>backup</b> <b>scantape</b> operation exits automatically when it finds that a record that it needs to create already exists.</li> <li>If a dump operation is running, all of the volumes written to the tape or backup data file before the termination signal is received are complete and usable. If the operation is restarted, the Backup System performs all the dumps again from scratch, and assigns a new dump ID number. If writing the new dumps to the same tape or file, the operator must relabel it first if the interrupted dump is not expired. If writing the new dump to a different tape or file, the operator can remove the dump record associated with the interrupted dump to free up space in the database.</li> <li>If a restore operation is running, completely restored volumes are online and usable. However, it is unlikely that many volumes are completely restored, given that complete restoration usually requires data from multiple tapes. If the termination signal comes before the Backup System has accessed all of the necessary tapes, each volume is only partially written and is never brought online. It is best to restart the restore operation from scratch to avoid possible inconsistencies. See also &quot;CAUTIONS&quot;.</li>
</ul> <h2>CAUTIONS</h2>
<p>It is best not to issue the <b>backup kill</b> command against restore operations. If the termination signal interrupts a restore operation as the Backup System is overwriting an existing volume, it is possible to lose the volume entirely (that is, to lose both the contents of the volume as it was before the restore and any data that was restored before the termination signal arrived). The data being restored still exists on the tape, but some data can be lost permanently.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-id</b> &lt;<i>job ID or dump set name</i>&gt;</dt> 
<dd>Identifies the backup operation to terminate. Provide one of two types of values:</dd>
</dl> <ul> <li>The operation's job ID number, as displayed in the output of the <b>backup</b> <b>jobs</b> command.</li> <li>For a dump operation, either the job ID number or a dump name of the form <i>volume_set_name</i>.<i>dump_level_name</i>, where <i>volume_set_name</i> is the name of the volume set being dumped and <i>dump_level_name</i> is the last element in the dump level pathname at which the volume set is being dumped. The dump name appears in the output of the <b>backup jobs</b> command along with the job ID number.</li>
</ul> 
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command terminates the operation with job ID 5:</p>

<pre>   backup&gt; kill 5
</pre>
<p>The following command terminates the dump operation called &quot;user.sunday1&quot;:</p>

<pre>   backup&gt; kill user.sunday1
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have the privilege required to initiate the operation being cancelled. Because this command can be issued only within the interactive session during which the operation was initiated, the required privilege is essentially guaranteed.</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>backup_interactive</b>(8), <b>backup_jobs</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
