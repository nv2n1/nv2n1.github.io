---
title: "odfimgimport(1)"
name: "odfimgimport"
section: "1"
letter: "o"
url: "/docs/linux/man/1-odfimgimport/"
description: "odfimgimport – Import external images"
---

<p>odfimgimport – Import external images</p> <h2>SYNOPSIS</h2>
<pre><code>odfimgimport [-q] [-o outputfile] [inputfile]</code></pre><h2>DESCRIPTION</h2>
<p>If you copy and paste html from your webbrowser to your word processor, the pictures in the pasted text will still load the images from the Internet. This script will import all images into the OpenDocument file.</p>
<p>If you don't provide an input file, the program will read from stdin. If the program reads from stdin, it might not know how to resolve relative filenames. If you don't provide an output file, the program will import the pictures into the input file.</p> <h2>OPTIONS</h2>
<p>-q</p>
<p>If there are images that can't be imported, odfimgimport will write how many has failed. The -q flag will prevent that.</p>
<p>-v</p>
<p>Verbose: Prints the URL of every image it tries to import and the result.</p>
<p>-o <i>outputfile</i></p>
<p>The file to save the output to. &quot;-&quot; is stdout. Defaults to the input file.</p> <h2>EXAMPLE</h2> <pre>odfimgimport -v -o newfile.odt oldfile.odt</pre> <h2>AUTHOR</h2>
<p><b>Søren Roug</b></p>
<p>Original author</p>
