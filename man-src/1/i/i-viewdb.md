---
title: "i-viewdb(1)"
name: "i-viewdb"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-viewdb/"
description: "i-viewdb – view the information stored in integrit databases"
---

<p>i-viewdb – view the information stored in integrit databases</p> <h2>SYNOPSIS</h2>
<p>i-viewdb [-s] dbname</p><p>dbname is the name of the integrit database for i-viewdb to examine.</p><dl> 
<dt><b>-s</b></dt> 
<dd> <p>Do not show the checksums stored in the database.</p>  </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>integrit</i> system detects intrusion by detecting when trusted files have been altered.</p>
<p><i>integrit</i> records information about files in a database. <i>i-viewdb</i> allows the user to see the information stored in these databases.</p>
<p>The output syntax is the same as that of <i>integrit.</i></p>
 <h2>EXAMPLES</h2><p> i-viewdb integrit-foo.cdb | less</p>
<p>uses the &quot;less&quot; pager to view contents of the integrit database.</p>
<p> <br/> i-viewdb integrit-foo.cdb | awk '{ print $1 &quot; &quot; $8 }'</p>
<p>look at the files and access times in the integrit database.</p>
 <h2>AUTHOR</h2>
<p>Ed L Cashin &lt;ecashin@users.sourceforge.net&gt;</p>
<p>See the integrit web site for up to date releases and information at</p>
<p> <br/> http://integrit.sourceforge.net/</p>
 <h2>SEE ALSO</h2>
<p><i>Integrit File Verification System Manual</i> (info), <a href="/docs/linux/man/2-lstat/">lstat</a>(2)</p>
