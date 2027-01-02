---
title: "backup_jobs(8)"
name: "backup_jobs"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_jobs/"
description: "backup_jobs – Lists pending and running operations in interactive mode"
---

<p>backup_jobs – Lists pending and running operations in interactive mode</p> <h2>SYNOPSIS</h2>
<p>jobs [-help]</p><p>j [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup jobs</b> command lists the job ID number and status of each <b>backup</b> operation running or pending in the current interactive session.</p>
<p>This command can be issued in interactive mode only. If the issuer of the <b>backup interactive</b> command included the <b>-localauth</b> flag, the <b>-cell</b> argument, or both, those settings apply to this command also.</p>
<p>To terminate operations that appear in the output, issue the <b>backup</b> <b>kill</b> command and identify the operation to cancel with the job ID number from this command's output.</p>
<p>To check the status of a Tape Coordinator, rather than of a certain operation, use the <b>backup status</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output always includes the expiration date and time of the tokens that the <b>backup</b> command interpreter is using during the current interactive session, in the following format:</p>

<pre>   &lt;date&gt;   &lt;time&gt;: TOKEN EXPIRATION
</pre>
<p>If the execution date and time specified for a scheduled dump operation is later than &lt;date time&gt;, then its individual line (as described in the following paragraphs) appears below this line to indicate that the current tokens will not be available to it.</p>
<p>If the issuer of the backup command included the <b>-localauth</b> flag when entering interactive mode, the line instead reads as follows:</p>

<pre>   :  TOKEN NEVER EXPIRES
</pre>
<p>The entry for a scheduled dump operation has the following format:</p>

<pre>   Job &lt;job_ID&gt;:  &lt;timestamp&gt;:  dump  &lt;volume_set&gt;  &lt;dump_level&gt;
</pre>
<p>where</p>
<dl> 
<dt>&lt;job_ID&gt;</dt> 
<dd>Is a job identification number assigned by the Backup System.</dd> 
<dt>&lt;timestamp&gt;</dt> 
<dd>Indicates the date and time the dump operation is to begin, in the format <i>month</i>/<i>date</i>/<i>year</i> <i>hours</i>:<i>minutes</i> (in 24-hour format)</dd> 
<dt>&lt;volume_set&gt;</dt> 
<dd>Indicates the volume set to dump.</dd> 
<dt>&lt;dump_level&gt;</dt> 
<dd>Indicates the dump level at which to perform the dump operation.</dd>
</dl>
<p>The line for a pending or running operation of any other type has the following format:</p>

<pre>   Job &lt;job_ID&gt;:  &lt;operation&gt;  &lt;status&gt;
</pre>
<p>where</p>
<dl> 
<dt>&lt;job_ID&gt;</dt> 
<dd>Is a job identification number assigned by the Backup System.</dd> 
<dt>&lt;operation&gt;</dt> 
<dd>Identifies the operation the Tape Coordinator is performing, which is initiated by the indicated command:</dd>
</dl> <dl> 
<dt>Dump (<i>dump name</i>)</dt> 
<dd>Initiated by the backup dump command. The <i>dump name</i> has the following format:  <pre>    &lt;volume_set_name&gt;.&lt;dump_level_name&gt;
    </pre> </dd> 
<dt>Restore</dt> 
<dd>Initiated by the <b>backup diskrestore</b>, <b>backup volrestore</b>, or <b>backup</b> <b>volsetrestore</b> command.</dd> 
<dt>Labeltape (<i>tape_label</i>)</dt> 
<dd>Initiated by the <b>backup labeltape</b>n command. The <i>tape_label</i> is the name specified by the <b>backup labeltape</b> command's <b>-name</b> or <b>-pname</b> argument.</dd> 
<dt>Scantape</dt> 
<dd>Initiated by the <b>backup scantape</b> command.</dd> 
<dt>SaveDb</dt> 
<dd>Initiated by the <b>backup savedb</b> command.</dd> 
<dt>RestoreDb</dt> 
<dd>Initiated by the <b>backup restoredb</b> command.</dd>
</dl> 
<dl> 
<dt>&lt;status&gt;</dt> 
<dd>Indicates the job's current status in one of the following messages. If no message appears, the job is either still pending or has finished.</dd>
</dl> <dl> 
<dt><i>number</i> Kbytes, volume <i>volume_name</i></dt> 
<dd>For a running dump operation, indicates the number of kilobytes copied to tape or a backup data file so far, and the volume currently being dumped.</dd> 
<dt><i>number</i> Kbytes, restore.volume</dt> 
<dd>For a running restore operation, indicates the number of kilobytes copied into AFS from a tape or a backup data file so far.</dd> 
<dt>[abort requested]</dt> 
<dd>The <b>backup kill</b> command was issued, but the termination signal has yet to reach the Tape Coordinator.</dd> 
<dt>[abort sent]</dt> 
<dd>The operation is canceled by the <b>backup kill</b> command. Once the Backup System removes an operation from the queue or stops it from running, it no longer appears at all in the output from the command.</dd> 
<dt>[butc contact lost]</dt> 
<dd>The backup command interpreter cannot reach the Tape Coordinator. The message can mean either that the Tape Coordinator handling the operation was terminated or failed while the operation was running, or that the connection to the Tape Coordinator timed out.</dd> 
<dt>[done]</dt> 
<dd>The Tape Coordinator has finished the operation.</dd> 
<dt>[drive wait]</dt> 
<dd>The operation is waiting for the specified tape drive to become free.</dd> 
<dt>[operator wait]</dt> 
<dd>The Tape Coordinator is waiting for the backup operator to insert a tape in the drive.</dd>
</dl>  <h2>EXAMPLES</h2>
<p>The following example shows that two restore operations and one dump operation are running (presumably on different Tape Coordinators) and that the <b>backup</b> command interpreter's tokens expire on 22 April 1999 at 10:45 am:</p>

<pre>   backup&gt; jobs
   Job 1: Restore, 1306 Kbytes, restore.volume
   Job 2: Dump (user.sunday1), 34 Kbytes, volume user.pat.backup
   Job 3: Restore, 2498 Kbytes, restore.volume
          04/22/1999 10:45: TOKEN EXPIRATION
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None. However, queuing any operation requires privilege, and it is possible to issue this command only within the interactive session in which the jobs are queued.</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>backup_interactive</b>(8), <b>backup_kill</b>(8), <b>backup_quit</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
