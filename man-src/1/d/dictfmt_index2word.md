---
title: "dictfmt_index2word(1)"
name: "dictfmt_index2word"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dictfmt_index2word/"
description: "dictfmt_index2word – Creates a .word index file from a DICTD database .index file"
---

<p>dictfmt_index2word – Creates a .word index file from a <b>DICTD</b> database .index file</p> <h2>SYNOPSIS</h2>
<pre><code>dictfmt_index2word [OPTIONS] [index_file]</code></pre><h2>DESCRIPTION</h2>
<p><b>dictfmt_index2word</b> creates a word index file on stdout for the index file given on stdin or the command line. A word index file indexes each subword from the multi-word headwords of the .index file, to the underlying .dict file. A word index file is usually named &lt;basename&gt;.word, but this is not mandatory as long as the proper name is used in the <b>dictd</b> configuration file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>displays a usage message and exits</dd> 
<dt><b>--locale</b><i> locale</i></dt> 
<dd>use locale for sorting the .word file. If this option is omitted, the default locale &quot;C&quot; is used.</dd> 
<dt><b>index_file</b></dt> 
<dd>the .index file to be converted.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>dictfmt_index2word</b> was written by Aleksey Cheusov &lt;vle@gmx.net&gt;. <br/> This manual page was written by Robert D. Hilliard &lt;hilliard@debian.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b>dictd</b>(8), <b>dictfmt</b>(1), <b>dictfmt_index2suffix</b>(1)</p>
