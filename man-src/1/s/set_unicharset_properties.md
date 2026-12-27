---
title: "set_unicharset_properties(1)"
name: "set_unicharset_properties"
section: "1"
letter: "s"
url: "/docs/linux/man/1-set_unicharset_properties/"
description: "set_unicharset_properties – set properties about the unichars"
---

<p>set_unicharset_properties – set properties about the unichars</p> <h2>SYNOPSIS</h2>
<pre><code>set_unicharset_properties --U input_unicharsetfile --script_dir /path/to/langdata --O output_unicharsetfile</code></pre><h2>DESCRIPTION</h2>
<p>set_unicharset_properties(1) reads a unicharset file, puts the result in a UNICHARSET object, fills it with properties about the unichars it contains and writes the result back to another unicharset file.</p> <h2>OPTIONS</h2>
<p><i>--script_dir /path/to/langdata</i></p>
<p>(Input) Specify the location of directory for universal script unicharsets and font xheights (type:string default:)</p>
<p><i>--U unicharsetfile</i></p>
<p>(Input) Specify the location of the unicharset to load as input.</p>
<p><i>--O unicharsetfile</i></p>
<p>(Output) Specify the location of the unicharset to be written with updated properties.</p> <h2>HISTORY</h2>
<p>set_unicharset_properties(1) was first made available for tesseract version 3.03.</p> <h2>RESOURCES</h2>
<p>Main web site: <b>https://github.com/tesseract-ocr</b> Information on training: <b>https://tesseract-ocr.github.io/tessdoc/Training-Tesseract.html</b></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tesseract/">tesseract</a>(1)</p> <h2>COPYING</h2>
<p>Copyright (C) 2012 Google, Inc. Licensed under the Apache License, Version 2.0</p> <h2>AUTHOR</h2>
<p>The Tesseract OCR engine was written by Ray Smith and his research groups at Hewlett Packard (1985-1995) and Google (2006-2018).</p>
