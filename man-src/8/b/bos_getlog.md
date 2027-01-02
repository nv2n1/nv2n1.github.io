---
title: "bos_getlog(8)"
name: "bos_getlog"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_getlog/"
description: "bos_getlog – Prints a server process's log file"
---

<p>bos_getlog – Prints a server process's log file</p> <h2>SYNOPSIS</h2>
<p>bos getlog -server &lt;machine name&gt; -file &lt;log file to examine&gt; [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos getl -s &lt;machine name&gt; -f &lt;log file to examine&gt; [-c &lt;cell name&gt;] [-n] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>bos getlog</b> command displays on the standard output stream the specified log file from the machine named by the <b>-server</b> argument. The BOS Server fetches the log file from the <i>/var/log/openafs</i> directory unless an alternate pathname is provided as part of the <b>-file</b> argument.</p> <h2>CAUTIONS</h2>
<p>Log files can grow quite large, especially for the database server processes. To keep them to a manageable size, periodically either use the UNIX <b>rm</b> command to truncate each log file, or use the <b>bos restart</b> command to restart each process.</p>
<p>It can take up to five minutes after the file is removed or process restarted for the space occupied by a log file to become available.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine from which to retrieve the log file. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8).</dd> 
<dt><b>-file</b> &lt;<i>log file to examine</i>&gt;</dt> 
<dd>Names the log file to display. If a filename only is provided, the BOS Server fetches the log file from the <i>/var/log/openafs</i> directory; the standard values are:</dd>
</dl> <dl> 
<dt><i>AuthLog</i></dt> 
<dd>The Authentication Server (<b>kaserver</b>) log file.</dd> 
<dt><i>BackupLog</i></dt> 
<dd>The Backup Server (<b>buserver</b>) log file.</dd> 
<dt><i>BosLog</i></dt> 
<dd>The BOS Server (<b>bosserver</b>) log file.</dd> 
<dt><i>FileLog</i></dt> 
<dd>The File Server (<b>fileserver</b>) log file.</dd> 
<dt><i>PtLog</i></dt> 
<dd>The Protection Server (<b>ptserver</b>) log file.</dd> 
<dt><i>SalvageLog</i></dt> 
<dd>The Salvager (<b>salvager</b>) log file.</dd> 
<dt><i>VLLog</i></dt> 
<dd>The Volume Location (VL) Server (<b>vlserver</b>) log file.</dd> 
<dt><i>VolserLog</i></dt> 
<dd>The Volume Server (<b>volserver</b>) log file.</dd>
</dl> <p>If a pathname and filename are provided, the log file is retrieved from the indicated directory. Partial pathnames are interpreted relative to the <i>/var/log/openafs</i> directory.</p> <dl> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output is preceded by the line</p>

<pre>   Fetching log file '&lt;filename&gt;'...
</pre>
<p>The remainder of the output depends on the particular log file.</p> <h2>EXAMPLES</h2>
<p>The following example displays the FileLog file from the machine &quot;fs3.example.com&quot;:</p>

<pre>   % bos getlog -server fs3.example.com -file FileLog
   Fetching log file 'FileLog'...
   Sun Nov 8 04:00:34 1998 File server starting
   Sun Nov 8 04:00:39 1998 Partition /vicepa:  attached 21 volumes;
                           0 volumes not attached
   Sun Nov 8 04:00:40 1998 File Server started Sun Nov 8 04:00:40
                           1998
   Mon Nov 9 21:45:06 1998 CB: RCallBack (zero fid probe in host.c)
                           failed for host 28cf37c0.22811
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine named by the <b>-server</b> argument, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p>
<p>When a server is in restricted mode, <b>bos getlog</b> <b>-file</b> may only specify files from the logs directory.</p> <h2>SEE ALSO</h2>
<p><b>bos</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
