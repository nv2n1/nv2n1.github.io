---

title: "voikkovfstc(1)"
name: "voikkovfstc"
section: "1"
letter: "v"
url: "/docs/linux/man/1-voikkovfstc/"
description: "voikkovfstc – compiler for Varissuo finite state transducers"
---

<p>voikkovfstc – compiler for Varissuo finite state transducers</p> <h2>SYNOPSIS</h2>
<pre><code>voikkovfstc -o filename [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>voikkovfstc</b> is a compiler for Varissuo finite state transducers that are used as dictionaries for libvoikko, a library of language tools. The compiler reads the transducer from stdin in unweighted or weighted AT&amp;T format.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-o filename</b></dt> 
<dd>Specify name for output file.</dd> 
<dt><b>-f format</b></dt> 
<dd>Specify format for output file. Possible formats are 'be' (big endian), 'le' (little endian) or 'native' (use the endianess of the host). Default is 'le'.</dd> 
<dt><b>-w weight_type</b></dt> 
<dd>Produce weighted transducers instead of unweighted transducers. Input must be in weighted AT&amp;T format. weight_type must be either 'prob' (probability weights) or 'log' (negative logarithm weights).</dd>
</dl> <h2>AUTHOR</h2>
<p>voikkovfstc and this manual page were written by Harri Pitkänen (hatapitk@iki.fi).</p>
