---
title: "changepdfstring(1)"
name: "changepdfstring"
section: "1"
letter: "c"
url: "/docs/linux/man/1-changepdfstring/"
description: "changepdfstring – Search and replace in PDF metadata"
---

<p>changepdfstring – Search and replace in PDF metadata</p> <h2>SYNOPSIS</h2>
<pre><code> changepdfstring [options] infile.pdf search-str replace-str [outfile.pdf]
 Options:
   -o --order          preserve the internal PDF ordering for output
   -v --verbose        print diagnostic messages
   -h --help           verbose help message
   -V --version        print CAM::PDF version</code></pre><h2>DESCRIPTION</h2>
<p>Searches through a PDF file's metadata for instances of &quot;search-str&quot; and inserts &quot;replace-str&quot;. Note that this does not change the actual PDF page layout, but only interactive features, like forms and annotation. To change page layout strings, use instead <i>changepagestring</i>.</p>
<p>The &quot;search-str&quot; can be a literal string, or it can be a Perl regular expression by wrapping it in &quot;regex(...)&quot;. For example:</p>

<pre>  changepdfstring in.pdf 'regex(CAM-PDF-(\d.\d+))' 'version=$1' out.pdf
</pre> <h2>SEE ALSO</h2>
<p>CAM::PDF</p>
<p><i>changepagestring</i></p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
