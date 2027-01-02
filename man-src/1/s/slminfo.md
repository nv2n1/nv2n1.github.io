---
title: "slminfo(1)"
name: "slminfo"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slminfo/"
description: "slminfo – get information of a back-off language model"
---

<p>slminfo – get information of a back-off language model</p> <h2>SYNOPSIS</h2>
<pre><code>slminfo [option]... slm_file</code></pre><h2>DESCRIPTION</h2>
<p><b>slminfo</b> tells information of back-off language model '<i>slm_file</i>'. It can also print the model to ARPA format. When no option is given, slminfo will only print number of items in each level of the language model.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>,<b>--verbose</b></dt> 
<dd>Turn on verbose mode, printing arpa format.</dd> 
<dt><b>-p</b>,<b>--pr</b></dt> 
<dd>Prefer normal probability than -log(Pr) which is default. Valid under <b>-v</b> option.</dd> 
<dt><b>-l</b>,<b>--lexicon</b> <i>dict_file</i></dt> 
<dd>Specify the lexicon. Valid under <b>-v</b> option. Substitute the word-id with word-text in the output.</dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Phill.Zhang &lt;phill.zhang@sun.com&gt;. Currently maintained by Kov.Chai &lt;tchaikov@gmail.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b>slmprune</b>(1).</p>
