---
title: "changerefkeys(1)"
name: "changerefkeys"
section: "1"
letter: "c"
url: "/docs/linux/man/1-changerefkeys/"
description: "changerefkeys – Search and replace PDF object numbers in the Trailer"
---

<p>changerefkeys – Search and replace PDF object numbers in the Trailer</p> <h2>SYNOPSIS</h2>
<pre><code> changerefkeys [options] infile.pdf old-objnum new-objnum
                  [old-objnum new-objnum ...] [outfile.pdf]
 Options:
   -o --order          preserve the internal PDF ordering for output
   -v --verbose        print diagnostic messages
   -h --help           verbose help message
   -V --version        print CAM::PDF version</code></pre><h2>DESCRIPTION</h2>
<p>Changes a PDF to alter the object numbers in the PDF Trailer. The resulting edited PDF is output to a specified file or STDOUT.</p>
<p>This is a very low-level utility, and is not likely useful for general users.</p> <h2>SEE ALSO</h2>
<p>CAM::PDF</p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
