---
title: "ner(1)"
name: "ner"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ner/"
description: "ner – a simple Named Entity Recognizer"
---

<p>ner – a simple Named Entity Recognizer</p> <h2>SYNOPSIS</h2>
<pre><code>ner -t test-file</code></pre><h2>DESCRIPTION</h2>
<p>ner will tokenize, tag and assign IOB labels to Named Entities in Dutch text files.</p>
 <h2>OPTIONS</h2>
<p><b>-c</b> &lt;configfile&gt;</p>
<p>set the configuration using 'file'.</p><p>The default is to use the Frog config file.</p> <p><b>-d</b> &lt;level&gt;</p>
<p>set debug level.</p>
<p><b>-h</b></p>
<p>give some help</p>
<p><b>-V</b> or <b>--version</b></p>
<p>display version number</p>
<p><b>-t</b> &lt;file&gt;</p>
<p>process 'file'</p>
 <h2>BUGS</h2>
<p>likely</p>
 <h2>AUTHORS</h2>
<p>Ko van der Sloot Timbl@uvt.nl</p>
<p>Antal van den Bosch Timbl@uvt.nl</p>
 <h2>SEE ALSO</h2>
<p><b>frog</b>(1) <b>ucto</b>(1)</p>
