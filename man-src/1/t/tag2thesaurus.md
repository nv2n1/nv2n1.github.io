---
title: "tag2thesaurus(1)"
name: "tag2thesaurus"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tag2thesaurus/"
description: "tag2thesaurus – transform a tagdictionary into a thesaurus"
---

<p>tag2thesaurus – transform a tagdictionary into a thesaurus</p> <h2>SYNOPSIS</h2>
<pre><code> tag2thesaurus baselang tagdictionary</code></pre><h2>DESCRIPTION</h2>
<p>tag2thesaurus converts tag-format in thesaurus-format</p>
<p>Input file should follow the following tag-format</p>

<pre> lang1  t11
 lang2  t12
 rel ...
 lang1  t21
 lang2  t22
 rel ...
</pre>
<p>&quot;tag2thesaurus lang2 file&quot; output looks like:</p>

<pre> %baselang lang2
 t12
 lang1  t11
 rel ...
 t22
 lang1  t21
 rel ...
</pre> <h3>Options</h3>
<pre> -fs='::'   field separator (def \n)
 -rs='\n'   record separatos (def &quot;\n\n&quot;)
 -fss='='   fiels separator2 (def \s+)
</pre>
<p>Example: if the file has the following format</p>

<pre> L1=v11 :: L2= v21 :: Ln= vn1 
 L1=v12 :: L2= v22 :: Ln= vn2
</pre>
<p>the command</p>

<pre> tag2thesaurus -rs='\n' -fs='::' -fss='=' L2 file
</pre>
<p>would produce thesaurus :</p>

<pre> %baselang L2
 v21
 L1   v11
 Ln   vn1
 v22
 L1   v12
 Ln   vn2
</pre> <h3>Errors and Warnings</h3>
<p>Each entry must have a term in the baselanguage (otherwise, it is created one named &quot;undef term 1&quot;).</p>
<p>Each entry should have just one term in the baselanguage (the first one will be taken as the term, the other became &quot;SYN-baselang&quot; ).</p> <h2>AUTHOR</h2>
<p>J.Joao Almeida, jj@di.uminho.pt</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
