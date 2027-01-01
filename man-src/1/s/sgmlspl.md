---
title: "sgmlspl(1)"
name: "sgmlspl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sgmlspl/"
description: "sgmlspl – a simple post-processor for onsgmls/nsgmls"
---

<p>sgmlspl – a simple post-processor for onsgmls/nsgmls</p> <h2>SYNOPSIS</h2>
<pre><code>sgmlspl spec file</code></pre><h2>DESCRIPTION</h2>
<p>sgmlspl is a sample application to convert SGML documents to other formats by providing a specification file detailing exactly how to handle each element, external data entity, subdocument entity, CDATA string, record end, SDATA string, and processing instruction.</p>
<p>To use sgmlspl, prepare a specification file containing regular perl5 code. If the SGML document were named doc.sgml, the sgmlspl specification file were named, spec.pl, and the name of the new file were doc.latex, then use the following command in a Unix shell to convert the SGML document:</p>
<p>onsgmls doc.sgml | sgmlspl spec.pl &gt; doc.latex</p>
<p>sgmlspl will pass any additional arguments on to the specification file, which can then process them in the regular perl5 fashion.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><b>/usr/share/doc/sgmls-doc/sgmlspl/sgmlspl.html</b></dt> 
<dd>sgmlspl documentation in HTML format</dd> 
<dt><b>/usr/share/doc/sgmls-doc/SGMLSpm/sgmls.html</b></dt> 
<dd>SGMLS documentation in HTML format</dd> 
<dt><b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a></b>(1)</dt> 

</dl> <h2>AUTHOR</h2>
<p>Ardo van Rangelrooij &lt;ardo@debian.org&gt;</p>
