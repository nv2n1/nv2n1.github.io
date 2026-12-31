---

title: "pkfix-helper(1)"
name: "pkfix-helper"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkfix-helper/"
description: "pkfix-helper – preprocess dvips-produced PostScript documents before passing them to pkfix"
---

<p>pkfix-helper – preprocess dvips-produced PostScript documents before passing them to pkfix</p> <h2>SYNOPSIS</h2>
<pre><code>pkfix-helper [--help] [--verbose] [--force=name=fontspec] [--ps=filename.ps] [--tex=filename.tex] [--cache=filename] [--include=fontspec] [--exclude=regexp] [--keep=fontspec] [--quiet] [--no-repeats] [--spp=number] [input.ps [output.ps]]</code></pre><h2>DESCRIPTION</h2> <h3>Motivation</h3>
<p>PostScript documents created with old versions of <b>dvips</b> almost invariably utilize bitmapped (PostScript Type 3) fonts. The problem with bitmapped fonts is that they target a specific device resolution; a PostScript file produced using 300 DPI fonts will look grainy on a 600 DPI printer. Even worse, <i>all</i> bitmapped fonts look grainy when zoomed in on screen. The solution is to use vector (PostScript Type 1) fonts, which are resolution-independent and appear crisp at any size or scale.</p>
<p>While it is no longer difficult to configure <b>dvips</b> to use vector fonts, it is not always possible to rerun <b>dvips</b> on an old <i>.dvi</i> file. The <i>.dvi</i> file and document source may have been lost; or, the source may no longer compile because packages it depends upon may no longer be available.</p>
<p>Heiko Oberdiek's <b>pkfix</b> script replaces bitmapped fonts in <b>dvips</b>-produced PostScript files with the corresponding vector fonts. It works by parsing the PostScript comments with which <b>dvips</b> surrounds bitmapped-font definitions. For example, a font definition beginning with the comment &quot;%DVIPSBitmapFont: Fi cmss10 11 28&quot; and ending with a matching %EndDVIPSBitmapFont is known to define font &quot;Fi&quot; as &quot;cmss10&quot; (Computer Modern Sans Serif at a design size of 10 points) scaled to 11 points. Only the 28 characters actually used by the document are defined. <b>pkfix</b> then replaces the font definition with one that defines &quot;Fi&quot; using the same set of characters but taken from the <i>cmss10.pfb</i> vector font file.</p>
<p>Unfortunately, <b>pkfix</b> works only with versions of <b>dvips</b> newer than v5.58 (ca. 1996). Naturally, the older a PostScript document, the less likely its sources still exist and can still be recompiled. Older versions of <b>dvips</b> lack %DVIPSBitmapFont comments and various other PostScript comments on which <b>pkfix</b> relies. Without PostScript comments to guide it, <b>pkfix</b> is unable to determine which vector fonts correspond with which bitmapped fonts.</p> <h3>Overview</h3>
<p>The <b>pkfix-helper</b> script is a preprocessor for <b>pkfix</b> that attempts to determine the association between each document-font name (e.g., &quot;Fi&quot;) in a PostScript file and the original font (e.g., &quot;cmss10&quot;) and fonts size (e.g., 11 points). It then fabricates the PostScript comments that <b>pkfix</b> expects to see so that <b>pkfix</b> can do its job.</p>
<p><b>pkfix-helper</b> works by comparing every document font against every <i>.tfm</i> font file it knows about (assuming that each such font has a corresponding <i>.pfb</i> vector version) and selecting the best matching <i>.tfm</i> file for every document font. <b>pkfix-helper</b> has access only to the widths of characters and only to those characters actually used in the document. Also, the program recognizes only a limited set of the most popular <i>.tfm</i> files and scaling factors. Consequently, the comparison is imperfect and <b>pkfix-helper</b> may attribute an incorrect font to a given name. Fonts comprising only one or two characters actually used in a document are particularly problematic for <b>pkfix-helper</b> because many fonts may be near-enough matches to fool the problem.</p>
<p><b>pkfix-helper</b> is designed so that a user can guide the font-selection process by manually designating matching fonts. With a modicum of diligence and patience a user can correct any mismatched fonts and help the program provide proper input to <b>pkfix</b>.</p> <h2>OPTIONS</h2>
<p><b>pkfix-helper</b> accepts on the command line the filename of a PostScript document to process (with the default being the standard input device) and the filename of a modified PostScript document to create (with the default being the standard output device). The program also accepts the following command-line options:</p> <h3>Frequently Used Options</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information and exit. The <b>--verbose</b> and <b>--quiet</b> options can be used to increase and decrease the amount of information presented.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase the amount of status information that <b>pkfix-helper</b> displays as it runs. Additional instances of <b>--verbose</b> on the command line further increase the program's verbosity. By default, only major operations are displayed. A single <b>--verbose</b> additionally displays information about individual font comparisons. A second <b>--verbose</b> additionally displays details about some of the program's internal operations.</dd> 
<dt><b>-f</b> <i>name</i>=<i>fontspec</i>, <b>--force</b>=<i>name</i>=<i>fontspec</i></dt> 
<dd>Force <b>pkfix-helper</b> to associate a specific font with a given font name appearing the document. <i>name</i> is a (usually) two-character <b>dvips</b> font name such as &quot;Fa&quot;. <i>fontspec</i> is a font specification that comprises a font name and an optional scale: &quot;<i>font</i> [&quot;@&quot; <i>scale</i>]&quot;. Some examples of <i>fontspec</i>s are &quot;cmmi8&quot; and &quot;cmsy10 @ 1.1X&quot;. <p>An asterisk used in the name of the font (e.g., &quot;cmti*&quot;) will be replaced by all integers from 5 to 17 (&quot;cmti5&quot;, &quot;cmti6&quot;, ..., &quot;cmti17&quot;). The scale can be written as a multiple of the design size (&quot;X&quot;) or as an absolute size in either TeX points (&quot;pt&quot;) or PostScript &quot;big&quot; points (&quot;bp&quot;). Hence, &quot;cmsy8 @ 1.5X&quot;, &quot;cmsy8 @ 12pt&quot;, and &quot;cmsy8 @ 11.96bp&quot; all represent the <i>Computer</i> <i>Modern Math Symbols 8 Point</i> font scaled to 12 TeX points/11.96 PostScript points. Instead of specifying an explicit scale, an asterisk can be used (as in &quot;cmsy8 @ *&quot;) to request that <b>pkfix-helper</b> find the scale that best matches the original font's metrics.</p> <p>The <b>--force</b> option can be specified repeatedly on the command line.</p> </dd> 
<dt><b>-p</b> <i>filename.ps</i>, <b>--ps</b>=<i>filename.ps</i></dt> 
<dd>Create a PostScript file called <i>filename.ps</i> that shows the <b>dvips</b> name and a font sample of every font used by the input document.</dd> 
<dt><b>-t</b> <i>filename.tex</i>, <b>--tex</b>=<i>filename.tex</i></dt> 
<dd>Create a Plain TeX file called <i>filename.tex</i> that shows the <b>dvips</b> name and a font sample of every font that <b>pkfix-helper</b> used in the output document.</dd> 
<dt><b>-k</b> <i>fontspec</i>, <b>--keep</b>=<i>fontspec</i></dt> 
<dd>Do not substitute a vector font for bitmapped font <i>fontspec</i> (&quot;Fa&quot;, &quot;Fb&quot;, etc.). This is useful when converting documents that use obscure bitmapped fonts for which there is no vector equivalent. For example, it was somewhat common in the past to include graphics such as university or corporate logos into a document by converting the bitmapped image into a single-character font and using that font in LaTeX. <b>--keep</b> prevents such fonts from being replaced. The <b>--keep</b> option can be specified repeatedly on the command line.</dd> 
<dt><b>-1</b>, <b>--no-repeats</b></dt> 
<dd>Prevent <b>pkfix-helper</b> from associating the same <i>fontspec</i> with more than one <b>dvips</b> font name.</dd>
</dl> <h3>Less-frequently Used Options</h3>
<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Instruct <b>pkfix-helper</b> to produce no output during its run except for error and warning messages.</dd> 
<dt><b>-C</b> <i>filename</i>, <b>--cache</b>=<i>filename</i></dt> 
<dd>Speed up TFM file processing by caching character metrics into file <i>filename</i>. On some systems it takes a long time to read a TFM file, spawn <i>tftopl</i> to convert it to PL format, and extract from the PL data the metrics for each character. The first time <b>--cache</b> is specified, <b>pkfix-helper</b> proceeds as normal then writes all of the extracted character metrics to <i>filename</i>. On subsequent runs in which <b>--cache</b>=<i>filename</i> is specified, <b>pkfix-helper</b> reads the previously extracted metrics from <i>filename</i>, going through the <i>tftopl</i>-based process only for TFM files that were not previously encountered.</dd> 
<dt><b>-i</b> <i>fontspec</i>, <b>--include</b>=<i>fontspec</i></dt> 
<dd>Add <i>fontspec</i> to the list of font specifications against which <b>pkfix-helper</b> compares <i>every</i> document font. (In contrast, <b>--force</b> designates a font specification to use only for a <i>specific</i> document font.) The <b>--include</b> option can be specified repeatedly on the command line.</dd> 
<dt><b>-x</b> <i>regexp</i>, <b>--exclude</b>=<i>regexp</i></dt> 
<dd>Remove all font specifications matching regular expression <i>regexp</i> from <b>pkfix-helper</b>'s list of known fonts. The <b>--exclude</b> option can be specified repeatedly on the command line.</dd> 
<dt><b>-s</b>, <b>--spp</b></dt> 
<dd>Specify the number of font samples per page to print to the files indicated using the <b>--ps</b> and <b>--tex</b> options. The default value, 25, should work well in most circumstances.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Best match for <i>name</i> is rather poor&quot;</dt> 
<dd>The best font <b>pkfix-helper</b> found for <b>dvips</b> font name <i>name</i> has a mismatch value greater than or equal to 1.0. (The mismatch value is the sum of the squares of the difference between the character widths of a document font and a potential replacement font.) Use the <b>--force</b> option to designate an alternative replacement font or scaling amount.</dd> 
<dt>&quot;<i>name</i> uses characters that don't appear in any candidate font&quot;</dt> 
<dd>None of the fonts considered for a match include all of the characters in font <i>name</i>. The user should use the <b>--force</b> option to inform <b>pkfix-helper</b> which font to use or the <b>--keep</b> option to retain the original, bitmapped font.</dd> 
<dt>&quot;Processing <i>name</i> ... done (<i>font</i> with mismatch=<i>number</i>, tied with <i>font</i>...)&quot;</dt> 
<dd>The best match for <i>name</i> is font <i>font</i>. A perfect match has a <i>number</i> of 0.00000. Worse matches observe larger values. If a tie is reported, this means one or more fonts matched <i>name</i> equally well (i.e., they see the same <i>number</i>). In this case, <b>pkfix-helper</b> selects the qualitatively most likely font as the winner.</dd>
</dl> <h2>EXAMPLES</h2>
<p>For the purpose of the following examples, assume that <i>oldfile.ps</i> is the name of a PostScript file produced by an old version of <b>dvips</b> and utilizing at least one bitmapped font. It's always worth verifying that <b>pkfix</b> can't convert the file on its own:</p>

