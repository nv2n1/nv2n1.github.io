---
title: "butc(8)"
name: "butc"
section: "8"
letter: "b"
url: "/docs/linux/man/8-butc/"
description: "butc – Initializes the Tape Coordinator process"
---

<p>butc – Initializes the Tape Coordinator process</p> <h2>SYNOPSIS</h2>
<p>butc [-port &lt;port offset&gt;] [-debuglevel (0 | 1 | 2)] [-cell &lt;cell name&gt;] [-noautoquery] [-rxbind] [-localauth] [-auditlog &lt;file | sysvmq&gt; [-audit-interface &lt;interface&gt;]] [-allow_unauthenticated] [-help]</p><p>butc [-p &lt;port offset&gt;] [-d (0 | 1 | 2)] [-c &lt;cell name&gt;] [-n] [-r] [-l] [-auditl &lt;file | sysvmq&gt; [--audit-i &lt;interface&gt;]] [-al] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>butc</b> command initializes a Tape Coordinator process on a Tape Coordinator machine, enabling an operator to direct Backup System requests to the associated tape device or backup data file. (The Tape Coordinator controls a backup data file if the &quot;FILE YES&quot; instruction appears in the <i>/var/lib/openafs/backup/CFG_device_name</i> file that corresponds to the Tape Coordinator's entry in the <i>/var/lib/openafs/backup/tapeconfig</i> file. For the sake of simplicity, the following discusses tape devices only.)</p>
<p>It is conventional to start and run the Tape Coordinator in the foreground. In this case, it runs on its own connection, which is unavailable for any other use and must remain open the entire time the Tape Coordinator is to accept backup requests and while it is executing them. (When using a window manager, the connection corresponds to a separate command shell window.) The Tape Coordinator can run in the background if the <i>CFG_device_name</i> file is configured to eliminate any need for the Tape Coordinator to prompt the operator. In both the foreground and background, the Tape Coordinator writes operation traces and other output to the standard output stream on the connection over which it was started. Use the <b>-debuglevel</b> argument to control the amount of information that appears. The Tape Coordinator also writes traces and error messages to two files in the local <i>/var/lib/openafs/backup</i> directory:</p>
<ul> <li>The <i>TE_device_name</i> file records problems that the Tape Coordinator encounters as it executes backup operations.</li> <li>The <i>TL_device_name</i> file records a trace of operations as well as the same errors written to the <i>TE_device_name</i> file.</li>
</ul>
<p>The Tape Coordinator creates the files automatically as it initializes. If there are existing files, the Tape Coordinator renames them with a &quot;.old&quot; extension, overwriting the existing &quot;.old&quot; files if they exist. It derives the <i>device_name</i> part of the file names by stripping off the device name's <i>/dev/</i> prefix and replacing any other slashes with underscores. For example, the files are called <i>TE_rmt_4m</i> and <i>TL_rmt_4m</i> for a device called <i>/dev/rmt/4m</i>.</p>
<p>By default, at the beginning of each operation the Tape Coordinator prompts for the operator to insert the first tape into the drive and press Return. To suppress this prompt, include the <b>-noautoquery</b> flag on the command line or the instruction &quot;AUTOQUERY NO&quot; in the <i>/var/lib/openafs/backup/CFG_device_name</i> file. When the prompt is suppressed, the first required tape must be in the drive before a <b>backup</b> command is issued. For subsequent tapes, the Tape Coordinator uses its normal tape acquisition routine: if the <i>/var/lib/openafs/backup/CFG_device_name</i> file includes a &quot;MOUNT&quot; instruction, the Tape Coordinator invokes the indicated command; otherwise, it prompts the operator for the next tape.</p>
<p>To stop the Tape Coordinator process, enter an interrupt signal such as Ctrl-C over the dedicated connection (in the command shell window).</p>
<p>To cancel a backup operation that involves a tape before it begins (assuming the initial tape prompt has not been suppressed), enter the letter &quot;a&quot; (for &quot;abort&quot;) and press Return at the Tape Coordinator's prompt for the first tape.</p>
<p>Tape Coordinator operation depends on the correct configuration of certain files, as described in the following list:</p>
<ul> <li>The local <i>/var/lib/openafs/backup/tapeconfig</i> file must include an entry for the Tape Coordinator that specifies its device name and port offset number, among other information; for details, <b>tapeconfig</b>(5).</li> <li>The port offset number recorded in the Tape Coordinator's entry in the Backup Database must match the one in the <i>tapeconfig</i> file. Create the Backup Database entry by using the <b>backup addhost</b> command.</li> <li>The optional <i>/var/lib/openafs/backup/CFG_device_name</i> file can contain instructions for mounting and unmounting tapes automatically (when using a tape stacker or jukebox, for instance) or automating other aspects of the backup process. The <i>device_name</i> part of the name is derived as described previously for the <i>TE_device_name</i> and <i>TL_device_name</i> files.</li>
</ul> <h2>CAUTIONS</h2>
<p>If the Tape Coordinator machine is an AIX machine, use the SMIT utility to set the device's block size to 0 (zero), indicating variable block size. Otherwise, tape devices attached to machines running other operating systems sometimes cannot read tapes written on AIX machines. For instructions, see the <i>OpenAFS Administration Guide</i> chapter about configuring the Backup System.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-port</b> &lt;<i>port offset</i>&gt;</dt> 
<dd>Specifies the port offset number of the Tape Coordinator to initialize.</dd> 
<dt><b>-debuglevel</b></dt> 
<dd>Controls the amount and type of messages the Tape Coordinator displays on the standard output stream. Provide one of three acceptable values:</dd>
</dl> <ul> <li>0 to display the minimum level of detail required to describe Tape Coordinator operations, including prompts for tapes, messages that indicate the beginning and end of operations, and error messages. This is the default value.</li> <li>1 to display the names of the volumes being dumped or restored as well as the information displayed at level 0.</li> <li>2 to display all messages also being written to the <i>TL_device_name</i> log file.</li>
</ul> 
<dl> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which the Tape Coordinator operates (the cell to which the file server machines that house affected volumes belong). If this argument is omitted, the Tape Coordinator runs in the local cell as defined in the local <i>/etc/openafs/ThisCell</i> file. Do not combine this flag with the <b>-localauth</b> argument.</dd> 
<dt><b>-noautoquery</b></dt> 
<dd>Suppresses the Tape Coordinator's prompt for insertion of the first tape needed for an operation. The operator must insert the tape into the drive before issuing the <b>backup</b> command that initializes the operation.</dd> 
<dt><b>-rxbind</b></dt> 
<dd>Bind the Rx socket to the primary interface only. If not specified, the Rx socket will listen on all interfaces.</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using the server encryption key with the highest key version number in the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i>. The <b>butc</b> command interpreter presents the ticket, which never expires, to the Volume Server and Volume Location Server to use in mutual authentication. <p>Do not combine this argument with the <b>-cell</b> flag, and use it only when logged on to a server machine as the local superuser &quot;root&quot;; client machines do not have <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> files.</p> </dd> 
<dt><b>-auditlog</b> &lt;<i>log path</i>&gt;</dt> 
<dd>Turns on audit logging, and sets the path for the audit log. The audit log records information about RPC calls, including the name of the RPC call, the host that submitted the call, the authenticated entity (user) that issued the call, the parameters for the call, and if the call succeeded or failed.</dd> 
<dt><b>-audit-interface</b> &lt;(file | sysvmq)&gt;</dt> 
<dd>Specifies what audit interface to use. Defaults to &quot;file&quot;. See <b>fileserver</b>(8) for an explanation of each interface.</dd> 
<dt><b>-allow_unauthenticated</b></dt> 
<dd>By default the <b>butc</b> requires clients performing TC_ RPCs to authenticate themselves, behavior introduced in the fix for OPENAFS-SA-2018-001. This option reverts to the historical behavior of only using the rxnull security class for incoming connections. Use of this option is strongly disrecommended; it is provided only for backwards compatibility with older clients in environments where <b>backup</b> and <b>butc</b> communicate over a secure network that denies access to untrusted parties.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command starts the Tape Coordinator with port offset 7 at debug level 1, meaning the Tape Coordinator reports the names of volumes it is dumping or restoring.</p>

<pre>   % butc -port 7 -debuglevel 1
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server or Volume Location (VL) Server is running, and on every file server machine that houses a volume to be backed up. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to the Tape Coordinator machine as the local superuser &quot;root&quot;. In addition, the issuer must be able to read and write to the log and configuration files in the local <i>/var/lib/openafs/backup</i> directory.</p> <h2>SEE ALSO</h2>
<p><b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>ThisCell</b>(5), <b>UserList</b>(5), <b>butc</b>(5), <b>butc_logs</b>(5), <b>tapeconfig</b>(5), <b>backup_addhost</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
