---

title: "docbook2gjots(1)"
name: "docbook2gjots"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docbook2gjots/"
description: "docbook2gjots – Convert a DOCBOOK file to gjots format (on stdout)"
---

<p>docbook2gjots – Convert a DOCBOOK file to gjots format (on <b>stdout</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>docbook2gjots [ DOCBOOK-file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>docbook2gjots</b> converts a DOCBOOK XML file into gjots format.</p>
<p><b>docbook2gjots</b> uses <b><a href="/docs/linux/man/1-gawk/">gawk</a></b>(1) to perform the conversion.</p>
<p><b>&lt;preface&gt;</b>, <b>&lt;chapter&gt;</b>, <b>&lt;section&gt;</b>, <b>&lt;sect1&gt;</b>, <b>&lt;sect2&gt;</b>, <b>&lt;sect3&gt;</b> and <b>&lt;sect4&gt;</b> tags are used to define <b>NewEntry</b> and <b>NewFolder</b> boundaries. They should definitely have <b>&lt;title&gt;</b> tags.</p>
<p>This is a quick and dirty hack using <b><a href="/docs/linux/man/1-gawk/">gawk</a></b>(1) and does no formal checking of XML or SGML syntax nor does it validate against the DOCBOOK DTD. Consequently, if the syntax of the file is broken the conversion will probably fail.</p>
<p>It is intended that a round-trip can be made so that <b>gjots</b>(1) can be used as a tool at all stages of DOCBOOK production - mainly as an outline processor to help the author organise and order the work. A document may well start its life in <b>gjots</b>(1) as the initial thoughts are marshalled. As the document forms up, it can be converted to DOCBOOK with the following command which automatically adds tags such as <b>&lt;?xml...&gt;</b>, <b>&lt;para&gt;</b> etc:</p>
 <pre>gjots2docbook -b file.gjots &gt;file.xml
docbook2pdf file.xml</pre> <p>Or, starting with an existing DOCBOOK file:</p>
 <pre>docbook2gjots file.xml &gt;file.gjots</pre> <p>In the latter case, the document will already have a lot of DOCBOOK tags so to convert back to docbook, add the -e and -p options:</p>
 <pre>gjots2docbook -b -p -e file.gjots &gt;file.xml
docbook2pdf file.xml</pre> <h2>AUTHOR</h2>
<p>Written by Bob Hepple &lt;bhepple@freeshell.org&gt;</p>
<p>http://bhepple.freeshell.org/gjots</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002 Robert Hepple <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>gjots</b>(1), <b><a href="/docs/linux/man/1-gjots2html/">gjots2html</a></b>(1), <b><a href="/docs/linux/man/1-gjots2docbook/">gjots2docbook</a></b>(1)</p>
