---

title: "podofopages(1)"
name: "podofopages"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podofopages/"
description: "podofopages – move and delete pages in a PDF document"
---

<p>podofopages – move and delete pages in a PDF document</p> <h2>SYNOPSIS</h2>
<pre><code>podofopages [--delete] [--move] [inputfile] [outputfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>podofopages</b> is one of the command line tools from the PoDoFo library that provide several useful operations to work with PDF files. It can move and delete pages in a PDF document.</p> <h2>OPTIONS</h2>
<p><b>--delete NUMBER</b></p> <p>Deletes the page NUMBER (number is 0-based). The page will not really be deleted from the PDF. It is only removed from the so called pagestree and therefore becomes hidden. The content of the page can still be retrieved from the document though.</p> <p><b>--move FROM TO</b></p> <p>Moves a page FROM TO in the document (FROM and TO are 0-based).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-podofobox/">podofobox</a></b>(1), <b>podofocolor</b>(1), <b><a href="/docs/linux/man/1-podofocountpages/">podofocountpages</a></b>(1), <b><a href="/docs/linux/man/1-podofocrop/">podofocrop</a></b>(1), <b><a href="/docs/linux/man/1-podofoencrypt/">podofoencrypt</a></b>(1), <b>podofogc</b>(1), <b><a href="/docs/linux/man/1-podofoimg2pdf/">podofoimg2pdf</a></b>(1), <b><a href="/docs/linux/man/1-podofoimgextract/">podofoimgextract</a></b>(1), <b><a href="/docs/linux/man/1-podofoimpose/">podofoimpose</a></b>(1), <b><a href="/docs/linux/man/1-podofoincrementalupdates/">podofoincrementalupdates</a></b>(1), <b><a href="/docs/linux/man/1-podofomerge/">podofomerge</a></b>(1), <b><a href="/docs/linux/man/1-podofopdfinfo/">podofopdfinfo</a></b>(1), <b><a href="/docs/linux/man/1-podofotxt2pdf/">podofotxt2pdf</a></b>(1), <b><a href="/docs/linux/man/1-podofotxtextract/">podofotxtextract</a></b>(1), <b><a href="/docs/linux/man/1-podofouncompress/">podofouncompress</a></b>(1), <b><a href="/docs/linux/man/1-podofoxmp/">podofoxmp</a></b>(1)</p> <h2>AUTHORS</h2>
<p>PoDoFo is written by Dominik Seichter &lt;domseichter@web.de&gt; and others.</p>
<p>This manual page was written by Oleksandr Moskalenko &lt;malex@debian.org&gt; for the Debian Project (but may be used by others).</p>
