---
title: "bos_delete(8)"
name: "bos_delete"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_delete/"
description: "bos_delete – Deletes a server process from the BosConfig file"
---

<p>bos_delete – Deletes a server process from the BosConfig file</p> <h2>SYNOPSIS</h2>
<p>bos delete -server &lt;machine name&gt; -instance &lt;server process name&gt;+ [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos d -s &lt;machine name&gt; -i &lt;server process name&gt;+ [-c &lt;cell name&gt;] [-n] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>bos delete</b> command removes the <i>/etc/openafs/BosConfig</i> entry for each process indicated by the <b>-instance</b> argument, on the server machine named by the <b>-server</b> argument.</p>
<p>Before issuing this command, issue the bos stop command to stop the process and set its status flag in the <i>BosConfig</i> file to &quot;NotRun&quot;. The <b>bos delete</b> command fails with an error message if a process's status flag is &quot;Run&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine on which to delete the server process entry from the <i>/etc/openafs/BosConfig</i> file. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8).</dd> 
<dt><b>-instance</b> &lt;<i>server process name</i>&gt;+</dt> 
<dd>Names each process to delete. Use the name assigned with the <b>-instance</b> argument to the <b>bos create</b> command; process names appear in the output of the <b>bos status</b> command.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command removes the <b>buserver</b>, <b>kaserver</b>, <b>ptserver</b>, and <b>vlserver</b> entries from the <i>BosConfig</i> file on &quot;db3.example.com&quot;, a database server machine being decommissioned.</p>

<pre>   % bos delete -server db3.example.com \
       -instance buserver kaserver ptserver vlserver
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine named by the <b>-server</b> argument, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p>
<p>The <b>bos delete</b> command cannot be run against servers which are in restricted mode.</p> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>UserList</b>(5), <b>bos</b>(8), <b>bos_create</b>(8), <b>bos_status</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
