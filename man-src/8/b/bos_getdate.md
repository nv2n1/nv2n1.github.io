---
title: "bos_getdate(8)"
name: "bos_getdate"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_getdate/"
description: "bos_getdate – Displays the time stamps on an AFS binary file"
---

<p>bos_getdate – Displays the time stamps on an AFS binary file</p> <h2>SYNOPSIS</h2>
<p>bos getdate -server &lt;machine name&gt; -file &lt;files to check&gt;+ [-dir &lt;destination dir&gt;] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos getd -s &lt;machine name&gt; -f &lt;files to check&gt;+ [-d &lt;destination dir&gt;] [-c &lt;cell name&gt;] [-n] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>bos getdate</b> command displays the time stamps on the current version,&quot; .BAK&quot; version (if any) and &quot;.OLD&quot; version (if any) of each binary file named by the <b>-file</b> argument. (The BOS Server automatically creates &quot;.BAK&quot; and &quot;.OLD&quot; versions when new binaries are installed with the <b>bos install</b> command.) The files must reside in the <i>/usr/lib/openafs</i> directory on the server machine named by the <b>-server</b> argument unless the <b>-dir</b> argument indicates an alternate directory.</p>
<p>To revert to the &quot;.BAK&quot; version of a binary, use the <b>bos uninstall</b> command. To remove obsolete binary files from the <i>/usr/lib/openafs</i> directory, use the <b>bos prune</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine from which to list binary files. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8). <p>All server machines of the same AFS system type show the same timestamps if the binaries were installed properly on the binary distribution machine for this machine's system type, and if all other machines of that type are running the appropriate &quot;upclientbin&quot; process.</p> </dd> 
<dt><b>-file</b> &lt;<i>files to check</i>&gt;+</dt> 
<dd>Names each binary file to list.</dd> 
<dt><b>-dir</b> &lt;<i>destination dir</i>&gt;</dt> 
<dd>Specifies the complete pathname of the local disk directory containing each file named by the <b>-file</b> argument. It is necessary only if the files are not in the <i>/usr/lib/openafs</i> directory.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>For each file specified with the -file argument, the output displays the time stamp on the current (unmarked), &quot;.BAK&quot;, and &quot;.OLD&quot; version. The output explicitly reports that a version does not exist, rather than simply omitting it.</p> <h2>EXAMPLES</h2>
<p>The following command examines the time stamps on the files with basename &quot;kaserver&quot; on the machine &quot;fs2.example.com&quot;:</p>

<pre>   % bos getdate -server fs2.example.com -file kaserver
   File /usr/lib/openafs/kaserver dated Mon Jan 4 10:00:36 1999.
   .BAK file dated Wed Dec 9 18:55:04 1998, no .OLD file.
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>bos</b>(8), <b>bos_install</b>(8), <b>bos_prune</b>(8), <b>bos_uninstall</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
