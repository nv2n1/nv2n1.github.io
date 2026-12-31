---

title: "gjots2html(1)"
name: "gjots2html"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gjots2html/"
description: "gjots2html – Convert a gjotsfile to HTML (on stdout)"
---

<p>gjots2html – Convert a gjotsfile to HTML (on <b>stdout</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>gjots2html { -lc ] [ -t title ] [ -i level } [ gjotsfile ]</code></pre><h2>DESCRIPTION</h2>
<p><b>gjots2html</b> converts a gjotsfile into HTML with a table of contents.</p>
<p>Presently up to 8 levels of table of contents subject tree are supported.</p>
<p><b>gjotsfile</b> uses <b><a href="/docs/linux/man/1-m4/">m4</a></b>(1) and <b><a href="/docs/linux/man/1-awk/">awk</a></b>(1)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b></dt> 
<dd>adds <i>&lt;HR&gt;</i> lines after each section.</dd> 
<dt><b>-c</b></dt> 
<dd>adds a link to the TABLE OF CONTENTS after each section.</dd> 
<dt><b>-t</b><i> title</i></dt> 
<dd>adds a title to the page</dd> 
<dt><b>-i</b><i> level</i></dt> 
<dd>Creates the table of contents down to that level of heading. The default is to include all headings.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Bob Hepple &lt;bhepple@freeshell.org&gt;</p>
<p>http://bhepple.freeshell.org/gjots</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002-2011 Robert Hepple <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>gjots</b>(1), <b><a href="/docs/linux/man/1-gjots2docbook/">gjots2docbook</a></b>(1), <b><a href="/docs/linux/man/1-docbook2gjots/">docbook2gjots</a></b>(1), <b>gjots2html.py</b>(1)</p>
