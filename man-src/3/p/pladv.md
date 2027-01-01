---
title: "pladv(3)"
name: "pladv"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pladv/"
description: "pladv – Advance the (sub-)page"
---

<p><b>pladv</b> - Advance the (sub-)page</p> <h2>SYNOPSIS</h2>
<pre><code>pladv(page)</code></pre><h2>DESCRIPTION</h2>
<p>Advances to the next subpage if <i>sub</i>=0, performing a page advance if there are no remaining subpages on the current page. If subpages aren't being used, <b>pladv</b>(3plplot)(0) will always advance the page. If <i>page</i>&gt;0, PLplot switches to the specified subpage. Note that this allows you to overwrite a plot on the specified subpage; if this is not what you intended, use <b>pleop</b>(3plplot) followed by <b>plbop</b>(3plplot) to first advance the page. This routine is called automatically (with <i>page</i>=0) by <b>plenv</b>(3plplot), but if <b>plenv</b>(3plplot) is not used, <b>pladv</b>(3plplot) must be called after initializing PLplot but before defining the viewport.</p>
<p>Redacted form: <b>pladv(page)</b></p>
<p>This function is used in examples 1, 2, 4, 6-12, 14-18, 20, 21, 23-27, 29, and 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>page</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Specifies the subpage number (starting from 1 in the top left corner and increasing along the rows) to which to advance. Set to zero to advance to the next subpage (or to the next page if subpages are not being used).  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
