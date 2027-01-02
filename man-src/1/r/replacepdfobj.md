---
title: "replacepdfobj(1)"
name: "replacepdfobj"
section: "1"
letter: "r"
url: "/docs/linux/man/1-replacepdfobj/"
description: "replacepdfobj – Copy a metadata object from one PDF to another"
---

<p>replacepdfobj – Copy a metadata object from one PDF to another</p> <h2>SYNOPSIS</h2>
<pre><code> replacepdfobj [options] mainfile.pdf objnum objfile.pdf objnum [outfile.pdf]\n";
 Options:
   -f --follow         copy referenced objects too
   -o --order          preserve the internal PDF ordering for output
   -v --verbose        print diagnostic messages
   -h --help           verbose help message
   -V --version        print CAM::PDF version</code></pre><h2>DESCRIPTION</h2>
<p>Copy an object (and perhaps it's referenced children) from one PDF to another. This is a rather low-level utility that will not be of interest to most users.</p> <h2>SEE ALSO</h2>
<p>CAM::PDF</p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
