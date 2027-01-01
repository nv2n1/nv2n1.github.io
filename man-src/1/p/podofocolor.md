---
title: "podofocolor(1)"
name: "podofocolor"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podofocolor/"
description: "podofocolor – modify colors in a PDF file."
---

<p>podofocolor – modify colors in a PDF file.</p> <h2>SYNOPSIS</h2>
<pre><code>podofocolor [converter] [inputfile] [outpufile]</code></pre><h2>DESCRIPTION</h2>
<p><b>podofocolor</b> is one of the command line tools from the PoDoFo library that provide several useful operations to work with colors in PDF files. It can parse and/or modify all colors or colorspaces in a PDF file. The modifications can be defined via C++ or a Lua script. Custom conversions like <b>convert all colors to grayscale</b> are included. Please note that only colors of vector objects on pages and in XObjects are affected. This tool does not transform colos in images at the moment.</p> <h2>CONVERTERS</h2>
<p>[converter] can be any of</p>
<p>dummy - Convert all colors to red. Just a dummy and test implementation which serves as an example for developers.</p>
<p>grayscale - Convert all colors of vector objects in a PDF to grayscale.</p>
<p>lua [script] - Convert all colors based on a Lua description. A lua script has to be passed as an additional parameter.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-podofobox/">podofobox</a></b>(1), <b><a href="/docs/linux/man/1-podofocountpages/">podofocountpages</a></b>(1), <b><a href="/docs/linux/man/1-podofocrop/">podofocrop</a></b>(1), <b><a href="/docs/linux/man/1-podofoencrypt/">podofoencrypt</a></b>(1), <b>podofogc</b>(1), <b><a href="/docs/linux/man/1-podofoimg2pdf/">podofoimg2pdf</a></b>(1), <b><a href="/docs/linux/man/1-podofoimgextract/">podofoimgextract</a></b>(1), <b><a href="/docs/linux/man/1-podofoimpose/">podofoimpose</a></b>(1), <b><a href="/docs/linux/man/1-podofomerge/">podofomerge</a></b>(1), <b><a href="/docs/linux/man/1-podofoincrementalupdates/">podofoincrementalupdates</a></b>(1), <b><a href="/docs/linux/man/1-podofopages/">podofopages</a></b>(1), <b><a href="/docs/linux/man/1-podofopdfinfo/">podofopdfinfo</a></b>(1), <b><a href="/docs/linux/man/1-podofotxt2pdf/">podofotxt2pdf</a></b>(1), <b><a href="/docs/linux/man/1-podofotxtextract/">podofotxtextract</a></b>(1), <b><a href="/docs/linux/man/1-podofouncompress/">podofouncompress</a></b>(1), <b><a href="/docs/linux/man/1-podofoxmp/">podofoxmp</a></b>(1)</p> <h2>AUTHOR</h2>
<p>PoDoFo is written by Dominik Seichter &lt;domseichter@web.de&gt; and others.</p>
<p>This manual page was written by Dominik Seichter &lt;domseichter@web.de&gt; for the PoDoFo Project (but may be used by others).</p>