<pre>    $ pkfix oldfile.ps newfile.ps
    PKFIX 1.3, 2005/02/25 - Copyright (c) 2001, 2005 by Heiko Oberdiek.
    ==&gt; no fonts converted
</pre>
<p>(Alternatively <b>pkfix</b> may issue an error message such as &quot;!!! Error: Parse error (@start parameters)!&quot;.) Only when <b>pkfix</b> can't replace bitmapped fonts with vector fonts is <b>pkfix-helper</b> needed. In its simplest form, <b>pkfix-helper</b> takes the name of an input file (<i>oldfile.ps</i> in this example) and the name of an output file (<i>pkfix-oldfile.ps</i>), which will have the same contents as the input file but serve as suitable input for <b>pkfix</b>:</p>

<pre>    $ pkfix-helper oldfile.ps pkfix-oldfile.ps
    Reading oldfile.ps ... done.
    Number of Type 3 fonts encountered: 10
    Bitmapped fonts are typeset at 600 DPI.
    Finding character widths ... done.
    Reading TFM files ... done (103 TFMs in 193 scaling variations).
    Matching fonts:
        Processing Fi ... done (cmr10 @ 1X, mismatch=0.11683).
        Processing Fa ... done (cmti10 @ 1X, mismatch=0.08892).
        Processing Fb ... done (cmr8 @ 1X, mismatch=0.07133).
        Processing Ff ... done (cmbx12 @ 1.2X, mismatch=0.02948).
        Processing Fh ... done (cmtt10 @ 1X, mismatch=0.06895).
        Processing Fd ... done (cmmi10 @ 1X, mismatch=0.03966).
        Processing Fj ... done (cmbx12 @ 1X, mismatch=0.03972).
        Processing Fe ... done (cmbx10 @ 1X, mismatch=0.00762).
        Processing Fg ... done (cmsy10 @ 1X, mismatch=0.00875).
        Processing Fc ... done (cmr6 @ 1X, mismatch=0.00284).
    $ pkfix pkfix-oldfile.ps newfile.ps
    PKFIX 1.3, 2005/02/25 - Copyright (c) 2001, 2005 by Heiko Oberdiek.
    *** Font conversion: `cmti10' -&gt; `CMTI10'.
    *** Font conversion: `cmr8' -&gt; `CMR8'.
    *** Font conversion: `cmr6' -&gt; `CMR6'.
    *** Font conversion: `cmmi10' -&gt; `CMMI10'.
    *** Font conversion: `cmbx10' -&gt; `CMBX10'.
    *** Font conversion: `cmbx12' -&gt; `CMBX12'.
    *** Font conversion: `cmsy10' -&gt; `CMSY10'.
    *** Font conversion: `cmtt10' -&gt; `CMTT10'.
    *** Font conversion: `cmr10' -&gt; `CMR10'.
    *** Font conversion: `cmbx12' -&gt; `CMBX12'.
    *** Merging font `CMBX12' (2).
    ==&gt; 10 converted fonts.
    ==&gt; 1 merged font.
</pre>
<p>Although <b>pkfix-helper</b> tries to automate as much as possible the font-detection process, some fonts will invariably be incorrectly identified. The program outputs a warning message if it <i>knows</i> a match is bad but the lack of a warning message does not necessarily indicate that <b>pkfix-helper</b> did a good job. It is therefore strongly recommended that the user produce &quot;before&quot; and &quot;after&quot; font sheets:</p>

<pre>    $ pkfix-helper -q oldfile.ps pkfix-oldfile.ps \
      --ps=oldfonts.ps --tex=newfonts.tex
    $ tex newfonts.tex
    This is TeX, Version 3.14159 (Web2C 7.4.5)
    (./newfonts.tex [1] )
    Output written on newfonts.dvi (1 page, 1292 bytes).
    Transcript written on newfonts.log.
    $ dvips newfonts.dvi -o newfonts.ps
    This is dvips(k) 5.92b Copyright 2002 Radical Eye Software (www.radicaleye.com)
    ' TeX output 2006.06.11:1636' -&gt; newfonts.ps
    &lt;texc.pro&gt;&lt;8r.enc&gt;&lt;texps.pro&gt;. &lt;cmr6.pfb&gt;&lt;cmsy10.pfb&gt;&lt;cmbx10.pfb&gt;&lt;cmbx12.pfb&gt;
    &lt;cmmi10.pfb&gt;&lt;cmtt10.pfb&gt;&lt;cmr8.pfb&gt;&lt;cmti10.pfb&gt;&lt;cmr10.pfb&gt;[1]
</pre>
<p>After running the preceding commands, <i>oldfonts.ps</i> shows samples of the fonts in <i>oldfile.ps</i> and <i>newfonts.ps</i> shows samples of the replacement fonts that <b>pkfix-helper</b> used to produce <i>pkfix-oldfile.ps</i>. Print <i>oldfonts.ps</i> and <i>newfonts.ps</i> and compare them carefully for incorrect fonts and sizes.</p>
<p>Suppose that the choice of &quot;cmbx12 @ 1.2X&quot; for font &quot;Ff&quot; looks wrong; say the characters look taller in <i>oldfonts.ps</i> than in <i>newfonts.ps</i>. This is where the trial-and-error stage begins. Let's hypothesize that &quot;cmb12&quot; is a better match than &quot;cmbx12&quot; but we don't know how much to scale the font. Fortunately, <b>pkfix-helper</b> allows &quot;*&quot; to be used as a scaling factor to tell the program to automatically detect an optimal scaling factor, even if doing so means choosing a nonstandard font size:</p>

<pre>    $ pkfix-helper oldfile.ps pkfix-oldfile.ps --force=&quot;Ff=cmb12 @ *&quot;
    Reading oldfile.ps ... done.
    Number of Type 3 fonts encountered: 10
    Bitmapped fonts are typeset at 600 DPI.
    Finding character widths ... done.
    Reading TFM files ... failed.
    pkfix-helper: Unable to process user-specified TFM file &quot;cmb12&quot;
</pre>
<p>Oops, it looks like we don't have a <i>cmb12.tfm</i> file on our system. Let's try scaling up <i>cmb10.tfm</i> instead:</p>

<pre>    $ pkfix-helper oldfile.ps pkfix-oldfile.ps --force=&quot;Ff=cmb10 @ *&quot;
    Reading oldfile.ps ... done.
    Number of Type 3 fonts encountered: 10
    Bitmapped fonts are typeset at 600 DPI.
    Finding character widths ... done.
    Reading TFM files ... done (103 TFMs in 193 scaling variations).
    Matching fonts:
        Processing Fi ... done (cmr10 @ 1X, mismatch=0.11683).
        Processing Fa ... done (cmti10 @ 1X, mismatch=0.08892).
        Processing Fb ... done (cmr8 @ 1X, mismatch=0.07133).
        Processing Ff ... done (cmb10 @ 1.5X, mismatch=0.00035).
        Processing Fh ... done (cmtt10 @ 1X, mismatch=0.06895).
        Processing Fd ... done (cmmi10 @ 1X, mismatch=0.03966).
        Processing Fj ... done (cmbx12 @ 1X, mismatch=0.03972).
        Processing Fe ... done (cmbx10 @ 1X, mismatch=0.00762).
        Processing Fg ... done (cmsy10 @ 1X, mismatch=0.00875).
        Processing Fc ... done (cmr6 @ 1X, mismatch=0.00284).
</pre>
<p>The match has definitely improved, although 15 pt. is certainly an odd size for a font. Then again, many documents <i>do</i> use nonstandard sizes so this may in fact be correct. The best way to verify is once again to produce, print, and compare a pair of font samples and iterate until all of the fonts look correct. Use one instance of <b>--force</b> for each font you want to alter.</p> <h2>ENVIRONMENT</h2>
<p><b>pkfix-helper</b> honors the following environment variables:</p>
<dl> 
<dt>GS</dt> 
<dd>The name of the Ghostscript interpreter (default: <i>gs</i>)</dd> 
<dt>TFTOPL</dt> 
<dd>The name of a utility for converting <i>.tfm</i> files to <i>.pl</i> files (default: <i>tftopl</i>)</dd>
</dl> <h2>RESTRICTIONS</h2>
<p><b>pkfix-helper</b> works only with PostScript files produced by <b>dvips</b>, not with arbitrary PostScript files. Only bitmapped fonts loaded by <b>dvips</b> can be analyzed, not bitmapped fonts loaded by embedded graphics.</p>
<p><b>pkfix-helper</b> works by comparing character widths, not the actual glyphs. Consequently, it is misled by sets of fonts with similar character widths (at least for those characters used by a given document). As an extreme example, all Computer Modern Teletype fonts of a given design size (e.g., &quot;cmtt10&quot;, &quot;cmsltt10&quot;, and &quot;cmitt10&quot;) use exactly the same widths for all characters. Human assistance is generally needed to guide <b>pkfix-helper</b>'s font-matching procedures, especially for fonts for which relatively few characters appear in the document.</p>
<p>There is an astonishing variety of <b>dvips</b> output. Different versions of the program and different command-line options can result in PostScript files with a completely different structure. <b>pkfix-helper</b> works hard to find font information buried in numerous output-file variants, but it is not uncommon for a PostScript file produced by a sufficiently old version of <b>dvips</b> or with sufficiently obscure command-line options to utterly confuse <b>pkfix-helper</b>. In this case, please send your problematic PostScript files to the author of <b>pkfix-helper</b> (see &quot;AUTHOR&quot; below), who may be able to enhance <b>pkfix-helper</b> to handle them.</p> <h2>NOTES</h2>
<p>Files produced using the <b>--tex</b> option are Plain TeX files and therefore must be compiled with <b>tex</b> (or a variant such as <b>pdftex</b>, <b>luatex</b>, <b>xetex</b>, etc.), <i>not</i> with <b>latex</b>.</p>
<p><b>dvips</b>-produced PostScript files can be structured in sections, demarcated by %DVIPSBeginSection and %DVIPSEndSection. Font names are local to a section. Hence, a font named &quot;Fa&quot; may map to &quot;cmex10&quot; in one section and to &quot;cmmi7&quot; in another. <b>pkfix-helper</b> assigns every font in a multi-section document a unique name by appending a section-number suffix: &quot;Fa_S01&quot;, &quot;Fa_S02&quot;, etc.</p>
<p>Font names are processed in decreasing order of the number of characters they have represented in the document. That is, if the document includes 10 characters from &quot;Fa&quot; and 23 characters from &quot;Fb&quot;, <b>pkfix-helper</b> will process &quot;Fb&quot; before &quot;Fa&quot;.</p> <h2>SEE ALSO</h2>
<p><b>pkfix</b>(1), <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1), <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1), <b><a href="/docs/linux/man/1-gs/">gs</a></b>(1)</p>
<p>PostScript Language Reference, Third Edition. Published by Addison-Wesley, ISBN 0-201-37922-8, &lt;http://www.adobe.com/products/postscript/pdfs/PLRM.pdf&gt;.</p> <h2>AUTHOR</h2>
<p>Scott Pakin, <i>scott+pkfh@pakin.org</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2020, Scott Pakin</p>
<p>This file may be distributed and/or modified under the conditions of the LaTeX Project Public License, either version 1.3c of this license or (at your option) any later version. The latest version of this license is in &lt;http://www.latex-project.org/lppl.txt&gt; and version 1.3c or later is part of all distributions of LaTeX version 2006/05/20 or later.</p>
