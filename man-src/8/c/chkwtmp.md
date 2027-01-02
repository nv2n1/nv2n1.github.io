---
title: "chkwtmp(8)"
name: "chkwtmp"
section: "8"
letter: "c"
url: "/docs/linux/man/8-chkwtmp/"
description: "chkwtmp – check wtmp file deleted entries"
---

<p>chkwtmp – check wtmp file deleted entries</p>
 <h2>SYNOPSIS</h2>
<pre><code>chkwtmp looks for data deleted from wtmp</code></pre><h2>DESCRIPTION</h2>
<p><b>chkwtmp</b> examines the file <i>/var/log/wtmp</i> for entries which have been overwritten (containing only null-bytes). If such entries are found the program displays the timestamps of the entries before and after the deleted entry, providing an idea of when the entry was deleted.</p>
<p><b>chkwtmp</b> needs to be able to read <i>/var/log/wtmp</i>. Normally this file is world-readable so no special privileges are required.</p>
 <h2>FILES</h2>
<dl> 
<dt><i>/var/log/wtmp</i></dt> 
<dd>database of logins and logouts.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>wtmp</b>(4), <b><a href="/docs/linux/man/1-who/">who</a></b>(1)</p>
 <h2>LIMITATIONS</h2>
<p>An entry is recognized as overwritten if the time-information has been overwritten with null-bytes.</p>
<p>This program was originally designed to run on SunOS 4.x systems. On other systems the output is undefined.</p>
