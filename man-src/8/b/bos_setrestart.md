---
title: "bos_setrestart(8)"
name: "bos_setrestart"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_setrestart/"
description: "bos_setrestart – Sets when the BOS Server restarts processes"
---

<p>bos_setrestart – Sets when the BOS Server restarts processes</p> <h2>SYNOPSIS</h2>
<p>bos setrestart -server &lt;machine name&gt; -time &lt;time to restart server&gt; [-general] [-newbinary] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos setr -s &lt;machine name&gt; -t &lt;time to restart server&gt; [-g] [-ne] [-c &lt;cell name&gt;] [-no] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>bos setrestart</b> command records in the <i>/etc/openafs/BosConfig</i> file the times at which the BOS Server running on the server machine named by the <b>-server</b> argument performs two types of restarts:</p>
<ul> <li>A <i>general restart</i>. The BOS Server will restart itself, and then any AFS process marked with the &quot;Run&quot; status flag in the <i>BosConfig</i> file (equivalent in effect to issuing the <b>bos restart</b> command with the <b>-bosserver</b> flag) at this time each week. By default, in a new bos installation, general restarts are disabled.</li> <li>A <i>binary restart</i>. By default, once per day the BOS Server restarts any currently running process for which the timestamp on the binary file in the <i>/usr/lib/openafs</i> directory is later than the time the process last started or restarted. The default is 5:00 a.m. each day.</li>
</ul> <h2>CAUTIONS</h2>
<p>Restarting a process makes it unavailable for a period of time. The <b>fs</b> process has potentially the longest outage, depending on how many volumes the file server machine houses (the File Server and Volume Server reattach each volume when they restart). The default settings are designed to coincide with periods of low usage, so that the restarts disturb the smallest possible number of users.</p>
<p>If the setting specified with the <b>-time</b> argument is within one hour of the current time, the BOS Server does not restart any processes until the next applicable opportunity (the next day for binary restarts, or the next week for general restarts).</p>
<p>The command changes only one type of restart setting at a time; issue the command twice to change both settings.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine on which to set a new restart time. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8).</dd> 
<dt><b>-time</b> &lt;<i>time to restart server</i>&gt;</dt> 
<dd>Specifies the restart time. By convention the general restart is defined as weekly (specifies both a day and a time), and the binary restart is defined as daily (specifies only a time). However, it is acceptable to define a daily general restart or weekly binary restart. <p>There are four acceptable values for either type of restart setting:</p> </dd>
</dl> <ul> <li>The string &quot;never&quot;, which directs the BOS Server never to perform the indicated type of restart.</li> <li>The string &quot;now&quot;, which directs the BOS Server to perform the restart immediately and never again.</li> <li>A time of day (the conventional type of value for the binary restart time). Separate the hours and minutes with a colon (<i>hh:MM</i>), an use either 24-hour format, or a value in the range from &quot;1:00&quot; through &quot;12:59&quot; with the addition of &quot;am&quot; or &quot;pm&quot;. For example, both &quot;14:30&quot; and &quot;2:30 pm&quot; indicate 2:30 in the afternoon. Surround this parameter with double quotes (&quot;&quot;) if it contains a space.</li> <li>A day of the week and time of day, separated by a space and surrounded with double quotes (&quot;&quot;). This is the conventional type of value for the general restart. For the day, provide either the whole name or the first three letters, all in lowercase letters (&quot;sunday&quot; or &quot;sun&quot;, &quot;thursday&quot; or &quot;thu&quot;, and so on). For the time, use the same format as when specifying the time alone.</li>
</ul> <p>If desired, precede a time or day and time definition with the string &quot;every&quot; or &quot;at&quot;. These words do not change the meaning, but possibly make the output of the <b>bos getrestart</b> command easier to understand.</p> <dl> 
<dt><b>-general</b></dt> 
<dd>Sets the general restart time.</dd> 
<dt><b>-newbinary</b></dt> 
<dd>Sets the binary restart time.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command sets the general restart time on the machine &quot;fs4.example.com&quot; to Saturday at 3:30 am.</p>

<pre>   % bos setrestart -server fs4.example.com -time &quot;sat 3:30&quot; -general
</pre>
<p>The following command sets the binary restart time on the machine &quot;fs6.example.com&quot; to 11:45 pm.</p>

<pre>   % bos setrestart -server fs6.example.com -time 23:45 -newbinary
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine named by the <b>-server</b> argument, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>UserList</b>(5), <b>bos</b>(8), <b>bos_getrestart</b>(8), <b>bos_restart</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
