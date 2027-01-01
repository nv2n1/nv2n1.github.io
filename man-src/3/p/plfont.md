---
title: "plfont(3)"
name: "plfont"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plfont/"
description: "plfont – Set font"
---

<p><b>plfont</b> - Set font</p> <h2>SYNOPSIS</h2>
<pre><code>plfont(ifont)</code></pre><h2>DESCRIPTION</h2>
<p>Sets the font used for subsequent text and symbols. For devices that still use Hershey fonts this routine has no effect unless the Hershey fonts with extended character set are loaded (see <b>plfontld</b>(3plplot)). For unicode-aware devices that use system fonts instead of Hershey fonts, this routine calls the <b>plsfci</b>(3plplot) routine with argument set up appropriately for the various cases below. However, this method of specifying the font for unicode-aware devices is deprecated, and the much more flexible method of calling <b>plsfont</b>(3plplot) directly is recommended instead (where <b>plsfont</b>(3plplot) provides a user-friendly interface to <b>plsfci</b>(3plplot)),</p>
<p>Redacted form: <b>plfont(ifont)</b></p>
<p>This function is used in examples 1, 2, 4, 7, 13, 24, and 26.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ifont</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Specifies the font: 1: Sans serif font (simplest and fastest) 2: Serif font 3: Italic font 4: Script font   </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
