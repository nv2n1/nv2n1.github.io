---

title: "podofoimg2pdf(1)"
name: "podofoimg2pdf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podofoimg2pdf/"
description: "podofoimg2pdf – Convert images to PDF files"
---

<p>podofoimg2pdf – Convert images to PDF files</p> <h2>SYNOPSIS</h2>
<pre><code>podofoimg2pdf [output.pdf] [-useimgsize] [image1 image2 image3 ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>podofoimg2pdf</b> is one of the command line tools from the PoDoFo library that provide several useful operations to work with PDF files. This tool will combine any number of images into a single PDF. This is useful for creating a document from scanned images. Large pages will be scaled to fit the page and images smaller than the defined page size will be centered.</p>
<p>Supported image formats:</p>
<p>JPEG
<br/>
PNG
<br/>
TIFF</p> <h2>OPTIONS</h2>
<p><b>-useimgsize</b></p>
<p>Use the image size as page size instead of A4</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-podofobox/">podofobox</a></b>(1), <b>podofocolor</b>(1), <b><a href="/docs/linux/man/1-podofocountpages/">podofocountpages</a></b>(1), <b><a href="/docs/linux/man/1-podofocrop/">podofocrop</a></b>(1), <b><a href="/docs/linux/man/1-podofoencrypt/">podofoencrypt</a></b>(1), <b>podofogc</b>(1), <b><a href="/docs/linux/man/1-podofoimgextract/">podofoimgextract</a></b>(1), <b><a href="/docs/linux/man/1-podofoincrementalupdates/">podofoincrementalupdates</a></b>(1), <b><a href="/docs/linux/man/1-podofoimpose/">podofoimpose</a></b>(1), <b><a href="/docs/linux/man/1-podofomerge/">podofomerge</a></b>(1), <b><a href="/docs/linux/man/1-podofopages/">podofopages</a></b>(1), <b><a href="/docs/linux/man/1-podofopdfinfo/">podofopdfinfo</a></b>(1), <b><a href="/docs/linux/man/1-podofotxt2pdf/">podofotxt2pdf</a></b>(1), <b><a href="/docs/linux/man/1-podofotxtextract/">podofotxtextract</a></b>(1), <b><a href="/docs/linux/man/1-podofouncompress/">podofouncompress</a></b>(1), <b><a href="/docs/linux/man/1-podofoxmp/">podofoxmp</a></b>(1)</p> <h2>AUTHORS</h2>
<p>PoDoFo is written by Dominik Seichter &lt;domseichter@web.de&gt; and others.</p>
<p>This manual page was written by Oleksandr Moskalenko &lt;malex@debian.org&gt; for the Debian Project (but may be used by others).</p>
