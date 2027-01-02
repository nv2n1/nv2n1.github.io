---
title: "getwordfreq(1)"
name: "getwordfreq"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getwordfreq/"
description: "getwordfreq – print word freq information from language model"
---

<p>getwordfreq – print word freq information from language model</p> <h2>SYNOPSIS</h2>
<pre><code>getwordfreq [option]... -m slm-file -l lexicon</code></pre><h2>DESCRIPTION</h2>
<p><b>getwordfreq</b> prints out the word string and its freq of all words in a language model.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b> <i>corpus-size</i> Specify the training corpus's size. The default <i>corpus-size</i> is 300000000 if not given.</dt> 
 
<dt><b>-v</b></dt> 
<dd>Be verbose, output other information after word and freq for each line.</dd> 
<dt><b>-e</b></dt> 
<dd>Give format for ervin.</dd> 
<dt><b>-m</b> <i>slm-file</i></dt> 
<dd>Specify language model file.</dd> 
<dt><b>-l</b> <i>lexicon</i></dt> 
<dd>Specify the lexicon file. A default lexicon could be found at <i>/usr/share/sunpinyin-slm/dict.utf8</i>.</dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Phill.Zhang &lt;phill.zhang@sun.com&gt;. Currently maintained by Kov.Chai &lt;tchaikov@gmail.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b>slmthread</b>(1).</p>
