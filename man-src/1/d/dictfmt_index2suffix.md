---
title: "dictfmt_index2suffix(1)"
name: "dictfmt_index2suffix"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dictfmt_index2suffix/"
description: "dictfmt_index2suffix – Creates a .suffix file from a DICTD database .index file"
---

<p>dictfmt_index2suffix – Creates a .suffix file from a <b>DICTD</b> database .index file</p> <h2>SYNOPSIS</h2>
<pre><code>dictfmt_index2suffix [OPTIONS] [index_file]</code></pre><h2>DESCRIPTION</h2>
<p><b>dictfmt_index2suffix</b> creates a suffix index file on stdout for the index file given on stdin or the command line. A suffix index file is the same as the .index file except the characters in the headwords are reversed. A suffix index file is normally named &lt;basename&gt;.suffix, but this is not mandatory as long as the proper name is used in the <b>dictd</b> configuration file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>displays a usage message and exits</dd> 
<dt><b>--locale</b><i> locale</i></dt> 
<dd>use locale for sorting the .suffix file. If this option is omitted, the default locale &quot;C&quot; is used.</dd> 
<dt><b>index_file</b></dt> 
<dd>the .index file to be converted.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>dictfmt_index2suffix</b> was written by Aleksey Cheusov &lt;vle@gmx.net&gt;. <br/> This manual page was written by Robert D. Hilliard &lt;hilliard@debian.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b>dictd</b>(8), <b>dictfmt</b>(1), <b>dictfmt_index2word</b>(1)</p>
