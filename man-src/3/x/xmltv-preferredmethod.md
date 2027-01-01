---
title: "XMLTV::PreferredMethod(3)"
name: "xmltv-preferredmethod"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmltv-preferredmethod/"
description: "XMLTV::PreferredMethod – Adds a preferredmethod argument to XMLTV grabbers"
---

<p>XMLTV::PreferredMethod – Adds a preferredmethod argument to XMLTV grabbers</p> <h2>DESCRIPTION</h2>
<p>Add a --preferredmethod argument to your program, eg</p>

<pre>  use XMLTV::PreferredMethod 'allatonce';
</pre>
<p>If a --preferredmethod parameter is supplied on the command-line, it will be caught already by the &quot;use&quot; statement, the string supplied in the use-line will be printed to STDOUT and the program will exit.</p>
<p>Don't forget to announce the preferredmethod capability as well.</p> <h2>SEE ALSO</h2>
<p>XMLTV::Options, XMLTV::Capabilities.</p>
