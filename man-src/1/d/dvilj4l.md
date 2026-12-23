---

title: "dvilj4l(1)"
name: "dvilj4l"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvilj4l/"
description: "dvilj4, dvilj4l, dvilj2p, dvilj – convert a TeX DVI file to PCL, for HP LaserJet printers"
---

<p>dvilj4, dvilj4l, dvilj2p, dvilj – convert a TeX DVI file to PCL, for HP LaserJet printers</p> <h2>SYNOPSIS</h2>
<pre><code> dvilj [--Dnumber] [-ccopies] [-dmode] [-D] [-E] [-eoutputfile]
       [-ffrompage] [-g] [-hheaderfile] [-l] [-Mflag] [-mmag] [-ppages]
       [-q] [-r] [-ttopage] [-spagesize] [-v] [-Vmode] [-w] [-xxoff(mm)]
       [-yyoff(mm)] [-Xxoff(dots)] [-Yyoff(dots)] [-z] [filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>dvilj</b> and siblings convert TeX-output &quot;.dvi&quot; files into PCL (the Hewlett-Packard Printer Control Language) commands suitable for printing on a HP LaserJet+, HP LaserJet IIP (using <b>dvilj2p</b>), HP LaserJet 4 (using <b>dvilj4</b>), and fully compatible printers.</p>
<p><b>dvilj4</b> also provides support for the builtin Intellifont and TrueType fonts; TFM and VF files are provided in the distribution. Virtual fonts are not supported directly by <b>dvilj</b>, so you must run <b><a href="/docs/linux/man/1-dvicopy/">dvicopy</a></b>(1) first, or otherwise expand the virtual fonts</p>
<p>All programs are generated from one source file <i>dvi2xx.c</i>. They are usually called via a shell script or as a line printer filter. One such script, <b><a href="/docs/linux/man/1-dvihp/">dvihp</a></b>(1), is included in the distribution. It provides command-line options similar to those of <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--D</b><i>number</i></dt> 
<dd>Debug according to the bits of <i>number</i>; see the <b>kpathsea</b>(3) manual for values. Also turns on general verbosity.</dd> 
<dt><b>-c</b><i>number</i></dt> 
<dd>Print each page <i>number</i> times (including original)</dd> 
<dt><b>-d</b><i>number</i></dt> 
<dd>print in duplex mode. The option <b>-d1</b> means long edge binding, <b>-d2</b> stands for short edge binding. This option is only selectable in <b>dvilj4</b> and <b>dvilj2p</b>.</dd> 
<dt><b>-D</b><i>[-12]</i></dt> 
<dd>Double-sided printing - see below; <b>-D1</b> prints odd sides only, <b>-D2</b> is for even pages, a trailing <b>-</b> suppresses printing of empty padding pages.</dd> 
<dt><b>-E</b></dt> 
<dd>Switch printer into econo mode (<b>dvilj4</b> only).</dd> 
<dt><b>-e</b><i>outfile</i></dt> 
<dd>Send output to <i>outfile</i> instead of the basename of dvi file extended with &quot;.lj&quot;. If outfile is <b>-</b> (as in &quot;-e-&quot;) the output is directed to standard output and can be directly piped into a spooler.</dd> 
<dt><b>-f</b><i>pagenum</i></dt> 
<dd>Print pages with TeX page numbers greater than or equal to <i>pagenum</i>.</dd> 
<dt><b>-g</b></dt> 
<dd><i>Go</i> mode: do not reset printer at start of job.</dd> 
<dt><b>-h</b><i>headerfile</i></dt> 
<dd>Copy <i>headerfile</i> to output before translation of the DVI file. Used to send arbitrary commands to the laserprinter.</dd> 
<dt><b>-l</b></dt> 
<dd>Print output in landscape mode; supported only by <b>dvilj2p</b> and <b>dvilj4</b>.</dd> 
<dt><b>-M</b><i>flag</i></dt> 
<dd>Do (not) call <b><a href="/docs/linux/man/1-mktexpk/">mktexpk</a></b>(1) to generate fonts on demand. <b>-M1</b> and <b>-M</b> are equivalent. <b>-M0</b> enables invoking <b><a href="/docs/linux/man/1-mktexpk/">mktexpk</a></b>(1). (This is the same as in <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1).) The default behavior (i.e., if no <b>-M</b> option is given) is chosen at compile-time; as distributed, mktexpk is enabled.</dd> 
<dt><b>-m</b><i>magnification</i></dt> 
<dd>Specify the magnification to use. The following are available:  <pre>  -m#usermag e.g., #900
  -m0 equivalent to -m#1000
  -mh equivalent to -m#1095
  -m1 equivalent to -m#1200
  -mq equivalent to -m#1250
  -m2 equivalent to -m#1440
  -m3 equivalent to -m#1728
  -m4 equivalent to -m#2074
  -m5 equivalent to -m#2488
    </pre> </dd> 
