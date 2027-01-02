---
title: "sylseg-sk(1)"
name: "sylseg-sk"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sylseg-sk/"
description: "sylseg-sk – segments a Slovak words into the sylables"
---

<p>sylseg-sk – segments a Slovak words into the sylables</p> <h2>SYNOPSIS</h2>
<pre><code>sylseg-sk [--best] [--color] [--dl debug level] [--help] [--ofile &lt;file_name&gt;] [&lt;input_file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The syllabic segmentation is essential for some linguistic or speech recognition applications. Depending on the language either ruler-based or statistical approach is being used. For Slovak, the statistical approach seems to be more suitable.</p>
<p>sylseg-sk implements one of the statistical approaches for the syllabic segmentaton. Each input word is segmented into the syllables. The several possible segmentations are generated and sorted by the likelihood. If no input file is specified, the standard input is expected. If an input file is used then the output is written into the file as well. The filename is input filename with the extension &quot;.syllables&quot;.</p>
<p>The input-output code page is ISO 8859-2. To use it with different CP use some CP converter and pipes. For example to have input and output in UTF-8 use (for interactive use): <b>filterm UTF8-iso2 iso2-UTF8 sylseg-sk</b> or (for batch processing) <b>iconv -f UTF-8 -t ISO_8859-2 | sylseg-sk | iconv -f ISO_8859-2 -t UTF-8</b></p>
<p>The performance of the syllabic segmentation depends on the used statistics. To improve the quality of the segmentation is possible to train the better system with the sylseg-sk-training tool and replace the original file located in /usr/share/sylseg_sk/sylseg-sk.stats</p>
<p>The design of the sylseg-sk is language independent. With retrained statistics it theoreticaly should work for any language.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--best</dt> 
<dd>Print the best result only.</dd> 
<dt>--color</dt> 
<dd>Enable color output.</dd> 
<dt>--dl 1..5</dt> 
<dd>Set the debug level. Controls the amount of displayed information Debug level 0 displays nothing. The maximum level 5 displays a full debugging report. The default debug level is 1.</dd> 
<dt>--help</dt> 
<dd>Display a short help text.</dd> 
<dt>--ofile &lt;file_name&gt;</dt> 
<dd>Write output also into given file.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Use standard input and debug level 3:</dt> 
<dd><b>sylseg-sk</b> --dl 3</dd> 
<dt>Process file aaa.txt and print just the best segmentation:</dt> 
<dd><b>sylseg-sk</b> --best aaa.txt</dd>
</dl> <h2>EXIT STATUS</h2>
<p>sylseg-sk returns a zero if it succeeds to process all the input words.</p> <h2>AUTHOR</h2>
<p>Jozef Ivanecky (dodo (at) kanoistika.sk)</p> <h2>SEE ALSO</h2>
<p>sylseg-sk-training(1), <a href="/docs/linux/man/1-filterm/">filterm</a>(1), <a href="/docs/linux/man/1-iconv/">iconv</a>(1), <a href="/docs/linux/man/1-konwert/">konwert</a>(1)</p>
