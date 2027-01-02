---
title: "bos_uninstall(8)"
name: "bos_uninstall"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_uninstall/"
description: "bos_uninstall – Reverts to the former version of a process's binary file"
---

<p>bos_uninstall – Reverts to the former version of a process's binary file</p> <h2>SYNOPSIS</h2>
<p>bos uninstall -server &lt;machine name&gt; -file &lt;files to uninstall&gt;+ [-dir &lt;destination dir&gt;] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos u -s &lt;machine name&gt; -f &lt;files to uninstall&gt;+ [-d &lt;destination dir&gt;] [-c &lt;cell name&gt;] [-n] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>bos uninstall</b> command replaces each binary file specified by the <b>-file</b> argument with its &quot;.BAK&quot; version on the server machine named by the <b>-server</b> argument, which is normally the binary distribution machine for its CPU/operating system type. It also changes the extension on the current &quot;.OLD&quot; version (if any) to &quot;.BAK&quot;. Each binary file must reside in the local <i>/usr/lib/openafs</i> directory unless the <b>-dir</b> argument names an alternate directory.</p>
<p>To start using the reverted binary immediately, issue the <b>bos restart</b> command. Otherwise, the BOS Server automatically restarts the process at the time defined in the <i>/etc/openafs/BosConfig</i> file; use the <b>bos</b> <b>getrestart</b> command to display the time and the <b>bos setrestart</b> time to set it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the binary distribution machine on which to revert to the &quot;.BAK&quot; version of binaries. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8). <p>If the machine is not a binary distribution machine and is running an &quot;upclientbin&quot; process, then the files are overwritten the next time the &quot;upclientbin&quot; process fetches the corresponding file from the distribution machine (by default within five minutes).</p> </dd> 
<dt><b>-file</b> &lt;<i>files to uninstall</i>&gt;+</dt> 
<dd>Names each binary file to replace with its &quot;.BAK&quot; version.</dd> 
<dt><b>-dir</b> &lt;<i>destinatino dir</i>&gt;</dt> 
<dd>Provides the complete pathname of the local disk directory containing each file named by the <b>-file</b> argument. It is necessary only if the binaries are not in the <i>/usr/lib/openafs</i> directory.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example command overwrites the <i>/usr/lib/openafs/kaserver</i> file on the machine &quot;fs4.example.com&quot; with its &quot;.BAK&quot; version, and the current &quot;.BAK&quot; version by the &quot;.OLD&quot; version.</p>

<pre>   % bos uninstall -server fs4.example.com -file kaserver
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine named by the <b>-server</b> argument, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p>
<p>The <b>bos uninstall</b> command cannot be run against servers running in restricted mode.</p> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>UserList</b>(5), <b>bos</b>(8), <b>bos_getrestart</b>(8), <b>bos_restart</b>(8), <b>bos_setrestart</b>(8), <b>upclient</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
