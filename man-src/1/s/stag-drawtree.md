---
title: "stag-drawtree(1)"
name: "stag-drawtree"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stag-drawtree/"
description: "stag-drawtree – draws a stag file (xml, itext, sxpr) as a PNG diagram"
---

<p>stag-drawtree – draws a stag file (xml, itext, sxpr) as a PNG diagram</p> <h2>SYNOPSIS</h2>
<pre><code>  stag-drawtree -o my.png myfile.xml
  stag-drawtree -p My::MyFormatParser -o my.png myfile.myfmt</code></pre><h2>DESCRIPTION</h2>
<p>requires GD library and GD perl module</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>-p|parser FORMAT</dt> 
<dd>FORMAT is one of xml, sxpr or itext, or the name of a perl module <p>xml assumed as default</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Data::Stag</p>
