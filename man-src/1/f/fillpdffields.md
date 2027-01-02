---
title: "fillpdffields(1)"
name: "fillpdffields"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fillpdffields/"
description: "fillpdffields – Replace PDF form fields with specified values"
---

<p>fillpdffields – Replace PDF form fields with specified values</p> <h2>SYNOPSIS</h2>
<pre><code> fillpdffields [options] infile.pdf outfile.pdf field value [field value ...]
 Options:
   -b --background=val  specify a background color behind the filled text field
                        Options are: 'none', gray or 'r g b'.  Default: '1'
   -t --triggerclear    remove all of the form triggers after replacing values
   -o --order           preserve the internal PDF ordering for output
   -v --verbose         print diagnostic messages
   -h --help            verbose help message
   -V --version         print CAM::PDF version</code></pre><p>Examples of "--background" values are:</p><pre><code>  --background=none
  --background=1        # white
  --background=0.5      # gray
  --background=0        # black
  --background="1 0 0"  # red</code></pre><h2>DESCRIPTION</h2>
<p>Fill in the forms in the PDF with the specified values, identified by their field names. See <i>listpdffields</i> for a the names of the form fields.</p> <h2>SEE ALSO</h2>
<p>CAM::PDF</p>
<p><i>listpdffields</i></p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
