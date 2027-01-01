---
title: "update-patterndb(1)"
name: "update-patterndb"
section: "1"
letter: "u"
url: "/docs/linux/man/1-update-patterndb/"
description: "update-patterndb – Merge patterndb files into a single database."
---

<p>update-patterndb – Merge patterndb files into a single database.</p> <h2>SYNOPSIS</h2>
<pre><code>update-patterndb</code></pre><h2>DESCRIPTION</h2>
<p>This program can be used to merge the various patterndb files under <i>/etc/syslog-ng/patterndb.d</i> into a system-wide patterndb file, <i>/var/lib/syslog-ng/patterndb.xml</i>.</p>
<p>It is a thin wrapper around <b><a href="/docs/linux/man/1-pdbtool/">pdbtool</a></b>(1)'s merge command.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pdbtool/">pdbtool</a></b>(1)</p>
<p>For the full documentation of <b>syslog-ng</b>, see <b>The syslog-ng</b> <b>Administrator Guide</b>, available from</p>
<dl> 
 
<dd><b>http://www.balabit.com/support/documentation/</b></dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Gergely Nagy &lt;algernon@madhouse-project.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011 Gergely Nagy &lt;algernon@madhouse-project.org&gt;. Published under the GNU General Public License version 3, or at your opinion, any later version as published by the FSF.</p>
