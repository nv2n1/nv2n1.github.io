---
title: "combine_lang_model(1)"
name: "combine_lang_model"
section: "1"
letter: "c"
url: "/docs/linux/man/1-combine_lang_model/"
description: "combine_lang_model – generate starter traineddata"
---

<p>combine_lang_model – generate starter traineddata</p> <h2>SYNOPSIS</h2>
<pre><code>combine_lang_model --input_unicharset filename --script_dir dirname --output_dir rootdir --lang lang [--lang_is_rtl] [pass_through_recoder] [--words file --puncs file --numbers file]</code></pre><h2>DESCRIPTION</h2>
<p>combine_lang_model(1) generates a starter traineddata file that can be used to train an LSTM-based neural network model. It takes as input a unicharset and an optional set of wordlists. It eliminates the need to run set_unicharset_properties(1), <a href="/docs/linux/man/1-wordlist2dawg/">wordlist2dawg</a>(1), some non-existent binary to generate the recoder (unicode compressor), and finally <a href="/docs/linux/man/1-combine_tessdata/">combine_tessdata</a>(1).</p> <h2>OPTIONS</h2>
<p><i>--lang lang</i></p>
<p>The language to use. Tesseract uses 3-character ISO 639-2 language codes. (See LANGUAGES)</p>
<p><i>--script_dir PATH</i></p>
<p>Directory name for input script unicharsets. It should point to the location of langdata (github repo) directory. (type:string default:)</p>
<p><i>--input_unicharset FILE</i></p>
<p>Unicharset to complete and use in encoding. It can be a hand-created file with incomplete fields. Its basic and script properties will be set before it is used. (type:string default:)</p>
<p><i>--lang_is_rtl BOOL</i></p>
<p>True if language being processed is written right-to-left (eg Arabic/Hebrew). (type:bool default:false)</p>
<p><i>--pass_through_recoder BOOL</i></p>
<p>If true, the recoder is a simple pass-through of the unicharset. Otherwise, potentially a compression of it by encoding Hangul in Jamos, decomposing multi-unicode symbols into sequences of unicodes, and encoding Han using the data in the radical_table_data, which must be the content of the file: langdata/radical-stroke.txt. (type:bool default:false)</p>
<p><i>--version_str STRING</i></p>
<p>An arbitrary version label to add to traineddata file (type:string default:)</p>
<p><i>--words FILE</i></p>
<p>(Optional) File listing words to use for the system dictionary (type:string default:)</p>
<p><i>--numbers FILE</i></p>
<p>(Optional) File listing number patterns (type:string default:)</p>
<p><i>--puncs FILE</i></p>
<p>(Optional) File listing punctuation patterns. The words/puncs/numbers lists may be all empty. If any are non-empty then puncs must be non-empty. (type:string default:)</p>
<p><i>--output_dir PATH</i></p>
<p>Root directory for output files. Output files will be written to &lt;output_dir&gt;/&lt;lang&gt;/&lt;lang&gt;.* (type:string default:)</p> <h2>HISTORY</h2>
<p>combine_lang_model(1) was first made available for tesseract4.00.00alpha.</p> <h2>RESOURCES</h2>
<p>Main web site: <b>https://github.com/tesseract-ocr</b> Information on training tesseract LSTM: <b>https://tesseract-ocr.github.io/tessdoc/TrainingTesseract-4.00.html</b></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tesseract/">tesseract</a>(1)</p> <h2>COPYING</h2>
<p>Copyright (C) 2012 Google, Inc. Licensed under the Apache License, Version 2.0</p> <h2>AUTHOR</h2>
<p>The Tesseract OCR engine was written by Ray Smith and his research groups at Hewlett Packard (1985-1995) and Google (2006-2018).</p>
