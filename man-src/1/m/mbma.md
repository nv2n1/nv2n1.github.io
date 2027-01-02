---
title: "mbma(1)"
name: "mbma"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mbma/"
description: "mbma – (Dutch) morphological analyzer"
---

<p>mbma – (Dutch) morphological analyzer</p> <h2>SYNOPSIS</h2>
<pre><code>mbma -t test-file</code></pre><h2>DESCRIPTION</h2>
<p>mbma will tokenize, tag, and morphologically segment word tokens in Dutch text files. The default is to use the <br/> Frog config file.</p>

 <h2>OPTIONS</h2>
<p><b>-c</b> &lt;configfile&gt;</p>
<p>set the configuration using 'file'</p>
<p><b>-d</b> &lt;level&gt;</p>
<p>set debug level.</p>
<p><b>--notagger</b></p>
<p>Don't use a tagger to disambiguate. All variants are shown. The default is to use the Dutch CGN tagger.</p>
<p><b>--notokenizer</b></p>
<p>Don't use a tokenizer. Assume al input to be tokenized. The default is to use the Ucto Tokenizer for Dutch.</p>
<p><b>-h</b></p>
<p>give some help</p>
<p><b>-t</b> &lt;file&gt;</p>
<p>process 'file'</p>
 <h2>BUGS</h2>
<p>likely</p>
 <h2>AUTHORS</h2>
<p>Ko van der Sloot Timbl@uvt.nl</p>
<p>Antal van den Bosch Timbl@uvt.nl</p>
 <h2>SEE ALSO</h2>
<p><b>frog</b>(1) <b>ucto</b>(1) <b>mblem</b>(1)</p>
