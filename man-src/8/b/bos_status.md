---
title: "bos_status(8)"
name: "bos_status"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_status/"
description: "bos_status – Displays the status of server processes"
---

<p>bos_status – Displays the status of server processes</p> <h2>SYNOPSIS</h2>
<p>bos status -server &lt;machine name&gt; [-instance &lt;server process name&gt;+] [-long] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos stat -s &lt;machine name&gt; [-i &lt;server process name&gt;+] [-lon] [-c &lt;cell name&gt;] [-n] [-loc] [-h]</p><h2>DESCRIPTION</h2>
<p>The bos status command reports the status of processes on the server machine named by the <b>-server</b> argument, either</p>
<ul> <li>All of the AFS server processes listed in the <i>/etc/openafs/BosConfig</i> file</li> <li>Only these processes named by the -instance argument</li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine for which to report server process status. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8).</dd> 
<dt>-instance</dt> 
<dd>Names each process for which to report status. Use the process name assigned with the <b>-instance</b> argument to the <b>bos</b> command. The output from the <b>bos status</b> command lists the names.</dd> 
<dt>-long</dt> 
<dd>Produces more detailed status information.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output for a process includes at least one line, which reports one of the following as the process's current status:</p>
<ul> <li>&quot;currently running normally&quot;. The process's status flag in the <b>BosConfig</b> file is &quot;Run&quot;. For <b>cron</b> entries, this message indicates only that the command is scheduled to run, not necessarily that it was executing when the <b>bos</b> <b>status</b> command was issued.</li> <li>&quot;disabled&quot;. The process is not running, and its <b>BosConfig</b> status flag is &quot;NotRun&quot;.</li> <li>&quot;temporarily disabled&quot;. The process is not running although its status flag in the <b>BosConfig</b> file is &quot;Run&quot;. Either an administrator used the <b>bos</b> <b>shutdown</b> command to stop it, or the</li> <li>BOS Server stopped trying to restart it after numerous failed attempts. In the second case, the auxiliary message is &quot;stopped for too many errors&quot;.</li> <li>&quot;temporarily enabled&quot;. The process is running although its status flag in the <b>BosConfig</b> file is &quot;NotRun&quot;. An administrator has used the <b>bos startup</b> command to start it.</li>
</ul>
<p>If one of the following special circumstances applies to the process, the indicated message appears in its entry:</p>
<ul> <li>&quot;has core file&quot;. The process failed and created a core file in the <i>/var/log/openafs</i> directory. If the BOS Server was able to restart the process after the failure, the primary status is &quot;currently running normally&quot;.</li> <li>&quot;stopped for too many errors&quot;. The reason for the primary status &quot;temporarily disabled&quot; is that the BOS Server's attempts to restart the process all failed.</li>
</ul>
<p>The entry for the fs process always includes a second line to report the process's &quot;Auxiliary status&quot;, which is one of the following:</p>
<ul> <li>&quot;file server running&quot;. The File Server and Volume Server components of the File Server process are running normally.</li> <li>&quot;salvaging file system&quot;. The Salvager is running, so the File Server and Volume Server are temporarily disabled. The BOS Server restarts them as soon as the Salvager is finished.</li>
</ul>
<p>The entry for a cron process includes an &quot;Auxiliary status&quot; that reports when the command will next execute.</p>
<p>If the -long flag is used, each entry includes the following additional information:</p>
<ul> <li>The process's type (&quot;simple&quot;, &quot;fs&quot;, or &quot;cron&quot;).</li> <li>The day and time the process last started or restarted.</li> <li>The number of &quot;proc starts&quot;, which is how many times the BOS Server has started or restarted the process since it started itself.</li> <li>The &quot;Last exit&quot; time when the process (or one of the component processes in the <b>fs</b> process) last terminated. This line does not appear if the process has not terminated since the BOS Server started.</li> <li>The &quot;Last error exit&quot; time when the process (or one of the component processes in the <b>fs</b> process) last failed due to an error. A further explanation such as &quot;due to shutdown request&quot; sometimes appears. This line does not appear if the process has not failed since the BOS Server started.</li> <li>Each command that the BOS Server invokes to start the process, as specified by the <b>-cmd</b> argument to the <b>bos create</b> command.</li> <li>The pathname of the notifier program that the BOS Server invokes when the process terminates (if any), as specified by the <b>-notifier</b> argument to the <b>bos create</b> command.</li>
</ul>
<p>If the -long flag is provided and the BOS Server discovers that the mode bits on files and subdirectories in the local <i>/usr/afs</i> directory differ from the expected values, it prints the following warning message:</p>

<pre>   Bosserver reports inappropriate access on server directories
</pre>
<p>The following chart summarizes the expected mode bit settings. A question mark indicates that the BOS Server does not check that bit.</p> <h2>EXAMPLES</h2>
<p>The following example command displays the status of processes on the machine <b>fs3.example.com</b>:</p>

<pre>   % bos status fs3.example.com
   Instance buserver, currently running normally.
   Instance kaserver, currently running normally.
   Instance ptserver, currently running normally.
   Instance vlserver, currently running normally.
   Instance fs, has core file, currently running normally.
       Auxiliary status is: file server running.
   Instance upserver, currently running normally.
</pre>
<p>The following example command displays a detailed status report for the <b>fs</b> and <b>ptserver</b> processes on the machine <b>fs1.example.com</b>.</p>

<pre>   % bos status -server fs1.example.com -instance fs ptserver -long
   Instance fs, (type is fs), currently running normally.
      Auxiliary status is: file server running.
      Process last started at Wed Jan 7 5:34:49 1998 (3 proc starts)
      Last exit at Wed Jan 7 5:34:49 1998
      Last error exit at Wed Jan 7 5:34:49 1998, due to shutdown
          request
      Command 1 is '/usr/lib/openafs/fileserver'
      Command 2 is '/usr/lib/openafs/volserver'
      Command 3 is '/usr/lib/openafs/salvager'
   Instance ptserver, (type is simple) currently running normally.
      Process last started at Tue Jan 6 8:29:19 1998 (1 proc starts)
      Command 1 is '/usr/lib/openafs/ptserver'
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>bos</b>(8), <b>bos_create</b>(8), <b>bos_shutdown</b>(8), <b>bos_startup</b>(8), <b>bos_status</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
