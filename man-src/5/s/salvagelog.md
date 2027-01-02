---
title: "SalvageLog(5)"
name: "salvagelog"
section: "5"
letter: "s"
url: "/docs/linux/man/5-salvagelog/"
description: "SalvageLog – Traces Salvager operations"
---

<p>SalvageLog – Traces Salvager operations</p> <h2>DESCRIPTION</h2>
<p>The <i>SalvageLog</i> file records a trace of Salvager (<b>salvager</b> process) operations on the local machine and describes any error conditions it encounters.</p>
<p>If the <i>SalvageLog</i> file does not already exist in the <i>/var/log/openafs</i> directory when the Salvager starts, the process creates it and writes initial start-up messages to it. If there is an existing file, the Salvager renames is to <i>SalvageLog.old</i>, overwriting the existing <i>SalvageLog.old</i> file if it exists.</p>
<p>When the Salvager is salvaging an entire file server, it creates a separate log file for each partition it starts salvaging. That file will be named <i>SalvageLog.job</i> where <i>job</i> is a job number that will normally (but is not guaranteed to) correspond to the index of the partition being salvaged. Once salvaging of all partitions is complete, the Salvager will accumulate all the partition-specific log files, append them to <i>SalvageLog</i>, and then remove the partition-specific files.</p>
<p>The file is in ASCII format. Administrators listed in the <i>/etc/openafs/server/UserList</i> file can use the <b>bos getlog</b> command to display its contents. Alternatively, log onto the file server machine and use a text editor or a file display command such as the UNIX <b>cat</b> command. By default, the mode bits on the <i>SalvageLog</i> file grant the required &quot;r&quot; (read) permission to all users.</p>
<p>The Salvager records operations only as it completes them, and cannot recover from failures by reviewing the file. The log contents are useful for administrative evaluation of process failures and other problems.</p> <h2>SEE ALSO</h2>
<p><b>UserList</b>(5), <b>bos_getlog</b>(8), <b>salvager</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
