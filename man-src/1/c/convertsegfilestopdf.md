---
title: "convertsegfilestopdf(1)"
name: "convertsegfilestopdf"
section: "1"
letter: "c"
url: "/docs/linux/man/1-convertsegfilestopdf/"
description: "leptonica – image processing library"
---

<p>leptonica – image processing library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;leptonica/allheaders.h&gt;</code></pre><p>cc file.c -llept</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>leptonica</b> image processing library.</p>
<p><b>Leptonica</b> is a well-tested C library for some basic image processing operations, along with a description of the functions and some design methods. A full set of affine transformations (translation, shear, rotation, scaling) on images of all depths is included, with the exception that some of the scaling methods do not work at all depths. There are also implementations of binary morphology, grayscale morphology, convolution and rank order filters, and applications such as jbig2 image processing and color quantization. You will also find basic utilities for the safe and efficient handling of arrays (of strings, numbers, number pairs and image-related geometrical objects), byte queues, generic stacks, generic lists, and endian-independent indexing into 32-bit arrays.</p>
 <h2>OPTIONS</h2>
<p>Most example programs included with leptonica will report their usage if you try to run them on the command line with no arguments. Usage varies from program to program. These are sample programs; read their source code if you are trying to do something similar.</p>
 <h2>SEE ALSO</h2>
<p><b>convertfilestopdf</b>(1), <b>convertfilestops</b>(1), <b>convertformat</b>(1), <b>convertsegfilestopdf</b>(1), <b>convertsegfilestops</b>(1), <b>converttopdf</b>(1), <b>converttops</b>(1), <b><a href="/docs/linux/man/1-fileinfo/">fileinfo</a></b>(1), <b>xtractprotos</b>(1),</p>
<p>The library and sample programs are documented more fully by <i>http://www.leptonica.com</i>, available via your favorite web user agent.</p> <h2>AUTHOR</h2>
<p>leptonica was written by Dan Bloomberg &lt;bloomberg@ieee.org&gt;.</p>
<p>This manual page was written by Jeff Breidenbach &lt;jab@debian.org&gt;, for the Debian project (but may be used by others).</p>
