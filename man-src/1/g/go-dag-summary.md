---
title: "go-dag-summary(1)"
name: "go-dag-summary"
section: "1"
letter: "g"
url: "/docs/linux/man/1-go-dag-summary/"
description: "go-dag-summary – summarises an ontology"
---

<p>go-dag-summary – summarises an ontology</p> <h2>SYNOPSIS</h2>
<pre><code>  go-dag-summary ontology/gene_ontology.obo</code></pre><h2>DESCRIPTION</h2>
<p>Summarises an ontology</p> <h2>ARGUMENTS</h2>
<p><i>-e ERRFILE</i></p>
<p>writes parse errors in XML - defaults to STDERR (there should be no parse errors in well formed files)</p>
<p><i>-p FORMAT</i></p>
<p>determines which parser to use; if left unspecified, will make a guess based on file suffix. See below for formats</p> <h3>-use_cache</h3>
<p>If this switch is specified, then caching mode is turned on.</p>
<p>With caching mode, the first time you parse a file, then an additional file will be exported in a special format that is fast to parse. This file will have the same filename as the original file, except it will have the &quot;.cache&quot; suffix.</p>
<p>The next time you parse the file, this program will automatically check for the existence of the &quot;.cache&quot; file. If it exists, and is more recent than the file you specified, this is parsed instead. If it does not exist, it is rebuilt.</p> <h2>OUTPUT</h2>
<p>One row per ontology</p>
<p>Each row has the following columns</p>
<dl> 
<dt>input filename</dt> 
 
<dt>total no of terms</dt> 
 
<dt>total no of relationships</dt> 
 
<dt>total no of paths</dt> 
 
<dt>avg no of paths per term (p/t)</dt> 
 
<dt>maximum no of paths for any term</dt> 
 
<dt>ID of term with maximum no of paths</dt> 
<dd>NOTE: obsolete terms are not included</dd>
</dl> <h3>DOCUMENTATION</h3>
<p>&lt;http://www.godatabase.org/dev&gt;</p> <h3>SEE ALSO</h3>
<p>&lt;http://www.fruitfly.org/~cjm/obol/doc/go-complexity.html&gt;</p>
