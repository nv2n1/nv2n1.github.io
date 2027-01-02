---
title: "VolserLog(5)"
name: "volserlog"
section: "5"
letter: "v"
url: "/docs/linux/man/5-volserlog/"
description: "VolserLog – Traces Volume Server operations"
---

<p>VolserLog – Traces Volume Server operations</p> <h2>DESCRIPTION</h2>
<p>The <i>VolserLog</i> file records a trace of Volume Server (<b>volserver</b> process) operations on the local machine and describes any error conditions it encounters.</p>
<p>If the VolserLog file does not already exist in the <i>/var/log/openafs</i> directory when the Volume Server starts, the server process creates it and writes initial start-up messages to it.</p>
<p>The file is in ASCII format. Administrators listed in the <i>/etc/openafs/server/UserList</i> file can use the <b>bos getlog</b> command to display its contents. Alternatively, log onto the file server machine and use a text editor or a file display command such as the UNIX <b>cat</b> command. By default, the mode bits on the <i>VolserLog</i> file grant the required &quot;r&quot; (read) permission to all users.</p>
<p>The Volume Server records operations only as it completes them, and so cannot recover from failures by reviewing the file. The log contents are useful for administrative evaluation of process failures and other problems.</p> <h2>SEE ALSO</h2>
<p><b>UserList</b>(5), <b>bos_getlog</b>(8), <b>volserver</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
