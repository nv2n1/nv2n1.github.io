---
title: "freephone(1)"
name: "freephone"
section: "1"
letter: "f"
url: "/docs/linux/man/1-freephone/"
description: "freephone – English Text-To-Phoneme converter"
---

<p>freephone – English Text-To-Phoneme converter</p> <h2>SYNOPSIS</h2>
<pre><code>freephone [-i file] [-o file] [-h dictionary]</code></pre><h2>DESCRIPTION</h2>
<p><b>freephone</b> converts English text to phonemes for <b>mbrola</b> speech synthesizer. Usually this program acts like a filter eating English text on the standard input and producing phonemes on the standard output. In conjunction with <b>mbrola</b> it provides complete English TTS.</p> <h2>OPTIONS</h2>
<p><b>freephone</b> understands the following command line options.</p>
<dl> 
<dt><b>-i &lt;file&gt;</b></dt> 
<dd>Input text file or <b>-</b> for standard input (default).</dd> 
<dt><b>-o &lt;file&gt;</b></dt> 
<dd>Output file or <b>-</b> for standard output (default).</dd> 
<dt><b>-h &lt;dictionary&gt;</b></dt> 
<dd>Use pronunciation dictionary in hash format (no default), such as the one provided by enlex(1).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lexholder-en</b>(1), <b>mbrola</b>(1).</p> <h2>AUTHOR</h2>
<p>Alistair Conkie &lt;adc@cstr.ed.ac.uk&gt;</p>
<p>This manual page was written by Igor B. Poretsky &lt;poretsky@mlbox.ru&gt; especially for the Debian package.</p>
