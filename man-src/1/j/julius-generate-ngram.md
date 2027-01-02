---
title: "julius-generate-ngram(1)"
name: "julius-generate-ngram"
section: "1"
letter: "j"
url: "/docs/linux/man/1-julius-generate-ngram/"
description: "generate-ngram – random sentence generator from N-gram"
---

<p><br/> generate-ngram</p> <h2>NAME</h2><p> generate-ngram <br/> - random sentence generator from N-gram</p> <h2>SYNOPSIS</h2>
<pre><code>generate-ngram [options...] {binary_ngram}</code></pre><h2>DESCRIPTION</h2>
<p><b>generate-ngram</b> is a tool to generate sentences randomly according to the given N-gram language model. The N-gram model file <i>binary_ngram</i> should be an binary format.</p> <h2>OPTIONS</h2>
<p><b> -n </b> <i>num</i></p>
<p>Number of sentences to generate (default: 10)</p>
<p><b> -N </b></p>
<p>Specify which length of N-gram to use (default: available max in the given model)</p>
<p><b> -bos </b></p>
<p>Beginning-of-sentence word (default: &quot;&lt;s&gt;&quot;)</p>
<p><b> -eos </b></p>
<p>End-of-sentence word (default: &quot;&lt;/s&gt;&quot;)</p>
<p><b> -ignore </b></p>
<p>Specify a word to be supressed from output (default: &quot;&lt;UNK&quot;)</p>
<p><b> -v </b></p>
<p>Verbose output.</p>
<p><b> -debug </b></p>
<p>Debug output.</p> <h2>SEE ALSO</h2>
<p><b> julius </b>( 1 ) , <b> mkbingram </b>( 1 )</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2000 Information-technology Promotion Agency, Japan</p>
<p>Copyright (c) 1991-2008 Kawahara Lab., Kyoto University</p>
<p>Copyright (c) 2000-2005 Shikano Lab., Nara Institute of Science and Technology</p>
<p>Copyright (c) 2005-2008 Julius project team, Nagoya Institute of Technology</p> <h2>LICENSE</h2>
<p>The same as Julius.</p>
