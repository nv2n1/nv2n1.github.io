---
title: "bos_getrestart(8)"
name: "bos_getrestart"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_getrestart/"
description: "bos_getrestart – Displays the automatic restart times for server processes"
---

<p>bos_getrestart – Displays the automatic restart times for server processes</p> <h2>SYNOPSIS</h2>
<p>bos getrestart -server &lt;machine name&gt; [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos getr -s &lt;machine name&gt; [-c &lt;cell name&gt;] [-n] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The bos getrestart command displays two restart times from the <i>/etc/openafs/BosConfig</i> file on the server machine named by the <b>-server</b> argument:</p>
<ul> <li>The <i>general restart</i> time at which the BOS Server process automatically restarts itself and all processes marked with status &quot;Run&quot; in the <i>BosConfig</i> file. The default is Sunday at 4:00 a.m.</li> <li>The <i>binary restart</i> time at which the BOS Server automatically restarts any process for which the time stamp on the binary file in the <i>/usr/lib/openafs</i> directory is later than the last restart time for the process. The default is 5:00 a.m. Use the <b>bos getdate</b> command to list a binary file's timestamp, and the <b>-long</b> flag to the <b>bos status</b> command to display a process's most recent restart time.</li>
</ul>
<p>Use the <b>bos setrestart</b> command to set the restart times.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine for which to display the restart times. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output consists of two lines:</p>

<pre>   Server &lt;machine_name&gt; restarts at &lt;time&gt;
   Server &lt;machine_name&gt; restarts for new binaries at &lt;time&gt;
</pre>
<p>Possible values for &lt;time&gt; include:</p>
<ul> <li>&quot;never&quot;, indicating that the BOS Server never performs that type of restart.</li> <li>&quot;now&quot;, indicating that the BOS Server performs that type of restart only each time it restarts.</li> <li>A specified day and time, indicating that the BOS Server performs that type of restart once per week. Example: &quot;sun 4:00 am&quot;.</li> <li>A specified time, indicating that the BOS Server performs that type of restart once per day. Examples: &quot;11:00 pm&quot;, &quot;3:00 am&quot;.</li>
</ul> <h2>EXAMPLES</h2>
<p>The following example displays the restart times for the machine &quot;db2.example.com&quot;:</p>

<pre>   % bos getrestart db2.example.com
   Server db2.example.com restarts at sun 4:00 am
   Server db2.example.com restarts for new binaries at 2:15 am
</pre>
<p>In the following example, the issuer abbreviates the machine name &quot;fs1.example.com&quot; to &quot;fs1&quot;, relying on the cell's name server to resolve the name. The output echoes the abbreviated form.</p>

<pre>   % bos getrestart fs1
   Server fs1 restarts at sat 5:00 am
   Server fs1 restarts for new binaries at 11:30 pm
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>bos</b>(8), <b>bos_getdate</b>(8), <b>bos_setrestart</b>(8), <b>bos_status</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
