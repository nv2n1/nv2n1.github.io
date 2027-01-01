---
title: "Catmandu::Importer::DKVP(3)"
name: "catmandu-importer-dkvp"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-dkvp/"
description: "Catmandu::Importer::DKVP – Delimited key-value pairs importer"
---

<p>Catmandu::Importer::DKVP – Delimited key-value pairs importer</p> <h2>DESCRIPTION</h2>
<p>This package imports text files containing delimited key-value pairs.</p>

<pre>    a=pan,b=pan,i=1,x=0.3467901443380824,y=0.7268028627434533
    a=eks,b=pan,i=2,x=0.7586799647899636,y=0.5221511083334797
    a=wye,b=wye,i=3,x=0.20460330576630303,y=0.33831852551664776
</pre> <h2>CONFIGURATION</h2>
<dl> 
<dt>sep_char</dt> 
<dd>The character that separates fields. Default is &quot;,&quot;.</dd> 
<dt>pair_sep_char</dt> 
<dd>The character that separates key-value pairs. Default is &quot;=&quot;.</dd>
</dl> <h2>METHODS</h2>
<p>Every Catmandu::Importer is a Catmandu::Iterable. All their methods are inherited.</p> <h2>SEE ALSO</h2>
<p>Miller &lt;http://johnkerl.org/miller/doc/file-formats.html#DKVP:_Key-value_pairs&gt;</p>
