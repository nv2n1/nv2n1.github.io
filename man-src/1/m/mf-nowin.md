---

title: "mf-nowin(1)"
name: "mf-nowin"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mf-nowin/"
description: "mf, inimf, mf-nowin – Metafont, a language for font and logo design"
---

<p>mf, inimf, mf-nowin – Metafont, a language for font and logo design</p> <h2>SYNOPSIS</h2>
<pre><code>mf [options] [&amp;base] [ file
    [ more-input ] | [ \more-input ]</code></pre><h2>DESCRIPTION</h2>
<p>Metafont reads the source program in the specified files and outputs font bitmaps in <i>gf</i> (generic font) format and font metrics in <i>tfm</i> (TeX font metric) format. The Metafont language is described in <i>The Metafontbook</i>. In general, Metafont programs describe how to draw characters in fonts, or other shapes, in an algorithmic way.</p>
<p>The normal usage is to run</p>
<div><b>mf </b> '\mode=<i>printengine</i>; [mag=magstep(<i>n</i>);]' input <i> font </i></div>
<p>to process <i>font.mf</i> with Metafont.</p>
<p><b>mf</b>'s command line processing is essentially the same as TeX's, except that the conventional assignment to <i>mode</i> on the command line means that it's usual to invoke <b>mf</b> with several commands, as shown, and not just a filename. Without the initial backslash, Metafont would try to read a file name <i>mode</i>, just as TeX would. On Unix, the single quotes are the simplest way of keeping the shell from (mis)interpreting the backslash, semicolons, parentheses, etc. Alternatively, you can invoke <i>mf</i> without arguments and give the commands on the next line, in response to <b>mf</b>'s &quot;**&quot; prompt, without any quotes.</p>
<p>In either case, other Metafont commands, such as <i>batchmode</i> (for silent operation) can also appear. The default extension, &quot;.mf&quot;, can be overridden by specifying an extension explicitly.</p>
<p>The name <i>font</i> will be the ``jobname'', and is used in forming output file names. If Metafont doesn't get a file name in the first line, the jobname is <i>mfput</i>. A log of error messages goes into the file <i>jobname</i><b>.</b><i>log</i>. The output files are <i>jobname</i><b>.</b><i>tfm</i> (for the metrics) and <i>jobname</i><b>.</b><i>&lt;</i>number<i>&gt;gf</i> (for the bitmaps), where &lt;number&gt; depends on the resolution and magnification of the generated font.</p>
<p>Metafont can also be invoked by TeX, via the (for example) <b><a href="/docs/linux/man/1-mktextfm/">mktextfm</a></b>(1) script (q.v.), when TeX cannot find a font.</p>
<p><b>Metafont's output</b></p>
<p>Internally, Metafont computes Bezier cubic splines (and straight lines) from the Metafont source program. However, as mentioned above, the main output from Metafont is a bitmap file, that is, given the desired output device (see next section), Metafont does its own rasterization. (Why? Because Knuth's goal in creating TeX and Metafont was to completely control the typesetting of his own books, down to the pixel.)</p>
<p>On the other hand, nowadays it is almost universal to want outline fonts in the pdf (or other) output from TeX (or other document processors). It is possible to extract the splines that Metafont computes from its log file, or to have Metafont generate a high-resolution bitmap and trace that (with, e.g., <b><a href="/docs/linux/man/1-autotrace/">autotrace</a></b>(1)), to get back to splines, but both of these are inconvenient, at best. It is easier to use MetaPost (<b><a href="/docs/linux/man/1-mpost/">mpost</a></b>(1)), which outputs PostScript instead of bitmaps, and outputs the splines instead of their rasterizations. Metafont sources cannot generally be used without change with MetaPost, but they are close. A detailed article on this, in a relatively early project, is by Richard Kinch: MetaFog: Converting Metafont shapes to contours, <i>TUGboat</i> 16:3, https://tug.org/TUGboat/tb16-3/tb48kinc.pdf).</p>
<p>The <i>tfm</i> font metrics file that Metafont outputs contains character dimension (height, width, depth) information, along with ligatures, kerns, and so on; in short, everything needed to do typesetting with the font. This does not include the shapes themselves. OpenType and TrueType fonts, by contrast, incorporate both metric and shape information, along with (potentially) a whole lot more for typesetting in non-Latin scripts, which the original TeX and Metafont do not attempt to handle, in modern generality. (There have been many projects to do typesetting with TeX in non-Latin scripts, both predating Unicode and working with Unicode when it became available. Articles in <i>TUGboat</i> can be found at https://tug.org/TUGboat/Contents/listkeyword.html#CatTAGMultilingualDocumentProcessing.)</p>
<p>The technical specifications of the <i>gf</i> (bitmap) and <i>tfm</i> (metrics) formats are in the Metafont source program, or any of the utility programs working with the respective formats; see list at end.</p>
<p><b>Modes (device definitions)</b></p>
<p>The Metafont <i>mode</i> of <i>printengine</i> in the above invocation needs to be the name of an actual device (e.g., <i>ljfour</i>) or <i>localfont</i>. If a mode is not specified, or is not valid, Metafont will default to <i>proof</i> mode, which produces large character images for use in font design. Proof mode will generate an output file of .2602gf (36 pixels per point). A proof mode gf can be further processed into a printable document with <b><a href="/docs/linux/man/1-gftodvi/">gftodvi</a></b>(1). This proof mode output is described further in <i>The Metafontbook</i>, Appendix H (Hardcopy Proofs), and examples for the entire Computer Modern typeface family are shown in <i>Computer Modern Typefaces</i> (Volume E of <i>Computers &amp; Typesetting</i>).</p>
<p>Modes are defined with the <i>mode_def</i> macro, which adapts the font output to a particular output device, by defining such things as the device resolution. The file <i>modes.mf</i> (https://ctan.org/pkg/modes) is distributed with TeX Live and is used by default; it describes the various parameters, defines more than 150 modes (more entries are welcome), and defines <i>localfont</i> as <i>ljfour</i>, a 600dpi HP LaserJet printer.</p>
<p>Nowadays, output is often viewed online, where high-resolution bitmaps are desirable. Several definitions in <i>modes.mf</i> can be used for this: the mode named <i>pdf</i> (or <i>dpdfezzz</i> for older versions) generates bitmaps at 8000 dpi (other parameters are canonical). If you want a lower resolution, similar canonical modes are <i>supre</i> at 2400 and <i>ultre</i> at 1200.</p>
<p><i>The Metafontbook</i> gives some more details and examples of modes, particularly in chapter 11 (Magnification and Resolution).</p>
<p><b>Magsteps</b></p>
<p>The system of <i>magsteps</i> is identical to what is used in TeX, with values of <i>n</i> in the above invocation generally one of 0.5, 1, 2, 3, 4 or 5, although in principle it can be anything. Magnification can also be specified not as a call to magstep but as an arbitrary value, such as 1.315, to create special character sizes. It can also be entirely omitted, as shown above.</p>
<p><b>Base (.base) selection</b></p>
<p>Like TeX, Metafont is normally used with a large body of precompiled macros, called a &quot;base&quot;; the <i>plain</i> base is distributed as part of Metafont and is by far the most commonly used.</p>
<p>The Metafont implementation in TeX Live (a.k.a. Web2C) looks at its command line to see what name it was called under, just as TeX does. In short, The names <b>inimf</b> and <b>virmf</b> read <i>plain.base</i>, and any other name reads the base file by that name. See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details. The invocation name <b>mf-nowin</b> is a case special to Metafont that uses <i>mf.base</i>; see below.</p>
<p><b>Error handling</b></p>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1); Metafont's error recovery is entirely analogous. The environment variable name for the editor is MFEDIT.</p>
<p><b>Online graphics output</b></p>
<p>Unlike TeX, Metafont can show the results of its processing online, as it runs. Metafont can use most modern displays. Chapter 23 of <i>The Metafontbook</i> describes what you can do. Metafont uses environment variables to determine which display device to use.</p>
<p>First it looks for a variable MFTERM; if MFTERM is not set, and DISPLAY is set, the Metafont window support for X is used. (DISPLAY must be set to a valid X server specification, as usual.) If neither MFTERM nor DISPLAY is set, TERM is used to guess the window support to use. If it can't find any of these, you get no online output.</p>
<p>The supported values for MFTERM and TERM are listed at https://tug.org/texinfohtml/web2c.html#Online-Metafont-graphics. Since they are mostly old and rarely used, and not enabled by default in TeX Live, the list is not repeated here.</p>
<p>The two Kpathsea configuration variables <i>screen_width</i> and <i>screen_depth</i> define the width and height of the window used by Metafont. They can be set in the environment or a Kpathsea configuration file (https://tug.org/texinfohtml/kpathsea.html#Path-sources). They default to 1664 and 1200, respectively.</p>
<p>By default, TeX Live is distributed with two Metafont binaries, <b>mf</b> and <b>mf-nowin</b>. The <b>mf</b> binary supports graphics, while the <b>mf-nowin</b> binary does not. The <b>mf-nowin</b> binary is used by scripts like <b><a href="/docs/linux/man/1-mktexpk/">mktexpk</a></b>(1), where graphics support is a nuisance rather than something helpful.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for both details of command-line parsing and the options available (apart from the TeX-specific ones). The only Metafont-specific option name is <b>-base</b>, which is entirely analogous to TeX's <b>-format</b>.</p> <h2>ENVIRONMENT</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for general information and more details. The terse descriptions here are just a hint. There are many more environment variables that can affect the path searching behavior.	</p>
<dl> 
<dt><b>TEXMFOUTPUT</b></dt> 
<dd>If set, Metafont attempts to put its output files here, if they cannot be put in the current directory.</dd> 
<dt><b>MFINPUTS</b></dt> 
<dd>Search path for <i>input</i> files.</dd> 
<dt><b>MFEDIT</b></dt> 
<dd>Command template for switching to editor.</dd> 
<dt><b>MFTERM</b></dt> 
<dd>Determines the online graphics display. See above.</dd> 
<dt><b>screen_width, screen_depth</b></dt> 
<dd>Width and height of online graphics window.</dd>
</dl> <h2>FONT UTILITIES</h2>
<p>Here is a selection of the core utility programs that accompany Metafont:</p>
<dl> 
<dt><b>gftopk</b></dt> 
<dd>Takes a <i>gf</i> file and produces a smaller <i>pk</i> font file.</dd> 
<dt><b>gftodvi</b></dt> 
<dd>Produces proof sheets for fonts.</dd> 
<dt><b>gftype</b></dt> 
<dd>Displays the contents of a <i>gf</i> file in mnemonics and/or images.</dd> 
<dt><b>pktype</b></dt> 
<dd>Mnemonically displays the contents of a <i>pk</i> file.</dd> 
<dt><b>mft</b></dt> 
<dd>Formats a source file as shown in <i>Computer Modern Typefaces</i>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$TEXMFMAIN/metafont/base/plain.mf</i></dt> 
<dd>The standard base.</dd> 
<dt><i>$TEXMFMAIN/metafont/misc/modes.mf</i></dt> 
<dd>A file of <i>mode_def</i>s for many devices. See https://ctan.org/pkg/modes.</dd> 
<dt><i>*.base</i></dt> 
<dd>Predigested Metafont base files.</dd> 
<dt><i>mf.pool</i></dt> 
<dd>Encoded text of Metafont's messages.</dd>
</dl> <h2>BUGS</h2>
<p>Knuth still accepts new bug reports for Metafont, but only reviews them every several years. For a list of submitted reports and other information: https://tug.org/texmfbug.</p> <h2>HEALTH WARNING</h2>
<p>From <i>The Metafontbook</i>: ``Type design can be hazardous to your other interests. Once you get hooked, you will develop intense feelings about letterforms; the medium will intrude on the messages that you read. And you will perpetually be thinking of improvements to the fonts that you see everywhere, especially those of your own design.''</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gftopk/">gftopk</a></b>(1), <b><a href="/docs/linux/man/1-gftodvi/">gftodvi</a></b>(1), <b><a href="/docs/linux/man/1-gftype/">gftype</a></b>(1), <b><a href="/docs/linux/man/1-mft/">mft</a></b>(1), <b><a href="/docs/linux/man/1-pktogf/">pktogf</a></b>(1), <b><a href="/docs/linux/man/1-pltotf/">pltotf</a></b>(1), <b><a href="/docs/linux/man/1-tftopl/">tftopl</a></b>(1). <br/> <b><a href="/docs/linux/man/1-mktexmf/">mktexmf</a></b>(1), <b><a href="/docs/linux/man/1-mktexpk/">mktexpk</a></b>(1), <b><a href="/docs/linux/man/1-mktextfm/">mktextfm</a></b>(1). <br/> <b><a href="/docs/linux/man/1-mpost/">mpost</a></b>(1), <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1).</p>
<p>Donald E. Knuth, <i>The Metafontbook</i> (Volume C of <i>Computers &amp; Typesetting</i>). <br/> Donald E. Knuth, <i>Metafont: The Program</i> (Volume D of <i>Computers &amp; Typesetting</i>). <br/> Donald E. Knuth, <i>Computer Modern Typefaces</i> (Volume E of <i>Computers &amp; Typesetting</i>). <br/>
</p>
<p>Some online information: <br/> Metafont for beginners, by Geoffrey Tobin: https://ctan.org/pkg/metafont-beginners <br/> Metafont font implementations (nearly all descend from Computer Modern): https://ctan.org/topic/font-mf</p>
<p>TeX Live web pages: https://tug.org/texlive <br/> Web2C Texinfo manual and web page: https://tug.org/web2c <br/> Kpathsea Texinfo manual and web page: https://tug.org/kpathsea <br/> Sources for the TeX-world literate programs, as pdf: https://ctan.org/pkg/knuth-pdf</p>
<p><i>TUGboat</i> (the journal of the TeX Users Group, submissions welcome): https://tug.org/TUGboat/ <br/> Particularly the <i>Fonts</i> topic: https://tug.org/TUGboat/Contents/listkeyword.html#CatTAGFonts</p> <h2>AUTHORS</h2>
<p>Metafont was created by Donald E. Knuth, who implemented it using his WEB system for Pascal programs. It was originally ported to Unix by Paul Richards at the University of Illinois at Urbana-Champaign. The version now included in TeX Live, the current Unix TeX distribution, is generated by the Web2C system originally written by Tomas Rokicki and Tim Morgan. This man page was originally written by Pierre MacKay.</p>
<p>Bug reports in Metafont (exceedingly rare): https://tug.org/texmfbug <br/> Public mailing list for implementation questions and reports: https://lists.tug.org/tex-k <br/> Public discussion list for all things Metafont (and TeX): https://lists.tug.org/texhax</p>
