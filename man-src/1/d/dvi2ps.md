---
title: "dvi2ps(1)"
name: "dvi2ps"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvi2ps/"
description: "dvi2ps – convert a DVI file to PostScript"
---

<p>dvi2ps – convert a DVI file to PostScript</p> <h2>SYNOPSIS</h2>
<pre><code>dvi2ps [-D var=val] [-F fontdesc] [-K] [-R n] [-S] [-c output-file] [-d] [-f n] [-i file] [-m n] [-n n] [-o str] [-q] [-r] [-s file] [-t n] [-w] [dvifile[.dvi]]</code></pre><h2>DESCRIPTION</h2>
<p>This program converts a DVI file to PostScript, and writes the result to standard output. If no <i>dvifile</i> is given, it reads from standard input. The setting for the printer is given by the fontdesc file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-D </b><i>var=val</i></dt> 
<dd>specify a value of a variable <i>var</i> as <i>val.</i></dd> 
<dt><b>-F </b><i>fontdesc</i></dt> 
<dd>specify a fontdesc file.</dd> 
<dt><b>-K</b></dt> 
<dd>remove comments from included PS files.</dd> 
<dt><b>-R </b><i>n</i></dt> 
<dd>specify the resolution of the printer (n dpi).</dd> 
<dt><b>-S</b></dt> 
<dd>turn on printing of statistics. Some versions of <i>dvi2ps</i> will optionally print statistics about font usage and some other information that is generally only interesting to developers. On these systems, <b>-S</b> turns on the statistics printing.</dd> 
<dt><b>-c </b><i>output-file</i></dt> 
<dd>write the output to <i>output-file</i> instead of the standard output.</dd> 
<dt><b>-d</b></dt> 
<dd>select debugging output (you probably don't want to).</dd> 
<dt><b>-f </b><i>n</i></dt> 
<dd>specify a starting page number (this is a TeX page number - \count0).</dd> 
<dt><b>-i </b><i>file</i></dt> 
<dd>copy the named file to the output. The contents of the file named will be copied to the Prolog-part (cf. PostScript Document Structuring Convention) of the output.</dd>
</dl>
<dl> 
<dt><b>-m0</b> | <b>-mh</b> | <b>-m1</b> | <b>-m2</b> | <b>-m3</b> | <b>-m4</b> | <b>-m5</b></dt> 
<dd>specify a magstep to use to print the document. This overrides whatever might be in the DVI file.</dd>
</dl>
<dl> 
<dt><b>-m </b><i>n</i></dt> 
<dd>specify a magnification to use to print the document. Magic numbers 1000, 1095, 1200, 1440, 1728, 2074 or 2488 correspond to above magsteps.</dd> 
<dt><b>-n </b><i>n</i></dt> 
<dd>specify the number of copies to print.</dd> 
<dt><b>-o </b><i>str</i></dt> 
<dd>specify a printing option. Valid options are <b>letter</b>, <b>note</b>, <b>legal</b>, <b>tabloid</b>, <b>a3</b>, <b>a4</b>, <b>a5</b>, <b>b4</b>, <b>b5</b>, <b>landscape</b>, <b>letterlandscape</b>, <b>notelandscape</b>, <b>legalenvelope</b>, <b>tabloidlandscape</b>, <b>a3landscape</b>, <b>a4landscape</b>, <b>a5landscape</b>, <b>b4landscape</b>, <b>b5landscape</b>, <b>envelope</b>, <b>large</b>, <b>small</b>, and <b>manualfeed</b>. This argument may be repeated several times. <b>envelope</b> is a variant of <b>landscape</b> that selects manual feed and does proper positioning for regular envelopes.</dd> 
<dt><b>-q</b></dt> 
<dd>be quiet. Don't chatter about pages converted, etc.</dd> 
<dt><b>-r</b></dt> 
<dd>stack pages in reverse order. Normally, the DVI pages are processed in reverse order, with the result that they are stacked in the correct order in the output tray. This option reverses that.</dd> 
<dt><b>-s </b><i>file</i></dt> 
<dd>copy the named file to the output. The contents of the file named will be copied to the Setup-part (cf. PostScript Document Structuring Convention) of the output.</dd> 
<dt><b>-t </b><i>n</i></dt> 
<dd>specify an ending page number.</dd> 
<dt><b>-w</b></dt> 
<dd>Don't print out warnings.</dd>
</dl> <h2>NOTES</h2>
<p>This is a `bare bones' DVI-to-PostScript program. Minimal error checking is done.</p>
<p>Not all fonts are available in the resolution needed to display on the laser printer; when a missing font is encountered, <i>dvi2ps</i> will continue to process your DVI file, and will log a warning message. Gaps will appear in the document where the missing characters should have been.</p>
<p>It can take up to 60 seconds for the first page to be output. After a head of steam has been built up, it can roll along at 5-10 seconds per page.</p>
 <h2>PostScript ILLUSTRATIONS</h2>
<p>This program supports use of the <b>\special</b> command in TeX to include special PostScript code for graphics, etc. Specifying <b>\special{psfile=foo.ps}</b> in the TeX source will result in the contents of file <i>foo.ps</i> (assumed to contain PostScript code) being copied into the output at that point. For most included graphics, the user's (0,0) point will be set to the point of the <b>\special</b> command with <i>x</i> and <i>y</i> coordinates increasing up and to the right and in units of PostScript points (72/inch) — thus you must explicitly leave space above the <b>\special</b> command for most graphics. For graphics produced by Apple Macintoshes (i.e., MacDraw, MacPaint, etc.), the top left corner of the drawing will be at the point of the <b>\special</b> command; in this case you must leave the required space below the <b>\special</b>.</p>
<p>The <b>\special</b> string can contain any number of the following <i>keyword=value</i> pairs, separated by blanks:</p>
<dl> 
<dt><i>Keyword	Value Type</i></dt> 
<dd>(dimensions in points: 72 pt = 1 in)</dd> 
<dt>psfile	string</dt> 
<dd>- PostScript file to include</dd> 
<dt>epsfile	string</dt> 
<dd>- Encapsulated PostScript file to include</dd> 
<dt>hsize	dimension</dt> 
<dd>- maximum horizontal size (for clipping)</dd> 
<dt>vsize	dimension</dt> 
<dd>- maximum vertical size (for clipping). Use negative values to specify a clipping region below the current position.</dd> 
<dt>hoffset	dimension</dt> 
<dd>- amount to shift right</dd> 
<dt>voffset	dimension</dt> 
<dd>- amount to shift up</dd> 
<dt>hscale	number</dt> 
<dd>- scale factor in x-dimension</dd> 
<dt>vscale	number</dt> 
<dd>- scale factor in y-dimension</dd> 
<dt>rotation	number</dt> 
<dd>- counter-clockwise rotation angle</dd>
</dl>
<p>Thus: <br/> <b>\special{psfile=foo.ps hoffset=72 hscale=0.9 vscale=0.9}</b> <br/> will shift the graphics produced by file <i>foo.ps</i> right by 1&quot;, and will draw it at 0.9 normal size.</p>
<p><b>hsize</b> and <b>vsize</b> are given relative to the (0,0) point of the drawing and are unaffected by offsets and scales.</p>
<p>Offsets are given relative to the point of the <b>\special</b> command, and are unaffected by scales.</p>
<p>If Macintosh drawings are to be included, the proper LaserPrep file must be downloaded to the printer, either permanently or as another header file in addition to the standard <i>tex.ps</i> header file.</p> <h2>FILES</h2>
<dl> 
<dt>*.dvi</dt> 
<dd>TeX DeVice Independent output file</dd> 
<dt>/usr/local/share/texmf/fonts/.../</dt> 
<dd>default font file directories</dd> 
<dt>/usr/local/lib/dvi2ps/fontdesc</dt> 
<dd>default fontdesc file</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tex/">tex</a>(1)</p> <h2>BUGS</h2>
<p>There is likely a limit to the size of documents that can be printed (at least, on the Apple LaserWriter). If you get VMerrors reported when printing, use the <b>-f</b> and <b>-t</b> options, to select a range of pages. The exact limit is unknown, but is probably well in excess of 50 pages for `normal' documents, decreasing with number of different fonts used, size of fonts, etc.</p>
 <h2>AUTHORS</h2>
<p>Mark Senn wrote the early versions of this program for the BBN BitGraph. Stephan Bechtolsheim, Bob Brown, Richard Furuta, James Schaad and Robert Wells improved it. Norm Hutchinson ported the program to the Sun. Neal Holtz ported it to the Apollo, and then to produce PostScript. Jean-Francois Lamy fixed the interface for PostScript illustrations.</p>
<p>(PostScript is a trademark of Adobe Systems, Inc.)</p>
