---
title: "classifier_tester(1)"
name: "classifier_tester"
section: "1"
letter: "c"
url: "/docs/linux/man/1-classifier_tester/"
description: "classifier_tester – for *legacy tesseract* engine."
---

<p>classifier_tester – for *legacy tesseract* engine.</p> <h2>SYNOPSIS</h2>
<pre><code>classifier_tester -U unicharset_file -F font_properties_file -X xheights_file -classifier x -lang lang [-output_trainer trainer] *.tr</code></pre><h2>DESCRIPTION</h2>
<p>classifier_tester(1) runs Tesseract in a special mode. It takes a list of .tr files and tests a character classifier on data as formatted for training, but it doesn’t have to be the same as the training data.</p> <h2>IN/OUT ARGUMENTS</h2>
<p>a list of .tr files</p> <h2>OPTIONS</h2>
<p>-l <i>lang</i></p>
<p>(Input) three character language code; default value <i>eng</i>.</p>
<p>-classifier <i>x</i></p>
<p>(Input) One of &quot;pruner&quot;, &quot;full&quot;.</p>
<p>-U <i>unicharset</i></p>
<p>(Input) The unicharset for the language.</p>
<p>-F <i>font_properties_file</i></p>
<p>(Input) font properties file, each line is of the following form, where each field other than the font name is 0 or 1:</p> <pre>*font_name* *italic* *bold* *fixed_pitch* *serif* *fraktur*</pre> <p>-X <i>xheights_file</i></p>
<p>(Input) x heights file, each line is of the following form, where xheight is calculated as the pixel x height of a character drawn at 32pt on 300 dpi. [ That is, if base x height + ascenders + descenders = 133, how much is x height? ]</p> <pre>*font_name* *xheight*</pre> <p>-output_trainer <i>trainer</i></p>
<p>(Output, Optional) Filename for output trainer.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tesseract/">tesseract</a>(1)</p> <h2>COPYING</h2>
<p>Copyright (C) 2012 Google, Inc. Licensed under the Apache License, Version 2.0</p> <h2>AUTHOR</h2>
<p>The Tesseract OCR engine was written by Ray Smith and his research groups at Hewlett Packard (1985-1995) and Google (2006-2018).</p>
