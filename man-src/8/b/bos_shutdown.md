---
title: "bos_shutdown(8)"
name: "bos_shutdown"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_shutdown/"
description: "bos_shutdown – Stops a process without changing its status flag"
---

<p>bos_shutdown – Stops a process without changing its status flag</p> <h2>SYNOPSIS</h2>
<p>bos shutdown -server &lt;machine name&gt; [-instance &lt;instances&gt;+] [-wait] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos sh -s &lt;machine name&gt; [-i &lt;instances&gt;+] [-w] [-c &lt;cell name&gt;] [-n] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>bos shutdown</b> command stops, on the server machine named by the <b>-server</b> argument, either</p>
<ul> <li>All of the currently running AFS server processes, except the BOS Server.</li> <li>Only the processes specified by the <b>-instance</b> argument.</li>
</ul>
<p>This command does not change a process's status flag in the <i>/etc/openafs/BosConfig</i> file, but only in the BOS Server's memory. To stop a process and change its <i>BosConfig</i> status flag, use the <b>bos</b> <b>stop</b> command instead.</p>
<p>Once stopped with this command, a process does not run again until an administrator starts it by using the <b>bos start</b>, <b>bos startup</b>, or <b>bos restart</b> command, or until the BOS Server restarts (assuming that the process's <i>BosConfig</i> status flag is &quot;Run&quot;).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine on which to stop processes. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8).</dd> 
<dt><b>-instance</b> &lt;<i>instances</i>&gt;+</dt> 
<dd>Names each process to stop. Use the process name assigned with the <b>-instance</b> argument to the <b>bos create</b> command. The output from the <b>bos status</b> command lists the names. Omit this argument to stop all processes other than the BOS Server.</dd> 
<dt><b>-wait</b></dt> 
<dd>Delays the return of the command shell prompt until all processes actually stop. If this argument is omitted, the prompt returns almost immediately even if all processes are not stopped.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command stops all processes other than the BOS Server on the machine &quot;fs3.example.com&quot;.</p>

<pre>   % bos shutdown fs3.example.com
</pre>
<p>The following command stops the &quot;upserver&quot; process (server portion of the Update Server) on the machine &quot;fs5.example.com&quot;.</p>

<pre>   % bos shutdown -server fs5.example.com -instance upserver
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine named by the <b>-server</b> argument, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>UserList</b>(5), <b>bos</b>(8), <b>bos_create</b>(8), <b>bos_restart</b>(8), <b>bos_start</b>(8), <b>bos_startup</b>(8), <b>bos_status</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