<dt><b>-p</b><i>pagecount</i></dt> 
<dd>Print <i>pagecount</i> pages after the starting page.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet operation: omit final statistics, etc.</dd> 
<dt><b>-r</b></dt> 
<dd>Toggle page reversal.</dd> 
<dt><b>-s</b><i>pagesize</i></dt> 
<dd>Specify the page size:  <pre>  -s1: Executive (7.25&quot; x 10.5&quot;)
  -s2: Letter (8.5&quot; x 11&quot;)
  -s3: Legal (8.5&quot; x 14&quot;)
  -s6: Ledger (11&quot; x 17&quot;)
  -s25: A5 paper (148mm x 210mm)
  -s26: A4 paper (210mm x 297mm)
  -s27: A3 (297mm x 420mm)
  -s45: JIS B5 paper (182mm x 257mm)
  -s46: JIS B4 paper (250mm x 354mm)
  -s71: Hagaki postcard (100mm x 148mm)
  -s72: Oufuku-Hagaki postcard (200mm x 148mm)
  -s80: Monarch Envelope (3 7/8&quot; x 7 1/2&quot;)
  -s81: Commercial Envelope 10 (4 1/8&quot; x 9 1/2&quot;)
  -s90: International DL (110mm x 220mm)
  -s91: International C5 (162mm x 229mm)
  -s100: International B5 (176mm x 250mm)
    </pre> <p>These values are from the PCL 5 technical reference manual. If the <b>-s</b> commandline option is omitted, no clipping is performed at the bottom of the page. (But printing below the paper bottom should not disturb any correctly behaving PCL printer.) Please remember that the correct paper tray must be installed for selected paper size, so use this option only if you have full control over your print destination.</p> </dd> 
