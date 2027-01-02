---
title: "PtLog(5)"
name: "ptlog"
section: "5"
letter: "p"
url: "/docs/linux/man/5-ptlog/"
description: "PtLog – Traces Protection Server operations"
---

<p>PtLog – Traces Protection Server operations</p> <h2>DESCRIPTION</h2>
<p>The <i>PtLog</i> file records a trace of Protection Server (<b>ptserver</b> process) operations on the local machine and describes any error conditions it encounters.</p>
<p>If the <i>PtLog</i> file does not already exist in the <i>/var/log/openafs</i> directory when the Protection Server starts, the server process creates it and writes initial start-up messages to it.</p>
<p>The file is in ASCII format. Administrators listed in the <i>/etc/openafs/server/UserList</i> file can use the <b>bos getlog</b> command to display its contents. Alternatively, log onto the server machine and use a text editor or a file display command such as the UNIX <b>cat</b> command. By default, the mode bits on the <i>PtLog</i> file grant the required &quot;r&quot; (read) permission to all users.</p>
<p>The Protection Server records operations only as it completes them, and cannot recover from failures by reviewing the file. The log contents are useful for administrative evaluation of process failures and other problems.</p>
<p>The Protection Server can record messages at several levels of detail. By default, it records only very rudimentary messages. Specify the Protection Server <b>-d</b> &lt;<i>debug level</i>&gt; command line option to set the initial logging level when the Protection Server is started.</p>
<p>To increase the level of detail logged by a running Protection Server, issue the following command while logged onto the database server machine as the local superuser &quot;root&quot;.</p>

<pre>   # kill -TSTP &lt;ptserver_pid&gt;
</pre>
<p>where &lt;ptserver_pid&gt; is the process ID of the vlserver process, as reported in the output from the standard UNIX <b>ps</b> command. To increase to the second and third levels of detail, repeat the command.</p>
<p>To disable logging, issue the following command.</p>

<pre>   # kill -HUP &lt;ptserver_pid&gt;
</pre>
<p>To decrease the level of logging, first completely disable it and then issue the &quot;kill -TSTP&quot; command as many times as necessary to reach the desired level.</p> <h2>SEE ALSO</h2>
<p><b>UserList</b>(5), <b>bos_getlog</b>(8), <b>ptserver</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
