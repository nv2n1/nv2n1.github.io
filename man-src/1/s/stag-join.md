---
title: "stag-join(1)"
name: "stag-join"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stag-join/"
description: "stag-join – joins two stag files together based around common key"
---

<p>stag-join – joins two stag files together based around common key</p> <h2>SYNOPSIS</h2>
<pre><code>  stag-join  -w xml country/city_id=capital/capital_id countries.xml capitals.xml
  stag-join  -w itext gene/tax_id=species/tax_id genedb.itext speciesdb.itext</code></pre><h2>DESCRIPTION</h2>
<p>Performs a relational-style INNER JOIN between two stag trees; this effectively merges two files together, based on some kind of ID in the file</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>-p|parser FORMAT</dt> 
<dd>FORMAT is one of xml, sxpr or itext, or the name of a perl module <p>xml assumed as default</p> </dd> 
<dt>-w|writer FORMAT</dt> 
<dd>FORMAT is one of xml, sxpr or itext, or the name of a perl module</dd>
</dl> <h2>LIMITATIONS</h2>
<p>currently not event based, so may not be memory efficicent. could be easily rewritten to be event based</p> <h2>SEE ALSO</h2>
<p>Data::Stag</p>
<p>This script is a wrapper for the method</p>

<pre>  Data::Stag-&gt;ijoin()
</pre>
