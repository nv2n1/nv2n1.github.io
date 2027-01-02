---
title: "bos_install(8)"
name: "bos_install"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_install/"
description: "bos_install – Installs a new version of a binary file"
---

<p>bos_install – Installs a new version of a binary file</p> <h2>SYNOPSIS</h2>
<p>bos install -server &lt;machine name&gt; -file &lt;files to install&gt;+ [-dir &lt;destination dir&gt;] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos i -s &lt;machine name&gt; -f &lt;files to install&gt;+ [-d &lt;destination dir&gt;] [-c &lt;cell name&gt;] [-n] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>bos install</b> command copies each binary file specified with the <b>-file</b> argument to the local disk of the server machine named by the <b>-server</b> argument, which is normally the binary distribution machine for its CPU/operating system type. The destination directory is <i>/usr/lib/openafs</i> unless the <b>-dir</b> argument indicates an alternate directory. The source file's UNIX mode bits are preserved in the transfer.</p>
<p>If there is already a file of the same name in the destination directory, the BOS Server automatically saves it by adding a &quot;.BAK&quot; extension. If there is a current &quot;.BAK&quot; version at least seven days old, it replaces the current &quot;.OLD&quot; version. If there is no current &quot;.OLD&quot; version, the current &quot;.BAK&quot; version becomes the &quot;.OLD&quot; version automatically. The <b>bos getdate</b> command displays the timestamps on the current versions of the file.</p>
<p>To start using the new binary immediately, issue the bos restart command. Otherwise, the BOS Server automatically restarts the process at the time defined in the <i>/etc/openafs/BosConfig</i> file; use the <b>bos</b> <b>getrestart</b> command to display the time and the <b>bos setrestart</b> time to set it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the binary distribution machine on which to install the new binaries. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8). <p>If the machine is not a binary distribution machine and is running an &quot;upclientbin&quot; process, then the files are overwritten the next time the &quot;upclientbin&quot; process fetches the corresponding file from the distribution machine (by default within five minutes).</p> </dd> 
<dt><b>-file</b> &lt;<i>files to install</i>&gt;+</dt> 
<dd>Specifies the complete pathname of each binary file to copy into the destination directory. Each source directory can be on the local disk or in AFS, in which case the issuer of the <b>bos install</b> command must have the necessary AFS access rights and the local machine must run the Cache Manager. For the BOS Server to create &quot;.BAK&quot; and &quot;.OLD&quot; versions, the last element in the pathname (the filename) must match the name of a file in the destination directory. <b>bos_create</b>(8) lists the standard binary file names.</dd> 
<dt><b>-dir</b> &lt;<i>destination dir</i>&gt;</dt> 
<dd>Provides the complete pathname of the local disk directory in which to install binary files. It is necessary only if the destination directory is not <i>/usr/lib/openafs</i>.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command copies the file <i>/afs/example.com/rs_aix42/usr/lib/openafs/vlserver</i> to the file <i>/usr/lib/openafs/vlserver</i> on the machine &quot;fs3.example.com&quot;, which is the binary distribution machine for server machines running AIX 4.2 in the &quot;example.com&quot; cell. The current version of the <i>/usr/lib/openafs/vlserver</i> file is moved to <i>/usr/lib/openafs/vlserver.BAK</i>.</p>

<pre>   % bos install -server fs3.example.com \
                 -file /afs/example.com/rs_aix42/usr/lib/openafs/vlserver
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine named by the <b>-server</b> argument, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p>
<p>The <b>bos install</b> command cannot be run against servers which are in restricted mode.</p> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>UserList</b>(5), <b>bos</b>(8), <b>bos_getdate</b>(8), <b>bos_getrestart</b>(8), <b>bos_restart</b>(8), <b>bos_setrestart</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
