---
title: "testdbfawk(1)"
name: "testdbfawk"
section: "1"
letter: "t"
url: "/docs/linux/man/1-testdbfawk/"
description: "testdbfawk – scan dbfawk files for matching dbf file for map rendering in xastir"
---

<p>testdbfawk – scan dbfawk files for matching dbf file for map rendering in xastir</p>
 <h2>SYNOPSIS</h2>
<pre><code>testdbfawk [-f file.awk| -D dir] -d file.dbf</code></pre><h2>DESCRIPTION</h2>
<p>Scan dbfawk files for matching dbf file for map rendering in xastir <br/>
</p>
<p><b>--help</b> prints command line usage <br/> <b>-D</b> for dir containing *.dbfawk files. <br/> <b>-f</b> for file containing awk rules. <br/> <b>-d</b> for dbf file to parse</p> <h2>EXAMPLES</h2>
<p>testdbfawk -D . -d tgr36119lkA.dbf 2&gt;&amp;1|less</p>
<p>testdbfawk scans the current directory for dbfawk files with signatures that match tgr36119lkA.dbf's signature. testdbfawk dumps its output to standard error, so in the example standard error is redirected to standard out and piped into &quot;less&quot; for paging.</p>
 <h2>NOTES</h2>
<p>Dbfawk hints and kinks: You have to think like an awk programmer and realize that the order that rules are listed matters, that it's important to use &quot;next&quot; as soon as it makes sense so other rules aren't looked at unnecessarily and, to use &quot;skip&quot; when you want to fix bad dbf data.</p>
 <h2>SEE ALSO</h2>
<p>https://github.com/Xastir/Xastir/wiki/DBFAWK <br/>
</p>
<p><b>APRS[tm]</b> is a Trademark of Bob Bruninga, his home page is at &quot;http://www.aprs.org/aprs.html&quot;</p>
 <h2>COPYING</h2>
<p>Copyright (C) 1999,2000 Frank Giannandrea KC2GJS <br/> Copyright (C) 2000-2026 The Xastir Group</p>
