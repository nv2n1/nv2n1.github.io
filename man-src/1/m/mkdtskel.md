---
title: "mkdtskel(1)"
name: "mkdtskel"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkdtskel/"
description: "mkdtskel – Perl code skeleton generator to process XML files with XML::DT"
---

<p>mkdtskel – Perl code skeleton generator to process XML files with XML::DT</p> <h2>SYNOPSIS</h2>
<pre><code>  mkdtskel [-lines=20000] &lt;xmlfile&gt;
  mkdtskel -dtd &lt;dtdfile&gt;
  mkdtskel -html &lt;htmlfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Use this command to prepare a skeleton file with basic code needed to process your XML file with XML::DT; The command checks the element names and for each one, the attributes. This information is described on the generated file to remember the programmer.</p> <h2>SEE ALSO</h2>
<p><b>XML::DT</b>(1), <b>mkdtdskel</b>(1), <b>mkxmltype</b>(1) and <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Jose Joao Almeida, &lt;jj@di.uminho.pt&gt;</p>
<p>Alberto Manuel Simões, &lt;albie@alfarrabio.di.uminho.pt&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1999-2013 by Projecto Natura</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
