---
title: "mmseg(1)"
name: "mmseg"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mmseg/"
description: "mmseg – maximum matching segment Chinese text."
---

<p>mmseg – maximum matching segment Chinese text.</p> <h2>SYNOPSIS</h2>
<pre><code>mmseg -d dict_file [option]... [corpus_file]...</code></pre><h2>DESCRIPTION</h2>
<p><b>mmseg</b> is a tool for segmenting Chinese text into words using maximum matching algorithm. <b>mmseg</b> segments <i>corpus_file</i>, or standard input if no filename is specified, and write the segmented result to standard output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>dict_file</i></dt> 
<dd>Use <i>dict_file</i> as lexicon. A default lexicon can be found at <i>/usr/share/sunpinyin-slm/dict.utf8</i>.</dd> 
<dt><b>-f</b>,<b>--format</b> (<b>text</b>|<b>bin</b>)</dt> 
<dd>Output Format, can be 'text' or 'bin'. default 'bin'. Normally, in text mode, word text are output, while in binary mode, binary short integer of the word-ids are written to stdout.</dd> 
<dt><b>-s</b>, <b>--stok</b> <i>STOK_ID</i></dt> 
<dd>Sentence token id. Default 10. It will be written to output in binary mode after every sentence.</dd> 
<dt><b>-i</b>, <b>--show-id</b></dt> 
<dd>Show Id info. Under text output format mode, attach id after known words. If under binary mode, print id(s) in text.</dd> 
<dt><b>-a</b>, <b>--ambiguious-id</b> <i>AMBI-ID</i></dt> 
<dd>Ambiguious means <i>ABC</i> =&gt; <i>A</i> <i>BC</i> or <i>AB</i> <i>C</i>. If specified (<i>AMBI-ID</i> != 0), The sequence <i>ABC</i> will not be segmented, in binary mode, the <i>AMBI-ID</i> is written out; in text mode, &quot;&lt;ambi&gt;ABC&lt;/ambi&gt;&quot; will be output. Default is 0.</dd>
</dl> <h2>NOTES</h2>
<p>Under <b>binary</b> mode, consecutive id of 0 are merged into one 0. Under <b>text</b> mode, no space are inserted between unknown-words.</p> <h2>AUTHOR</h2>
<p>Originally written by Phill.Zhang &lt;phill.zhang@sun.com&gt;. Currently maintained by Kov.Chai &lt;tchaikov@gmail.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b>slmseg</b>(1), <b>ids2ngram</b> (1).</p>
