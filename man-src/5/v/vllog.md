---
title: "VLLog(5)"
name: "vllog"
section: "5"
letter: "v"
url: "/docs/linux/man/5-vllog/"
description: "VLLog – Traces Volume Location Server operations"
---

<p>VLLog – Traces Volume Location Server operations</p> <h2>DESCRIPTION</h2>
<p>The <i>VLLog</i> file records a trace of Volume Location (VL) Server (<b>vlserver</b> process) operations on the local machine and describes any error conditions it encounters.</p>
<p>If the <i>VLLog</i> file does not already exist in the <i>/var/log/openafs</i> directory when the VL Server starts, the server process creates it and writes initial start-up messages to it.</p>
<p>The file is in ASCII format. Administrators listed in the <i>/etc/openafs/server/UserList</i> file can use the <b>bos getlog</b> command to display its contents. Alternatively, log onto the server machine and use a text editor or a file display command such as the UNIX <b>cat</b> command. By default, the mode bits on the <i>VLLog</i> file grant the required &quot;r&quot; (read) permission to all users.</p>
<p>The VL Server records operations only as it completes them, and cannot recover from failures by reviewing the file. The log contents are useful for administrative evaluation of process failures and other problems.</p>
<p>The VL Server can record messages at several levels of detail. By default, it records only very rudimentary messages. The initial level of detail logged by the VL Server can be set by using the <b>-d</b> command line option (possibly multiple times) when it is started.</p>
<p>To increase the level of detail logged by a running VL Server, issue the following command while logged onto the database server machine as the local superuser &quot;root&quot;.</p>

<pre>   # kill -TSTP &lt;vlserver_pid&gt;
</pre>
<p>where &lt;vlserver_pid&gt; is the process ID of the vlserver process, as reported in the output from the standard UNIX <b>ps</b> command. To increase to the second and third levels of detail, repeat the command.</p>
<p>To disable logging, issue the following command.</p>

<pre>   # kill -HUP &lt;vlserver_pid&gt;
</pre>
<p>To decrease the level of logging, first completely disable it and then issue the &quot;kill -TSTP&quot; command as many times as necessary to reach the desired level.</p> <h2>SEE ALSO</h2>
<p><b>UserList</b>(5), <b>bos_getlog</b>(8), <b>vlserver</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
