---
title: "bos_exec(8)"
name: "bos_exec"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_exec/"
description: "bos_exec – Executes a command on a remote server machine"
---

<p>bos_exec – Executes a command on a remote server machine</p> <h2>SYNOPSIS</h2>
<p>bos exec -server &lt;machine name&gt; -cmd &lt;command to execute&gt; [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos e -s &lt;machine name&gt; -cm &lt;command to execute&gt; [-ce &lt;cell name&gt;] [-n] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>bos exec</b> command executes the indicated command on the file server machine named by the <b>-server</b> argument. Its intended use is to reboot the machine, using the <i>/sbin/reboot</i> command or equivalent.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine on which to execute the command. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8).</dd> 
<dt><b>-cmd</b> &lt;<i>command to execute</i>&gt;</dt> 
<dd>Specifies the complete local disk pathname of the command to execute (for example, <i>/sbin/reboot</i>). Surround this argument with double quotes (&quot;&quot;) if the command contains one or more spaces.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command reboots the machine &quot;fs2.example.com&quot;. The issuer has previously issued the <b>bos shutdown</b> command to shutdown all processes cleanly.</p>

<pre>   % bos exec -server fs2.example.com -cmd /sbin/shutdown -r now
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine named by the <b>-server</b> argument, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p>
<p>The <b>bos exec</b> command is not available on servers running in restricted mode.</p> <h2>SEE ALSO</h2>
<p><b>bos</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
