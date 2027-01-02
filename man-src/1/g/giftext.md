---
title: "giftext(1)"
name: "giftext"
section: "1"
letter: "g"
url: "/docs/linux/man/1-giftext/"
description: "giftext – dump GIF pixels and metadata as text"
---

<p>giftext – dump GIF pixels and metadata as text</p> <h2>SYNOPSIS</h2>
<pre><code>giftext [-v] [-c] [-e] [-z] [-p] [-r] [-h] [gif-file]</code></pre><h2>DESCRIPTION</h2>
<p>A program to dump (text only) general information about GIF file.</p>
<p>If no GIF file is given, giftext will try to read a GIF file from stdin.</p> <h2>OPTIONS</h2>
<p>-v</p>
<p>Verbose mode (show progress). Enables printout of running scan lines.</p>
<p>-c</p>
<p>Dumps the color maps.</p>
<p>-e</p>
<p>Dumps encoded bytes - the pixels after compressed using LZ algorithm and chained to form bytes. This is the form the data is saved in the GIF file. Dumps in hex - 2 digit per byte.</p>
<p>-z</p>
<p>Dumps the LZ codes of the image. Dumps in hex - 3 digits per code (as we are limited to 12 bits).</p>
<p>-p</p>
<p>Dumps the pixels of the image. Dumps in hex - 2 digit per pixel (&lt;=byte).</p>
<p>-r</p>
<p>Dumps raw pixels as one byte per pixel. This option inhibits all other options and only the pixels are dumped. This option may be used to convert GIF files into raw data. Note: the color map can be extracted by gifclrmp utility. If more than one image is included in the file, all images will be dumped in order.</p>
<p>-h</p>
<p>Print one line of command line help, similar to Usage above.</p> <h2>AUTHOR</h2>
<p>Gershon Elber.</p>
