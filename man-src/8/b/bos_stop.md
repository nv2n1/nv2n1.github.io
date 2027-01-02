---
title: "bos_stop(8)"
name: "bos_stop"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_stop/"
description: "bos_stop – Stops a process after changing its status flag"
---

<p>bos_stop – Stops a process after changing its status flag</p> <h2>SYNOPSIS</h2>
<p>bos stop -server &lt;machine name&gt; -instance &lt;server process name&gt;+ [-wait] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos sto -s &lt;machine name&gt; -i &lt;server process name&gt;+ [-w] [-c &lt;cell name&gt;] [-n] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>bos stop</b> command sets the status flag for each process specified with the <b>-instance</b> argument to &quot;NotRun&quot; in the <i>/etc/openafs/BosConfig</i> file on the server machine named by the <b>-server</b> argument, then stops it.</p>
<p>To stop a process without changing its <i>BosConfig</i> status flag, use the <b>bos shutdown</b> command instead.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine on which to stop processes. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8).</dd> 
<dt><b>-instance</b> &lt;<i>server process name</i>&gt;+</dt> 
<dd>Names each process to stop. Use the process name assigned with the <b>-instance</b> argument to the <b>bos create</b> command. The output from the <b>bos status</b> command lists the names.</dd> 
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
<p>The following example command stops the <b>upserver</b> and <b>vlserver</b> processes on the machine &quot;fs7.example.com&quot;.</p>

<pre>   % bos stop -server fs7.example.com -instance upserver vlserver
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine named by the <b>-server</b> argument, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>UserList</b>(5), <b>bos</b>(8), <b>bos_create</b>(8), <b>bos_shutdown</b>(8), <b>bos_status</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
