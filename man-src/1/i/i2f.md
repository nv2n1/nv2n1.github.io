---

title: "i2f(1)"
name: "i2f"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i2f/"
description: "i2f – Write FITS files from IRAF image files"
---

<p>i2f - Write FITS files from IRAF image files</p> <h2>Synopsis</h2>
<pre><code>i2f [options] file.imh ...</code></pre><h2>Description</h2>
<p><i>i2f</i> is a utility for converting IRAF images to FITS images. If you want to change the number of bits per pixel, use imrot. The BITPIX, NAXIS, NAXIS1, NAXIS2, OBJECT, and PIXFILE keywords are set from the binary portion of the header. IMHFILE and PIXFILE are set from the actual filenames for internal purposes.</p> <h2>Options</h2>
<p><b>-d directory</b> Move .imh file to this directory <b>-i</b> Delete unnecessary IRAF keywords <b>-o filename</b> Output name for one file <b>-s</b> Write output to standard output <b>-v</b> Verbose listing of processing intermediate results <b>-x</b> Delete IRAF image file after successfully writing FITS file</p> <h2>Author</h2>
<p>Jessica Mink, SAO (jmink@cfa.harvard.edu)</p>
