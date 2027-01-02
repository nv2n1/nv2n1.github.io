---
title: "bos_startup(8)"
name: "bos_startup"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_startup/"
description: "bos_startup – Starts a process without changing its status flag"
---

<p>bos_startup – Starts a process without changing its status flag</p> <h2>SYNOPSIS</h2>
<p>bos startup -server &lt;machine name&gt; [-instance &lt;instances&gt;+] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos startu -s &lt;machine name&gt; [-i &lt;instances&gt;+] [-c &lt;cell name&gt;] [-n] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>bos startup</b> command starts, on the server machine named by the <b>-server</b> argument, either:</p>
<ul> <li>All AFS server processes not currently running but marked with the &quot;Run&quot; status flag in the <i>/etc/openafs/BosConfig</i> file.</li> <li>Each process specified by <b>-instance</b> argument, even if its status flag in the <b>BosConfig</b> file is &quot;NotRun&quot;.</li>
</ul>
<p>To start a process and set its <i>BosConfig</i> status flag to &quot;Run&quot;, use the <b>bos start</b> command instead.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine on which to start processes. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8).</dd> 
<dt><b>-instance</b> &lt;<i>instances</i>&gt;+</dt> 
<dd>Names each process to start. Use the process name assigned with the <b>-instance</b> argument to the <b>bos create</b> command. The output from the <b>bos status</b> command lists the names.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command starts all processes marked with status flag &quot;Run&quot; in the <i>BosConfig</i> file on the machine &quot;fs3.example.com&quot; that are not currently running.</p>

<pre>   % bos startup fs3.example.com
</pre>
<p>The following command starts the <b>buserver</b>, <b>kaserver</b>, <b>ptserver</b>, and <b>vlserver</b> processes running on the machine &quot;db2.example.com&quot;, even if their status flags in the <i>BosConfig</i> file are &quot;NotRun&quot;.</p>

<pre>   % bos startup -server db2.example.com \
       -instance buserver kaserver ptserver vlserver
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine named by the <b>-server</b> argument, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>UserList</b>(5), <b>bos</b>(8), <b>bos_create</b>(8), <b>bos_start</b>(8), <b>bos_status</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
