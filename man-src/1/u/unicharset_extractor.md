---

title: "unicharset_extractor(1)"
name: "unicharset_extractor"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unicharset_extractor/"
description: "unicharset_extractor – Reads box or plain text files to extract the unicharset."
---

<p>unicharset_extractor – Reads box or plain text files to extract the unicharset.</p> <h2>SYNOPSIS</h2>
<p>unicharset_extractor [--output_unicharset filename] [--norm_mode mode] box_or_text_file [...]</p><pre><code>Where mode means: 1=combine graphemes (use for Latin and other
    simple scripts) 2=split graphemes (use for Indic/Khmer/Myanmar) 3=pure
    unicode (use for Arabic/Hebrew/Thai/Tibetan)</code></pre><h2>DESCRIPTION</h2>
<p>Tesseract needs to know the set of possible characters it can output. To generate the unicharset data file, use the unicharset_extractor program on training pages bounding box files or a plain text file:</p>
 <pre>unicharset_extractor fontfile_1.box fontfile_2.box ...</pre> <p>The unicharset will be put into the file <i>./unicharset</i> if no output filename is provided.</p>
<p><b>NOTE</b> Use the appropriate norm_mode based on the language.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tesseract/">tesseract</a>(1), <a href="/docs/linux/man/5-unicharset/">unicharset</a>(5)</p>
<p><b>https://tesseract-ocr.github.io/tessdoc/Training-Tesseract.html</b></p> <h2>HISTORY</h2>
<p>unicharset_extractor first appeared in Tesseract 2.00.</p> <h2>COPYING</h2>
<p>Copyright (C) 2006, Google Inc. Licensed under the Apache License, Version 2.0</p> <h2>AUTHOR</h2>
<p>The Tesseract OCR engine was written by Ray Smith and his research groups at Hewlett Packard (1985-1995) and Google (2006-2018).</p>