<dt><b>-t</b><i>pagenum</i></dt> 
<dd>Print pages with TeX page numbers less than or equal to <i>pagenum</i>.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode: list fonts used, etc.</dd> 
<dt><b>-V</b><i>mode</i></dt> 
<dd>Compatibility mode. As <i>mode</i>, use &quot;K&quot; for Kyocera, &quot;B&quot; for Brother, 6 for LJ6 printers.</dd> 
<dt><b>-w</b></dt> 
<dd>Omit warnings.</dd> 
<dt><b>-x</b><i>offset</i></dt> 
<dd>Global x-offset in mm on output page relative to 1 inch/1 inch origin.</dd> 
<dt><b>-y</b><i>offset</i></dt> 
<dd>Global y-offset in mm on output page relative to 1 inch/1 inch origin.</dd> 
<dt><b>-X</b><i>offset</i></dt> 
<dd>Global x-offset in dots on output page (overrides 1 inch/1 inch origin).</dd> 
<dt><b>-Y</b><i>offset</i></dt> 
<dd>Global y-offset in dots on output page (overrides 1 inch/1 inch origin).</dd> 
<dt><b>-z</b></dt> 
<dd>Print a test page with the page counter at end of job.</dd>
</dl> <h2>OPERANDS</h2>
<p>If no operands are specified a brief usage message is displayed.</p>
<dl> 
<dt><i>filename</i></dt> 
<dd>The DVI file name that shall be converted by <b>dvilj</b>. It must always be seekable. <p>The output file name is constructed from <i>filename</i>. Either an extension &quot;.dvi&quot; is replaced by &quot;.lj&quot;, or the extension &quot;.lj&quot; is appended.</p> <p>If <i>filename</i> is <b>-</b>, the DVI file is read from standard input and the resulting PCL document is written to standard output. (Please remember that the DVI file must be seekable, even if it's stdin.)</p> </dd>
</dl> <h2>SUPPORTED TeX \special COMMANDS</h2>
<p>&quot;\special&quot; commands supported by <b>dvilj</b> have the generic syntax</p>

<pre>  \special{key1=value key1=&quot;value with space&quot;}
  \special{key3 = value key4 = 'note optional spaces around equal sign'}
</pre>
<p>I.e., specials are a sequence of key/value pairs, separated by an equal sign. Spaces around the equal sign are ignored. The value is either a space separated word, or a quoted string. Both double and single quotes can be used, alternatively. There is no support for quoting quote characters in values; if you want both double and single quotes in one value, you're out of luck.</p>
<p>The following key/value combinations are valid:</p>
<dl> 
<dt><b>hpfile</b>=<i>file</i></dt> 
<dd>Insert <i>file</i> at the current position. <i>file</i> is searched with <b>kpathsea</b>(3), see below. <p>The file content must be valid for this printer, i.e., it should contain PCL escape sequences or HP-GL/2 commands. If the file is a graphics file, this typically means that the upper left corner of the graphics is placed at the current position.</p> <p>PCL absolute positioning escape sequences in <i>file</i> are rewritten to be relative positioning commands; the lowest appearing coordinate is used as reference.</p> </dd> 
<dt><b>hpfile_verbatim</b>=<i>file</i></dt> 
<dd>Insert <i>file</i> verbatim at the current position, without any changes of the file content. <i>file</i> is searched with <b>kpathsea</b>(3), see below. <p>This is mostly used to keep absolute positions in PCL files.</p> </dd> 
<dt><b>psfile</b>=<i>file</i> <b>llx</b>=<i>x0</i> <b>lly</b>=<i>y0</i> <b>urx</b>=<i>x1</i> <b>ury</b>=<i>y1</i> <b>rwi</b>=<i>s</i></dt> 
<dd>Convert PostScript file <i>file</i> to HP PCL, by Ghostscript with device &quot;ljetplus&quot;, and insert the resulting graphics file at the current position, rewriting absolute position escape sequences. <i>file</i> is searched with <b>kpathsea</b>(3), see below. <p>The accompanying key/value pairs are mandatory, they can be specified in an arbitrary order. Values <i>x0</i>, <i>x1</i>, <i>y0</i>, <i>y1</i>, and <i>s</i> are integers. (<i>x0</i>,<i>y0</i>) is the lower left corner, (<i>x1</i>,<i>y1</i>) the upper right corner of the image.</p> <p><b>Please note: The specific semantics of this special is not known.</b> In particular, the <b>rwi</b> parameter is some scale factor; but even looking at the source code it is not quite clear what the special's author intended to implement here. In addition, it is unclear what dimensions are used to specify the corners, PostScript points or PCL dots.</p> <p><i>If you happen to know the psfile semantics, or if you spent the work</i> <i>analyzing them, please inform us at tex-k@tug.org, so that we can</i> <i>update this man page with the relevant information.</i></p> </dd> 
<dt><b>dvilj-psfile-syntax</b>=<i>syntax</i></dt> 
<dd>where <i>syntax</i> is either &quot;dvilj&quot; or &quot;ignore&quot;. This is a very crude way to tell the driver what to do with <b>psfile</b> specials. <p>If the value is &quot;ignore&quot;, all <b>psfile</b> specials that are processed afterwards are ignored, until the next <b>dvilj-psfile-syntax</b> special is processed.</p> <p>If the value is &quot;dvilj&quot;, <b>psfiles</b> specials are processed as explained above, until the next <b>dvilj-psfile-syntax</b> special is processed.</p> <p>An obvious, planned, extension is the value &quot;dvips&quot;, but this has not been implemented yet.</p> <p>That special is not as simple as it sounds at first. Since its semantics is defined by processing order, it is only of use if it is placed on the same page as the <b>psfile</b> special. Having it once in a file (e.g., on the first page) does not help if you print just one page of the document -- <b>dvilj</b> does not do prescanning of first-page specials like some other drivers do. (Patches would be welcome, of course.)</p> </dd> 
<dt><b>comment</b>=<i>arbitrary text</i></dt> 
 
<dt><b>comment</b> <i>arbitrary text</i></dt> 
<dd>This causes the rest of the special to be ignored; it may be used to add meta-information to a DVI file. <p>With the first form, the comment may appear anywhere in the special. When it appears first, the processing of this special is terminated and all other text behind is ignored.</p> <p>The second form is a speciality that has been introduced for compatibility with other drivers. If the first keyword of the special is <b>comment</b> and has no value, it is taken as a valid comment syntax, too; the rest of the special is ignored.</p> </dd> 
<dt><b>orientation</b>=<i>po</i></dt> 
<dd>Position the page on the physical paper. The value <i>po</i> may be one of the following values:  <pre>  0  for portrait
  1  for landscape
  2  for reverse portrait
  3  for reverse landscape
    </pre> </dd> 
<dt><b>defpoint</b>=<i>n(x,y)</i></dt> 
<dd>Define the point number <i>n</i>. This point can be referred to later in other special commands to specify areas that shall be filled with some pattern. <i>n</i> must be between 0 and 79. <p><i>x</i> and <i>y</i> are the position of that point and have the form &quot;?pt&quot; where &quot;?&quot; is a floating point number. The positions are relative to the DVI page origin; i.e., coordinates increase moving right and down, the point of origin is (1in,1in) in the upper left corner, altered by options <b>-x</b>, <b>-y</b>, <b>-X</b>, and <b>-Y</b>, but not by \hoffset and \voffset.</p> <p><i>x</i> and <i>y</i> can be omitted, i.e., the values 3 or &quot;4(,)&quot; are valid. Then the current page position is used as position for point <i>n</i>.</p> </dd> 
<dt><b>resetpoints</b>=&quot;all&quot;</dt> 
<dd>This undefines all points again.</dd> 
<dt><b>gray</b>=<i>gray_scale</i></dt> 
 
<dt><b>grey</b>=<i>gray_scale</i></dt> 
<dd>This sets the fill mode for the next <b>fill</b> special, the area will be filled with gray color. (<b>grey</b> is an alias for <b>gray</b>.) Any pattern specification is reset. <p><i>gray_scale</i> is the percentage of gray that shall be used here; with 0 meaning white and 100 meaning black.</p> <p>Caveat: That special is actually a misnomer. PCL names these gray scales <i>shading patterns</i> and they are created by placing dots in the area. The gray scale selects how far spread the dots are. In the lower ranges, this doesn't look very gray on close sight, but more like a dotted background. Furthermore, the gray scales are not as fine-grained as the value range 0..100 might make you believe. In reality, there are only 8 different gray patterns available:</p>  <pre>   1 -  2%
   3 - 10%
  11 - 20%
  21 - 35%
  36 - 55%
  56 - 80%
  81 - 99%
  100%
    </pre> <p>One of these patterns is selected according to the <i>gray_scale</i> value.</p> </dd> 
<dt><b>pattern</b>=<i>pat</i></dt> 
<dd>This sets the fill mode for the next <b>fill</b> special, the area will be filled with a pattern. Any gray color specification is reset. <p><i>pat</i> is one of the following values:</p>  <pre>  1  horizontal lines
  2  vertical lines
  3  diagonal lines, from lower left corner to upper right corner
  4  diagonal lines, from upper right corner to lower left corner
  5  crossed lines, vertically
  6  crossed lines, diagonally
    </pre> </dd> 
<dt><b>fill</b>=<i>a/b</i></dt> 
<dd>Fill the area between the points <i>a</i> and <i>b</i>, according to the current fill mode. <p>Point <i>a</i> <b>must</b> be the upper left corner and point <i>b</i> <b>must</b> be the lower left corner of the rectangle. Otherwise the result is garbage.</p> <p>The default fill mode is 10% gray color filling.</p> </dd> 
<dt><i>filename</i></dt> 
<dd>This is a legacy special, its use is depreciated. If the special is just one word that names an existing file, that file is verbatim included. Contrary to other file inclusion means, the file is not searched with <b>kpathsea</b>(3). <i>You are not supposed to use this special</i> <i>and we won't fix any problems with it.</i></dd>
</dl>
<p>It should be noted that the special parser does sometimes accept constructs that are not valid as in the documentation above. Then, the output is most often damaged in some way.</p> <h3>Searching for Included Files</h3>
<p>Proper file include specials search the file with <b>kpathsea</b>(3). The search path is configured by variable &quot;DVILJINPUTS&quot; and, if the file is not found in that search path, by variable &quot;TEXINPUTS&quot;.</p>
<p>Search via &quot;DVILJINPUTS&quot; covers the use case that one has common site-wide graphics that shall be included in documents, e.g., scanned signatures. Search via &quot;TEXINPUTS&quot; covers the use case that one has graphics as part of ones current document.</p>
<p>&quot;dvilj&quot; is used as the &quot;.PROGRAM&quot; name in <i>texmf.cnf</i>, for all driver variants, independent of the actual program name.</p> <h3>Unknown Specials and &quot;TEX_HUSH&quot; configuration</h3>
<p><b>Kpathsea</b>(3) has the concept of warning suppression with the configuration variable &quot;TEX_HUSH&quot;, please refer to its Info node <i>TeX support / Suppressing warnings</i>. That variable holds a colon-separated identifiers that specifies the to-be-suppressed warnings.</p>
<p>If &quot;special&quot; is among the listed values, <b>dvilj</b> does not output warnings any more about specials that it doesn't know about. But if there is a recognized special and if that special has an invalid parameter, then a warning is output nevertheless, independent of the content of &quot;TEX_HUSH&quot;.</p> <h2>DOUBLE PAGE PRINTING</h2>
<p>If the printer has a duplex unit installed, duplex printing can be demanded with the <b>-d</b> option.</p>
<p>Otherwise, the command line option <b>-D</b> causes the printer to print in doublepage mode, that is, roughly speaking, printing first the even pages and then the odd pages of a document. If <b>-D</b> is used to print both even and odd pages (<b>-D</b> is used without the optional 1 or 2) the following will happen after half of the pages is printed: LJ: the printer stops, shows message &quot;FEED&quot; and switches on manual feed led. The printer continues when either the printed pages are fed into the manual page feeder, or the operator pushes the continue button (after placing first the printed pages into the paper tray).</p>
<p>If <b>-D1</b> was specified only odd pages will be printed, <b>-D2</b> can be used for even pages. A trailing &quot;-&quot; (as in <b>-D-</b>, <b>-D1-</b> or <b>-D2-</b>) suppresses printing of empty pages which are generated for padding otherwise.</p>
<p>The driver allows the <b>-D</b> option for both print-directions (front-to-back or back-to-front printing). It tries to be clever in certain cases: when a document has an odd number of pages it inserts in the right place an empty page when a document starts with page 0 the driver inserts an empty page after the 0-page when a piece of a document is printed that starts with an even page-number it prints this page at the backside of the first page to ensure that the odd sides are always on the frontside. The 0-page is treated like an odd page.</p>
<p>The doubleside option works for all LJs, not only for the new D model with does doubleside-printing (actually, I don't know whether it makes much sense on the new LJ II D at all).</p>
<p>Caveat on the doubleside-option: When it is used frequently or on very large files, it might become necessary to clean the printer much more frequently.</p>
<p>The command line option <b>-p</b><i>X</i> can be used to abort printing after the output of <i>X</i> pages (can lead to strange results together with <b>-D</b>). I personally dislike this option. The secure way of printing a part of a document is using <b>-f</b> (from) and <b>-t</b> (to).</p> <h2>ENVIRONMENT</h2>
<p><b>dvilj</b> uses the same environment variables and algorithms for finding font files as TeX and its friends do. See the documentation for the <b>kpathsea</b>(3) library for details. (Repeating it here is too cumbersome.)</p>
<dl> 
<dt>&quot;DVILJFONTS&quot;</dt> 
<dd>If set, overrides all other font paths.</dd> 
<dt>&quot;DVILJMAKEPK&quot;</dt> 
<dd>If set, overrides <b><a href="/docs/linux/man/1-mktexpk/">mktexpk</a></b>(1) as the name of the command to execute to create a PK file if one isn't found.</dd> 
<dt>&quot;DVILJSIZES&quot;</dt> 
<dd>May be set to indicate which sizes of fonts are available. It should consist of a list of numbers separated by colons. If the list begins with a colon, the system default sizes are used, as well. Sizes are expressed in dots per inch; decimals may be used for &quot;pxl&quot; files: for example, a 300 dots per inch file magnified by half a step comes out to 1643 dots per five inches, which should be encoded as 328.6. <b>dvilj</b> tries the actual size of the font before trying any of the given sizes.</dd> 
<dt>&quot;DVILJINPUTS&quot;</dt> 
<dd>Primary search path for include files.</dd> 
<dt>&quot;TEXINPUTS&quot;</dt> 
<dd>Secondary search path for include files.</dd> 
<dt>&quot;TEX_HUSH&quot;</dt> 
<dd>Colon separated list of identifiers that name situations where no warning shall be output. The following identifiers are used:  <pre>  checksum  suppress mismatched font checksum warnings
  readable  suppress warnings about unreadable files
  special   suppress warnings about unknown specials
  all       suppress all warning classes above
  none      suppress no warnings
    </pre> </dd> 
<dt>&quot;KPATHSEA_DEBUG&quot;</dt> 
<dd>Trace <b>kpathsea</b>(3) lookups; set to -1 for complete tracing.</dd> 
<dt>&quot;GS_PATH&quot;</dt> 
<dd>On Windows, this may be the path to Ghostscript; there the default is <i>gswin32c.exe</i>. <p>On Unix, this environment variable is not used. Ghostscript is called as <b><a href="/docs/linux/man/1-gs/">gs</a></b>(1) and must be found over $PATH.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dvihp/">dvihp</a></b>(1), <b><a href="/docs/linux/man/1-dvicopy/">dvicopy</a></b>(1), <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1), <b><a href="/docs/linux/man/1-xdvi/">xdvi</a></b>(1), <b><a href="/docs/linux/man/1-mktexpk/">mktexpk</a></b>(1), <b><a href="/docs/linux/man/1-gs/">gs</a></b>(1), <b>kpathsea</b>(3)</p>
<p>Email bug reports to tex-k@tug.org.</p>
<p>Source is at &lt;http://mirror.ctan.org/dviware/dviljk/&gt;; but for compilation the texk build environment is needed, from &lt;svn://tug.org/texlive/*/Build/source&gt;.</p>
<p>As of July 2007, PCL reference documentation is found at HP's Web site at &lt;http://h20000.www2.hp.com/bizsupport/TechSupport/Document.jsp?objectID=bpl04568&gt;. At the end of that page are links to reference manuals for PCL and PJL.</p>
<p>In case that page is changed, here are the URLs of these documents. All have the form &lt;http://h20000.www2.hp.com/bc/docs/support/SupportManual/bpl&lt;ID&gt;/bpl&lt;ID&gt;.pdf&gt;, where &quot;&lt;ID&gt;&quot; is the following document ID:</p>
<dl> 
<dt><b>13205</b></dt> 
<dd>PCL 5 Technical Quick Reference Guide. This is the 1st thing to look up if you have questions about PCL escape sequences.</dd> 
<dt><b>13210</b> and <b>13211</b></dt> 
<dd>PCL 5 Technical Reference Manual (part I and II). This is the fully detailed explanation that you need to look up if you don't understand how the printer works. Part I is the actual manual, part II explains HP-GL/2 and has overall tips.</dd> 
<dt><b>13208</b> and <b>13207</b></dt> 
<dd>PJL Technical Reference Manual (and addendum)</dd> 
<dt><b>13212</b></dt> 
<dd>PCL 5 Color Manual. This explains color specials for the newer HP printers. (Not of much use today; for practical purposes we would need to add color specials to <b>dvilj</b> first.)</dd> 
<dt><b>13206</b> and <b>13209</b></dt> 
<dd>Comparison Guide (and addendum) that documents which PCL escape sequences are supported on which HP printers.</dd>
</dl> <h2>AUTHOR</h2>
<p>dvi2xx by Gustaf Neumann, Wirtschaftsuniversitaet Wien.</p>
<p>dviljk fork by Karl Berry.</p>
<p>Joachim Schrod &lt;jschrod@acm.org&gt; supplied security fixes and updated this man page.</p>
<p>dviljk is currently maintained as part of TeX Live.</p> <h2>LICENSE</h2>
<p>dvi2xx is public domain software. dviljk changes are covered by the GNU General Public License.</p>
