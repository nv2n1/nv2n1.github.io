---
title: "backup_status(8)"
name: "backup_status"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_status/"
description: "backup_status – Reports a Tape Coordinator's status"
---

<p>backup_status – Reports a Tape Coordinator's status</p> <h2>SYNOPSIS</h2>
<p>backup status [-portoffset &lt;TC port offset&gt;] [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup st [-p &lt;TC port offset&gt;] [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup status</b> command displays which operation, if any, the indicated Tape Coordinator is currently executing.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-portoffset</b> &lt;<i>TC port offset</i>&gt;</dt> 
<dd>Specifies the port offset number of the Tape Coordinator for which to report the status.</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The following message indicates that the Tape Coordinator is not currently performing an operation:</p>

<pre>   Tape coordinator is idle
</pre>
<p>Otherwise, the output includes a message of the following format for each running or pending operation:</p>

<pre>   Task &lt;task_ID&gt;:  &lt;operation&gt;:   &lt;status&gt;
</pre>
<p>where</p>
<dl> 
<dt>&lt;task_ID&gt;</dt> 
<dd>Is a task identification number assigned by the Tape Coordinator. It begins with the Tape Coordinator's port offset number.</dd> 
<dt>&lt;operation&gt;</dt> 
<dd>Identifies the operation the Tape Coordinator is performing, which is initiated by the indicated command:</dd>
</dl> <dl> 
<dt>Dump</dt> 
<dd>The <b>backup dump</b> command.</dd> 
<dt>Restore</dt> 
<dd>The <b>backup diskrestore</b>, <b>backup volrestore</b>, or <b>backup</b> <b>volsetrestore</b> commands.</dd> 
<dt>Labeltape</dt> 
<dd>The <b>backup labeltape</b> command.</dd> 
<dt>Scantape</dt> 
<dd>The <b>backup scantape</b> command.</dd> 
<dt>SaveDb</dt> 
<dd>The <b>backup savedb</b> command.</dd> 
<dt>RestoreDb</dt> 
<dd>The <b>backup restoredb</b> command.</dd>
</dl> 
<dl> 
<dt>&lt;status&gt;</dt> 
<dd>Indicates the job's current status in one of the following messages.</dd>
</dl> <dl> 
<dt><i>number</i> Kbytes transferred, volume <i>volume_name</i></dt> 
<dd>For a running dump operation, indicates the number of kilobytes copied to tape or a backup data file so far, and the volume currently being dumped.</dd> 
<dt><i>number</i> Kbytes, restore.volume</dt> 
<dd>For a running restore operation, indicates the number of kilobytes copied into AFS from a tape or a backup data file so far.</dd> 
<dt>[abort requested]</dt> 
<dd>The <b>backup kill</b> command was issued, but the termination signal has yet to reach the Tape Coordinator.</dd> 
<dt>[abort sent]</dt> 
<dd>The operation is canceled by the <b>backup kill</b> command. Once the Backup System removes an operation from the queue or stops it from running, it no longer appears at all in the output from the command.</dd> 
<dt>[butc contact lost]</dt> 
<dd>The <b>backup</b> command interpreter cannot reach the Tape Coordinator. The message can mean either that the Tape Coordinator handling the operation was terminated or failed while the operation was running, or that the connection to the Tape Coordinator timed out.</dd> 
<dt>[done]</dt> 
<dd>The Tape Coordinator has finished the operation.</dd> 
<dt>[drive wait]</dt> 
<dd>The operation is waiting for the specified tape drive to become free.</dd> 
<dt>[operator wait]</dt> 
<dd>The Tape Coordinator is waiting for the backup operator to insert a tape in the drive.</dd>
</dl> 
<p>If the Tape Coordinator is communicating with an XBSA server (a third-party backup utility that implements the Open Group's Backup Service API [XBSA]), the following message appears last in the output:</p>

<pre>   &lt;XBSA_program&gt; Tape coordinator
</pre>
<p>where &lt;XBSA_program&gt; is the name of the XBSA-compliant program.</p> <h2>EXAMPLES</h2>
<p>The following example shows that the Tape Coordinator with port offset 4 has so far dumped about 1.5 MB of data for the current dump operation, and is currently dumping the volume named &quot;user.pat.backup&quot;:</p>

<pre>   % backup status -portoffset 4
   Task 4001:  Dump:   1520 Kbytes transferred,  volume user.pat.backup
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server is running, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>butc</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
