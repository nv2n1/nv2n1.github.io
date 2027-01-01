---
title: "stag-findsubtree(1)"
name: "stag-findsubtree"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stag-findsubtree/"
description: "stag-findsubtree – finds nodes in a stag file"
---

<p>stag-findsubtree – finds nodes in a stag file</p> <h2>SYNOPSIS</h2>
<pre><code>  stag-findsubtree 'person/name' file.xml</code></pre><h2>DESCRIPTION</h2>
<p>parses in an input file and writes out subnodes</p> <h2>USAGE</h2>
<pre>  stag-findsubtree [-p PARSER] [-w WRITER] NODE FILE
</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt>-p|parser FORMAT</dt> 
<dd>FORMAT is one of xml, sxpr or itext, or the name of a perl module <p>xml assumed as default</p> </dd> 
<dt>-w|writer FORMAT</dt> 
<dd>FORMAT is one of xml, sxpr or itext, or the name of a perl module</dd> 
<dt>NODE</dt> 
<dd>the name of the node/element</dd>
</dl> <h2>LIMITATIONS</h2>
<p>not event based</p> <h2>SEE ALSO</h2>
<p>Data::Stag</p>
