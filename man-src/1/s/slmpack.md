---
title: "slmpack(1)"
name: "slmpack"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slmpack/"
description: "slmpack – convert the ARPA format of SunPinyin back-off language model to its binary representation"
---

<p>slmpack – convert the ARPA format of SunPinyin back-off language model to its binary representation</p> <h2>SYNOPSIS</h2>
<pre><code>slmpack arpa_file dict_file binary_slm_file</code></pre><h2>DESCRIPTION</h2>
<p><b>slmpack</b> converts the ARPA format of a threaded SunPinyin back-off language model to its binary representation.</p> <h2>NOTE</h2>
<p>If you convert a language model to ARPA format using <b>slminfo</b>, and then convert it back using <b>slmpack</b>, the check-sum of generated binary file may be different from that of the original one. The reason is the padding bits in the n-gram instances are not initialized before writing the data out.</p> <h2>AUTHOR</h2>
<p>Originally written by Kov.Chai &lt;tchaikov@gmail.com&gt;. Currently maintained by Kov.Chai &lt;tchaikov@gmail.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b>slminfo</b>(1).</p>
