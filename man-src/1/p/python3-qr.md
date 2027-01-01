---
title: "python3-qr(1)"
name: "python3-qr"
section: "1"
letter: "p"
url: "/docs/linux/man/1-python3-qr/"
description: "qr – script to create QR codes at the command line"
---

<p>qr – script to create QR codes at the command line</p> <h2>SYNOPSIS</h2>
<pre><code>qr [--help] [--factory=FACTORY] [--optimize=OPTIMIZE] [--error-correction=LEVEL] [data]</code></pre><h2>DESCRIPTION</h2>
<p>This script uses the python qrcode module. It can take data from stdin or from the commandline and generate a QR code. Normally it will output the QR code as ascii art to the terminal. If the output is piped to a file, it will output the image (default type of PNG).</p> <h2>OPTIONS</h2>
<p><b> -h, --help</b></p>
<p>Show a help message.</p>

<p><b> --factory=FACTORY</b></p>
<p>Full python path to the image factory class to create the image with. You can use the following shortcuts to the built-in image factory classes: pil (default), png ( default if pillow is not installed), svg, svg-fragment, svg-path.</p>

<p><b> --optimize=OPTIMIZE</b></p>
<p>Optimize the data by looking for chunks of at least this many characters that could use a more efficient encoding method. Use 0 to turn off chunk optimization.</p>

<p><b> --error-correction=LEVEL</b></p>
<p>The error correction level to use. Choices are L (7%), M (15%, default), Q (25%), and H (30%).</p>

<p><b> data</b></p>
<p>The data from which the QR code will be generated.</p>
 <h2>SEE ALSO</h2>
<p>https://github.com/lincolnloop/python-qrcode/</p>
