---

title: "gjots2docbook(1)"
name: "gjots2docbook"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gjots2docbook/"
description: "gjots2docbook – Convert a gjotsfile to DOCBOOK (on stdout)"
---

<p>gjots2docbook – Convert a gjotsfile to DOCBOOK (on <b>stdout</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>gjots2docbook -a|-b [ -e ] [ -P ] [ -p ] [ gjotsfile ]</code></pre><h2>DESCRIPTION</h2>
<p><b>gjots2docbook</b> converts a gjotsfile into DOCBOOK XML.</p>
<p><b>gjots2docbook</b> uses <b><a href="/docs/linux/man/1-awk/">awk</a></b>(1) to perform the conversion.</p>
<p><b>gjots2docbook</b> does not create them so the first element in the file should contain any &lt;bookinfo&gt; or &lt;artheader&gt; element. Similarly, &lt;bibliographic&gt; elements are not created. In fact the output is very simplistic with item titles in the <b>gjotsfile</b> being converted to chapter or section headings in DOCBOOK. There is no reason why your gjotsfile should not contain valid DOCBOOK XML - and that is why the -e and -p options are provided.</p>
<p>If the file does not start with &lt;?xml ...&gt; then appropriate lines will be added as follows:</p>
 <pre>&lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
&lt;!DOCTYPE doc_type PUBLIC &quot;-//OASIS//DTD DocBook XML V4.1.2//EN&quot;&gt;</pre> <p>If properly installed, the docbook utilities can then be used to create HTML, man, ps, pdf etc files eg:</p>
 <pre>gjots2docbook -b ~/.gjotsfile &gt;gjotsfile.xml
docbook2pdf gjotsfile.xml</pre> <p>It may be necessary to fine-tune the docbook formatting to access all features.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>makes a DOCBOOK article</dd> 
<dt><b>-b</b></dt> 
<dd>makes a DOCBOOK book</dd> 
<dt><b>-e</b></dt> 
<dd>don't encode special characters eg &lt; -&gt; &amp;lt;</dd> 
<dt><b>-p</b></dt> 
<dd>don't change blank lines to &lt;/para&gt;&lt;para&gt; markers</dd> 
<dt><b>-P</b></dt> 
<dd>first section is a preface rather than a chapter (book only)</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Bob Hepple &lt;bhepple@freeshell.org&gt;</p>
<p>http://bhepple.freeshell.org/gjots</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002 Robert Hepple <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>gjots</b>(1), <b><a href="/docs/linux/man/1-gjots2html/">gjots2html</a></b>(1), <b><a href="/docs/linux/man/1-docbook2gjots/">docbook2gjots</a></b>(1)</p>
