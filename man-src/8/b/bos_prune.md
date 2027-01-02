---
title: "bos_prune(8)"
name: "bos_prune"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_prune/"
description: "bos_prune – Removes obsolete files from /usr/lib/openafs and /var/log/openafs"
---

<p>bos_prune – Removes obsolete files from /usr/lib/openafs and /var/log/openafs</p> <h2>SYNOPSIS</h2>
<p>bos prune -server &lt;machine name&gt; [-bak] [-old] [-core] [-all] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos p -s &lt;machine name&gt; [-b] [-o] [-co] [-a] [-ce &lt;cell name&gt;] [-n] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>bos prune</b> command removes files from the local disk of the server machine named by the <b>-server</b> argument, as specified by one or more of the following flags provided on the command line:</p>
<ul> <li>The <b>-bak</b> flag removes all files from the <i>/usr/lib/openafs</i> directory that have a &quot;.BAK&quot; extension.</li> <li>The <b>-old</b> flag removes all files from the <i>/usr/lib/openafs</i> directory that have a &quot;.OLD&quot; extension.</li> <li>The <b>-core</b> flag removes all files from the <i>/var/log/openafs</i> directory that have a &quot;core.&quot; prefix.</li> <li>The <b>-all</b> flag removes all three types of files at once.</li>
</ul>
<p>(If none of these flags are included, the command appears to succeed, but removes no files at all.)</p>
<p>To display the timestamp on the current, &quot;.BAK&quot;, and &quot;.OLD&quot; versions of one or more files, use the <b>bos getdate</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine from which to remove files. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8).</dd> 
<dt><b>-bak</b></dt> 
<dd>Removes all files from the <i>/usr/lib/openafs</i> directory that have a &quot;.BAK&quot; extension. Do not combine this flag and the <b>-all</b> flag.</dd> 
<dt><b>-old</b></dt> 
<dd>Removes all files from the <i>/usr/lib/openafs</i> directory that have a &quot;.OLD&quot; extension. Do not combine this flag and the <b>-all</b> flag.</dd> 
<dt><b>-core</b></dt> 
<dd>Removes all files from the <i>/var/log/openafs</i> directory that have a &quot;core.&quot; prefix. Do not combine this flag and the <b>-all</b> flag.</dd> 
<dt><b>-all</b></dt> 
<dd>Combines the effect of the <b>-bak</b>, <b>-old</b>, and <b>-core</b> flags. Do not combine this flag with any of those three.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example removes all files from the <i>/usr/lib/openafs</i> directory on the machine &quot;fs3.example.com&quot; that have a &quot;.BAK&quot; or &quot;.OLD&quot; extension.</p>

<pre>   % bos prune -server fs3.example.com -bak -old
</pre>
<p>The following example removes all files from the <i>/usr/lib/openafs</i> directory on the machine &quot;db2.example.com&quot; that have a &quot;.BAK&quot; or &quot;.OLD&quot; extension, and all files from the <i>/var/log/openafs</i> directory that have a &quot;core.&quot; prefix.</p>

<pre>   % bos prune -server db2.example.com -all
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine named by the <b>-server</b> argument, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p>
<p>The <b>bos prune</b> command cannot be run against servers which are in restricted mode.</p> <h2>SEE ALSO</h2>
<p><b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>UserList</b>(5), <b>bos</b>(8), <b>bos_getdate</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
