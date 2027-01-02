---
title: "bos_restart(8)"
name: "bos_restart"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_restart/"
description: "bos_restart – Restarts a server process"
---

<p>bos_restart – Restarts a server process</p> <h2>SYNOPSIS</h2>
<p>bos restart -server &lt;machine name&gt; [-instance &lt;instances&gt;+] [-bosserver] [-all] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos res -s &lt;machine name&gt; [-i &lt;instances&gt;+] [-b] [-a] [-c &lt;cell name&gt;] [-n] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>bos restart</b> command stops and immediately restarts server processes on the server machine named by the <b>-server</b> argument. Indicate which process or processes to restart by providing one of the following arguments:</p>
<ul> <li>The <b>-instance</b> argument names each AFS server process to stop and restart immediately, regardless of its status flag in the <i>/etc/openafs/BosConfig</i> file. Do not include <b>bosserver</b> in the list of processes; use the <b>-bosserver</b> flag instead.</li> <li>The <b>-bosserver</b> flag stops all AFS server processes running on the machine, including the BOS Server. A new BOS Server starts immediately, and it starts a new instance of each process that is marked with the &quot;Run&quot; status flag in the <i>BosConfig</i> file.</li> <li>The <b>-all</b> flag stops all AFS server processes running on the machine, except the BOS Server, and immediately restarts the processes that are marked with the &quot;Run&quot; status flag in the <i>BosConfig</i> file.</li>
</ul>
<p>This command does not change a process's status flag in the <i>BosConfig</i> file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine on which to restart each process. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8).</dd> 
<dt><b>-instance</b> &lt;<i>instances</i>&gt;+</dt> 
<dd>Names each process to stop and then restart immediately regardless of its status flag setting. Use the process name assigned with the <b>-instance</b> argument to the <b>bos create</b> command. The output from the <b>bos status</b> command lists the names. Provide this flag or one of the <b>-bosserver</b> or <b>-all</b> options, but do not combine them.</dd> 
<dt><b>-bosserver</b></dt> 
<dd>Stops all AFS server processes running on the machine, including the BOS Server. A new BOS Server instance immediately starts, and starts all processes marked with the &quot;Run&quot; status flag in the <i>BosConfig</i> file. Provide this flag or one of the <b>-instance</b> or <b>-all</b> options, but do not combine them.</dd> 
<dt><b>-all</b></dt> 
<dd>Stops all AFS server processes running on the machine other than the BOS Server, and immediately restarts the processes marked with the <b>Run</b> status flag in the <i>BosConfig</i> file. Provide this flag or one of the <b>-instance</b> or <b>-bosserver</b> options, but do not combine them.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command stops and restarts all processes running on the machine &quot;fs3.example.com&quot;, including the BOS Server.</p>

<pre>   % bos restart -server fs3.example.com -bosserver
</pre>
<p>The following command stops and restarts all processes running on the machine &quot;fs5.example.com&quot;, excluding the BOS Server.</p>

<pre>   % bos restart -server fs5.example.com -all
</pre>
<p>The following command stops and restarts the Protection Server and Volume Location (VL) Server processes on the machine &quot;db3.example.com&quot;:</p>

<pre>   % bos restart -server db3.example.com -instance ptserver vlserver
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine named by the <b>-server</b> argument, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>UserList</b>(5), <b>bos</b>(8), <b>bos_create</b>(8), <b>bos_status</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
