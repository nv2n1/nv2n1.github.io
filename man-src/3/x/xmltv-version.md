---
title: "XMLTV::Version(3)"
name: "xmltv-version"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmltv-version/"
description: "XMLTV::Version – Adds a --version argument to XMLTV grabbers"
---

<p>XMLTV::Version – Adds a --version argument to XMLTV grabbers</p> <h2>DESCRIPTION</h2>
<p>Add a --version argument to your program, eg</p>

<pre>  use XMLTV::Version '1.2';
</pre>
<p>If a --version parameter is supplied on the command-line, it will be caught already by the &quot;use&quot; statement, a message will be printed to STDOUT and the program will exit.</p>
<p>It is best to put the use XMLTV::Version statement before other module imports, so that even if they fail --version will still work.</p> <h2>SEE ALSO</h2>
<p>XMLTV::Options</p>
