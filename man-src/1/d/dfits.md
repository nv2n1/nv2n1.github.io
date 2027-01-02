---
title: "dfits(1)"
name: "dfits"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dfits/"
description: "dfits – display FITS file header information"
---

<p>dfits – display FITS file header information</p> <h2>SYNOPSIS</h2>
<pre><code>dfits [-x xtnum] &lt;list&gt;
dfits [-x xtnum] -</code></pre><h2>DESCRIPTION</h2>
<p><b>dfits</b> displays FITS header informations on stdout. Header information can be found in the main header only (default), in extensions, or in both. See the -x option below. <b>dfits</b> accepts multi-file input. <b>'dfits -'</b> expects single file data coming from stdin. <b>dfits</b> also accepts now 'HDR' files. These are identified from the fact that they contain a line feed in one of the 80 first characters.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-x</b><i> xtnum</i></dt> 
<dd>Specifies the extension to print out. Extensions are numbered starting from 1. If this option is not specified, only the main header is printed out. If this option specifies an extension that does not exist, nothing is printed out. <br/> Specify 0 as extension number to get a print of the main header plus all extension headers.</dd>
</dl>
<p>Examples : <br/> <b>dfits</b> *.fits <br/> <b>dfits</b> *.fits | grep NAXIS3 <br/> gzip -d &lt; star.fits.gz | <b>dfits -</b> | more <br/> <b>dfits</b> -x 0 *.fits <br/> <b>dfits</b> -x 3 *.fits</p> <h2>SEE ALSO</h2>
<p><b>fitsort</b> can be combined with <b>dfits</b> output to sort out keyword values of a group of FITS files.</p> <h2>FILES</h2>
<p>Files shall all comply with FITS format</p>
