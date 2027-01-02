---
title: "slmbuild(1)"
name: "slmbuild"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slmbuild/"
description: "slmbuild – generate language model from idngram file"
---

<p>slmbuild – generate language model from idngram file</p> <h2>SYNOPSIS</h2>
<pre><code>slmbuild [option]... idngram_file...</code></pre><h2>DESCRIPTION</h2>
<p><b>slmbuild</b> generates a back-off smoothing language model from a given idngram file. Generally, the <i>idngram_file</i> is created by <b>ids2ngram</b>.</p> <h2>OPTIONS All the following options are mandatory.</h2>
<dl> 
<dt><b>-n</b>,<b>--NMax</b> <i>N</i></dt> 
<dd>1 for unigram, 2 for bigram, 3 for trigram. Any number not in the range of 1..3 is not valid.</dd> 
<dt><b>-o</b>, <b>--out</b> <i>output-file</i></dt> 
<dd>Specify the output xfilei name.</dd> 
<dt><b>-l</b>, <b>--log</b></dt> 
<dd>using <i>-log(pr)</i>, use <i>pr</i> directly by default.</dd> 
<dt><b>-w</b>, <b>--wordcount</b> <i>N</i></dt> 
<dd>Lexican size, number of different words.</dd> 
<dt><b>-b</b>, <b>--brk</b> <i>id</i>...</dt> 
<dd>Set the ids which should be treated as breaker.</dd> 
<dt><b>-e</b>, <b>--e</b> <i>id</i>...</dt> 
<dd>Set the ids which should not be put into LM.</dd> 
<dt><b>-c</b>, <b>--cut</b> <i>c</i>...</dt> 
<dd>k-grams whose freq &lt;= c[k] are dropped.</dd> 
<dt><b>-d</b>, <b>--discount</b> <i>method</i>, <i>param</i>...</dt> 
<dd>The k-th <b>-d</b> parm specifies the discount method <p>For k-gram, possibble values for method/param are:</p>  <pre>      B&lt;GT&gt;,I&lt;R&gt;,I&lt;dis&gt;  : B&lt;GT&gt; discount for r E&lt;lt&gt;= I&lt;R&gt;, r is the freq of a ngram.
                  Linear discount for those r E&lt;gt&gt; I&lt;R&gt;, i.e. r'=r*dis
                  0 E&lt;lt&gt;E&lt;lt&gt; dis E&lt;lt&gt; 1.0, for example 0.999 
      B&lt;ABS&gt;,[I&lt;dis&gt;] : Absolute discount r'=r-I&lt;dis&gt;. And I&lt;dis&gt; is optional
                  0 E&lt;lt&gt;E&lt;lt&gt; I&lt;dis&gt; E&lt;lt&gt; cut[k]+1.0, normally I&lt;dis&gt; E&lt;lt&gt; 1.0.
      LIN,[I&lt;dis&gt;] : Linear discount r'=r*dis. And dis is optional
                  0 E&lt;lt&gt; dis E&lt;lt&gt; 1.0
    </pre> </dd>
</dl> <h2>NOTE</h2>
<p><b>-n</b> must be given before <b>-c</b> <b>-b</b>. And <b>-c</b> must give right number of cut-off, also <b>-d</b>s must appear exactly N times specifying the discounts for 1-gram, 2-gram..., respectively.</p>
<p>BREAKER-IDs could be SentenceTokens or ParagraphTokens. Conceptually, these ids have no meaning when they appeared in the middle of n-gram.</p>
<p>EXCLUDE-IDs could be ambiguious-ids. Conceptually, n-grams which contain those ids are meaningless.</p>
<p>We can not erase ngrams according to BREAKER-IDS and EXCLUDE-IDs directly from IDNGRAM file, because some low-level information is still useful in it.</p> <h2>EXAMPLE</h2>
<p>Following example read 'all.id3gram' and write trigram model 'all.slm'.</p>
<p>At 1-gram level, use Good-Turing discount with cut-off 0, i&lt;R&gt;=8, <i>dis</i>=0.9995. At 2-gram level, use Absolute discount with cut-off 3, dis auto-calc. At 3-gram level, use Absolute discount with cut-off 2, dis auto-calc. Word id 10,11,12 are breakers (sentence/para/paper breaker, etc). Exclude-ID is 9. Lexicon contains 200000 words. The result languagme model uses -log(pr).</p>
<p><b>slmbuild -l -n 3 -o all.slm -w 200000 -c 0,3,2 -d GT,8,0.9995 -d ABS -d ABS -b 10,11,12 -e 9 all.id3gram</b></p> <h2>AUTHOR</h2>
<p>Originally written by Phill.Zhang &lt;phill.zhang@sun.com&gt;. Currently maintained by Kov.Chai &lt;tchaikov@gmail.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b>ids2ngram</b>(1), <b>slmprune</b>(1).</p>
