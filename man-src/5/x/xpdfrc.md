---
title: "xpdfrc(5)"
name: "xpdfrc"
section: "5"
letter: "x"
url: "/docs/linux/man/5-xpdfrc/"
description: "xpdfrc – configuration file for xpdf (xpopple)"
---

<p>xpdfrc – configuration file for xpdf (xpopple)</p> <h2>DESCRIPTION</h2>
<p>The xpdf program reads a single configuration file. If you have a <i>.xpdfrc</i> file in your home directory, it will be read. Otherwise, a system-wide configuration file will be read from <i>/etc/xpdf/xpdfrc</i>, if it exists. (This is its default location; depending on build options, it may be placed elsewhere.)</p>
<p>The xpdfrc file consists of a series of configuration options, one per line. Blank lines and lines starting with a &quot;#&quot; (comments) are ignored.</p>
<p>Arguments may be quoted, using &quot;double-quote&quot; characters, e.g., for file names that contain spaces.</p>
<p>The following sections list all of the configuration options, sorted into functional groups. There is an examples section at the end.</p>
<p>Note that all settings are case-sensitive; in particular, boolean options are &quot;yes&quot; and &quot;no&quot; (rather than &quot;Yes&quot; or &quot;No&quot;).</p> <h2>INCLUDE FILES</h2>
<dl> 
<dt><b>include</b><i> config-file</i></dt> 
<dd>Includes the specified config file. The effect of this is equivalent to inserting the contents of <i>config-file</i> directly into the parent config file in place of the <i>include</i> command. Config files can be nested arbitrarily deeply.</dd>
</dl> <h2>GENERAL FONT CONFIGURATION</h2>
<dl> 
<dt><b>fontFile</b><i> PDF-font-name font-file</i></dt> 
<dd>Maps a PDF font, <i>PDF-font-name</i>, to a font for display or PostScript output. The font file, <i>font-file</i>, can be any type allowed in a PDF file. This command can be used for 8-bit or 16-bit (CID) fonts.</dd>
</dl> <h2>POSTSCRIPT CONTROL</h2>
<dl> 
<dt><b>psPaperSize</b><i> width height</i></dt> 
<dd>Sets the paper size for PostScript output. The <i>width</i> and <i>height</i> parameters give the paper size in PostScript points (1 point = 1/72 inch).</dd> 
<dt><b>psPaperSize</b> letter | legal | A4 | A3 | match</dt> 
<dd>Sets the paper size for PostScript output to a named size. This can also be set to &quot;match&quot;, which will set the paper size to match the size specified in the PDF file. The default paper size will be retrieved from libpaper (unless xpdf was built without libpaper, in which case the default paper size is &quot;letter&quot;).</dd> 
<dt><b>psImageableArea</b><i> llx lly urx ury</i></dt> 
<dd>Sets the imageable area for PostScript output. The four integers are the coordinates of the lower-left and upper-right corners of the imageable region, specified in points (with the origin being the lower-left corner of the paper). This defaults to the full paper size; the psPaperSize option will reset the imageable area coordinates.</dd> 
<dt><b>psCrop</b> yes | no</dt> 
<dd>If set to &quot;yes&quot;, PostScript output is cropped to the CropBox specified in the PDF file; otherwise no cropping is done. This defaults to &quot;yes&quot;.</dd> 
<dt><b>psExpandSmaller</b> yes | no</dt> 
<dd>If set to &quot;yes&quot;, PDF pages smaller than the PostScript imageable area are expanded to fill the imageable area. Otherwise, no scalling is done on smaller pages. This defaults to &quot;no&quot;.</dd> 
<dt><b>psShrinkLarger</b> yes | no</dt> 
<dd>If set to yes, PDF pages larger than the PostScript imageable area are shrunk to fit the imageable area. Otherwise, no scaling is done on larger pages. This defaults to &quot;yes&quot;.</dd> 
<dt><b>psDuplex</b> yes | no</dt> 
<dd>If set to &quot;yes&quot;, the generated PostScript will set the &quot;Duplex&quot; pagedevice entry. This tells duplex-capable printers to enable duplexing. This defaults to &quot;no&quot;.</dd> 
<dt><b>psLevel</b> level1 | level1sep | level2 | level2sep | level3 | level3Sep</dt> 
<dd>Sets the PostScript level to generate. This defaults to &quot;level2&quot;.</dd> 
<dt><b>psFile</b><i> file-or-command</i></dt> 
<dd>Sets the default PostScript file or print command for xpdf. Commands start with a &quot;|&quot; character; anything else is a file. If the file name or command contains spaces it must be quoted. This defaults to unset, which tells xpdf to generate a name of the form &lt;file&gt;.ps for a PDF file &lt;file&gt;.pdf.</dd>
</dl> <h2>TEXT CONTROL</h2>
<dl> 
<dt><b>textEncoding</b><i> encoding-name</i></dt> 
<dd>Sets the encoding to use for text output. (This can be overridden with the &quot;-enc&quot; switch on the command line.) The <i>encoding-name</i> must be defined with the unicodeMap command (see above). This defaults to &quot;Latin1&quot;.</dd>
</dl> <h2>MISCELLANEOUS SETTINGS</h2>
<dl> 
<dt><b>initialZoom</b> <i>percentage</i> | page | width | height</dt> 
<dd>Sets the initial zoom factor. A number specifies a zoom percentage, where 100 means 72 dpi. You may also specify &quot;page&quot;, to fit the page to the window size, &quot;width&quot;, to fit the page width to the window width, or &quot;height&quot;, to fit the page height to the window height.</dd> 
<dt><b>continuousView</b> yes | no</dt> 
<dd>If set to &quot;yes&quot;, xpdf will start in continuous view mode, i.e., with one vertical screoll bar for the whole document. This defaults to &quot;no&quot;.</dd> 
<dt><b>overprintPreview</b> yes | no</dt> 
<dd>If set to &quot;yes&quot;, generate overprint preview output, honoring the OP/op/OPM settings in the PDF file. Ignored for non-CMYK output. The default value is &quot;no&quot;.</dd> 
<dt><b>launchCommand</b><i> command</i></dt> 
<dd>Sets the command executed when you click on a &quot;launch&quot;-type link. The intent is for the command to be a program/script which determines the file type and runs the appropriate viewer. The command line will consist of the file to be launched, followed by any parameters specified with the link. Do not use &quot;%s&quot; in &quot;command&quot;. By default, this is unset, and Xpdf will simply try to execute the file (after prompting the user).</dd> 
<dt><b>urlCommand</b><i> command</i></dt> 
<dd>Sets the command executed when you click on a URL link. The string &quot;%s&quot; will be replaced with the URL. (See the example below.) This has no default value.</dd> 
<dt><b>movieCommand</b><i> command</i></dt> 
<dd>Sets the command executed when you click on a movie annotation. The string &quot;%s&quot; will be replaced with the movie file name. This has no default value.</dd> 
<dt><b>bind</b><i> modifiers-key context command ...</i></dt> 
<dd>Add a key or mouse button binding. <i>Modifiers</i> can be zero or more of: <pre>    shift-
    ctrl-
    alt-
    </pre> <i>Key</i> can be a regular ASCII character, or any one of: <pre>    space
    tab
    return
    enter
    backspace
    insert
    delete
    home
    end
    pgup
    pgdn
    left / right / up / down        (arrow keys)
    f1 .. f35                       (function keys)
    mousePress1 .. mousePress7      (mouse buttons)
    mouseRelease1 .. mouseRelease7  (mouse buttons)
    </pre> <i>Context</i> is either &quot;any&quot; or a comma-separated combination of: <pre>    fullScreen / window       (full screen mode on/off)
    continuous / singlePage   (continuous mode on/off)
    overLink / offLink        (mouse over link or not)
    scrLockOn / scrLockOff    (scroll lock on/off)
    </pre> The context string can include only one of each pair in the above list. <p><i>Command</i> is an Xpdf command (see the COMMANDS section of the <b><a href="/docs/linux/man/1-xpdf/">xpdf</a></b>(1) man page for details). Multiple commands are separated by whitespace.</p> <p>The bind command replaces any existing binding, but only if it was defined for the exact same modifiers, key, and context. All tokens (modifiers, key, context, commands) are case-sensitive.</p> <p>Example key bindings:</p> <pre>    # bind ctrl-a in any context to the nextPage
    # command
    bind ctrl-a any nextPage
    # bind uppercase B, when in continuous mode
    # with scroll lock on, to the reload command
    # followed by the prevPage command
    bind B continuous,scrLockOn reload prevPage
    </pre> See the <b><a href="/docs/linux/man/1-xpdf/">xpdf</a></b>(1) man page for more examples.</dd> 
<dt><b>unbind</b><i> modifiers-key context</i></dt> 
<dd>Removes a key binding established with the bind command. This is most useful to remove default key bindings before establishing new ones (e.g., if the default key binding is given for &quot;any&quot; context, and you want to create new key bindings for multiple contexts).</dd> 
<dt><b>printCommands</b> yes | no</dt> 
<dd>If set to &quot;yes&quot;, drawing commands are printed as they're executed (useful for debugging). This defaults to &quot;no&quot;.</dd> 
<dt><b>errQuiet</b> yes | no</dt> 
<dd>If set to &quot;yes&quot;, this suppresses all error and warning messages from all of the Xpdf tools. This defaults to &quot;no&quot;.</dd>
</dl> <h2>OBSOLETE CONFIGURATION OPTIONS</h2>
<p>The following options were accepted by earlier versions of Xpdf but are no longer allowed. In most cases, this is because they control rendering options that Poppler does not support, or they were only used by tools other than Xpdf itself.</p>
<dl> 
<dt><b>antialias</b> yes | no</dt> 
<dd>Obsolete. Controlled the use of font anti-aliasing in the PDF rasterizer.</dd> 
<dt><b>antialiasPrinting</b> yes | no</dt> 
<dd>Obsolete. Controlled the use of font anti-aliasing when printing.</dd> 
<dt><b>cidToUnicode</b></dt> 
<dd>Obsolete. Specified a file with the mapping from character collection to Unicode.</dd> 
<dt><b>cMapDir</b><i> registry-ordering dir</i></dt> 
<dd>Obsolete. Specified a search directory for CMaps for a character collection.</dd> 
<dt><b>disableFreeTypeHinting</b> yes | no</dt> 
<dd>Obsolete. Forced FreeType hinting to be disabled.</dd> 
<dt><b>displayCIDFontX</b><i> registry-ordering XLFD encoding-name</i></dt> 
<dd>Obsolete. Mapped a character collection to an X font for display.</dd> 
<dt><b>displayFontX</b><i> PDF-font-name XLFD encoding-name</i></dt> 
<dd>Obsolete. Mapped a PDF font to an X font for display.</dd> 
<dt><b>displayNamedCIDFontX</b><i> PDF-font-name XLFD encoding-name</i></dt> 
<dd>Obsolete. Mapped a PDF CID font to an X font for display.</dd> 
<dt><b>drawAnnotations</b> yes | no</dt> 
<dd>Obsolete. Controlled whether annotations would be drawn or printed.</dd> 
<dt><b>enableFreeType</b> yes | no</dt> 
<dd>Obsolete. Controlled whether FreeType was used for font rasterization.</dd> 
<dt><b>enableT1lib</b> yes | no</dt> 
<dd>Obsolete. Controlled whether t1lib was used for font rasterization.</dd> 
<dt><b>enableXFA</b> yes | no</dt> 
<dd>Obsolete. Controlled whether XFA forms were rendered in place of AcroForms.</dd> 
<dt><b>fontDir</b><i> dir</i></dt> 
<dd>Obsolete. Specified a search directory for font files.</dd> 
<dt><b>fontFileCC</b><i> registry-ordering font-file</i></dt> 
<dd>Obsolete. Mapped a character collection to a font.</dd> 
<dt><b>fontmap</b></dt> 
<dd>Obsolete. From the configuration file format used before Xpdf 1.0.</dd> 
<dt><b>fontpath</b></dt> 
<dd>Obsolete. From the configuration file format used before Xpdf 1.0.</dd> 
<dt><b>freetypeControl</b> none | plain | low | high</dt> 
<dd>Obsolete. Set the type of font rendering for FreeType to use.</dd> 
<dt><b>mapExtTrueTypeFontsViaUnicode</b> yes | no</dt> 
<dd>Obsolete. Controlled how character codes were mapped when using external TrueType fonts.</dd> 
<dt><b>mapNumericCharNames</b> yes | no</dt> 
<dd>Obsolete. Controlled how numeric character names in font subsets were mapped.</dd> 
<dt><b>mapUnknownCharNames</b> yes | no</dt> 
<dd>Obsolete. Controlled how unrecognized glyph names were mapped.</dd> 
<dt><b>minLineWidth</b><i> float</i></dt> 
<dd>Obsolete. Set the minimum line width during rasterization.</dd> 
<dt><b>nameToUnicode</b><i> map-file</i></dt> 
<dd>Obsolete. Specified a file with the mapping from character names to Unicode.</dd> 
<dt><b>psASCIIHex</b> yes | no</dt> 
<dd>Obsolete. Controlled whether the ASCIIHexEncode filter was be used for binary data in PostScript output.</dd> 
<dt><b>psAlwaysRasterize</b> yes | no</dt> 
<dd>Obsolete. Controlled whether all PostScript output would be rasterized.</dd> 
<dt><b>psCenter</b> yes | no</dt> 
<dd>Obsolete. Controlled whether small PDF pages were centered in PostScript output.</dd> 
<dt><b>psEmbedCIDPostScriptFonts</b> yes | no</dt> 
<dd>Obsolete. Prevented embedding of CID PostScript fonts in PostScript output.</dd> 
<dt><b>psEmbedCIDTrueTypeFonts</b> yes | no</dt> 
<dd>Obsolete. Prevented embedding of CID TrueType fonts in PostScript output.</dd> 
<dt><b>psEmbedTrueTypeFonts</b> yes | no</dt> 
<dd>Obsolete. Prevented embedding of TrueType fonts in PostScript output.</dd> 
<dt><b>psEmbedType1Fonts</b> yes | no</dt> 
<dd>Obsolete. Prevented embedding of Type 1 fonts in PostScript output.</dd> 
<dt><b>psFontPassthrough</b> yes | no</dt> 
<dd>Obsolete. Caused 8-bit font names to be passed through to the PostScript output without substitution.</dd> 
<dt><b>psLZW</b> yes | no</dt> 
<dd>Obsolete. Controlled whether the LZWEncode filter was used for lossless compression in PostScript output.</dd> 
<dt><b>psMinLineWidth</b><i> float</i></dt> 
<dd>Obsolete. Set the minimum line width for PostScript output.</dd> 
<dt><b>psOPI</b> yes | no</dt> 
<dd>Obsolete. Generated PostScript OPI comments for all images and forms which have OPI information.</dd> 
<dt><b>psPreload</b> yes | no</dt> 
<dd>Obsolete. Controlled whether forms and images were preloaded in PostScript output.</dd> 
<dt><b>psRasterMono</b> yes | no</dt> 
<dd>Obsolete. Made rasterized pages in PS files monochrome instead of color.</dd> 
<dt><b>psRasterResolution</b><i> float</i></dt> 
<dd>Obsolete. Set the resolution for rasterized pages in PostScript output.</dd> 
<dt><b>psRasterSliceSize</b><i> pixels</i></dt> 
<dd>Obsolete. Set the maximum slice size used in rasterized PostScript output.</dd> 
<dt><b>psResidentFont</b><i> PDF-font-name PS-font-name</i></dt> 
<dd>Obsolete. Indicated additional printer-resident PostScript fonts.</dd> 
<dt><b>psResidentFont16</b><i> PDF-font-name wMode PS-font-name encoding</i></dt> 
<dd>Obsolete. Indicated additional printer-resident PostScript fonts.</dd> 
<dt><b>psResidentFontCC</b><i> registry-ordering wMode PS-font-name encoding</i></dt> 
<dd>Obsolete. Indicated additional printer-resident PostScript fonts.</dd> 
<dt><b>psUncompressPreloadedImages</b> yes | no</dt> 
<dd>Obsolete. Made all preloaded images in PostScript files uncompressed.</dd> 
<dt><b>psUseCropBoxAsPage</b> yes | no</dt> 
<dd>Obsolete. Controlled whether PostScript output treats the CropBox as the page size.</dd> 
<dt><b>screenBlackThreshold</b><i> float</i></dt> 
<dd>Obsolete. Set the black threshold for halftoning.</dd> 
<dt><b>screenDotRadius</b><i> integer</i></dt> 
<dd>Obsolete. Set the halftone screen dot radius.</dd> 
<dt><b>screenGamma</b><i> float</i></dt> 
<dd>Obsolete. Set the halftone screen gamma correction parameter.</dd> 
<dt><b>screenSize</b><i> integer</i></dt> 
<dd>Obsolete. Set the size of the halftone screen threshold matrix.</dd> 
<dt><b>screenType</b> dispersed | clustered | stochasticClustered</dt> 
<dd>Obsolete. Set the halftone screen type when generating 1-bit bitmaps.</dd> 
<dt><b>screenWhiteThreshold</b><i> float</i></dt> 
<dd>Obsolete. Set the white threshold for halftoning.</dd> 
<dt><b>strokeAdjust</b> yes | no</dt> 
<dd>Obsolete. Controlled the use of stroke adjustment during antialiasing.</dd> 
<dt><b>t1libControl</b> none | plain | low | high</dt> 
<dd>Obsolete. Set the type of font rendering for t1lib to use.</dd> 
<dt><b>textEOL</b> unix | dos | mac</dt> 
<dd>Obsolete. Set the end-of-line convention to use for text output.</dd> 
<dt><b>textKeepTinyChars</b> yes | no</dt> 
<dd>Obsolete. Controlled whether very small characters were discarded in text output.</dd> 
<dt><b>textPageBreaks</b> yes | no</dt> 
<dd>Obsolete. Controlled whether page breaks were represented as form feed characters in text output.</dd> 
<dt><b>toUnicodeDir</b><i> dir</i></dt> 
<dd>Obsolete. Specified a search directory for ToUnicode CMaps.</dd> 
<dt><b>unicodeMap</b><i> encoding-name map-file</i></dt> 
<dd>Obsolete. Specified a mapping file from Unicode to a text output encoding.</dd> 
<dt><b>unicodeToUnicode</b><i> font-name-substring map-file</i></dt> 
<dd>Obsolete. Specified a mapping file to work around PDF fonts which have incorrect Unicode information.</dd> 
<dt><b>vectorAntialias</b> yes | no</dt> 
<dd>Obsolete. Controlled anti-aliasing of vector graphics during rasterization.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following is a sample xpdfrc file.</p>
<pre># use the Base-14 Type 1 fonts from ghostscript
fontFile Times-Roman           /usr/local/share/ghostscript/fonts/n021003l.pfb
fontFile Times-Italic          /usr/local/share/ghostscript/fonts/n021023l.pfb
fontFile Times-Bold            /usr/local/share/ghostscript/fonts/n021004l.pfb
fontFile Times-BoldItalic      /usr/local/share/ghostscript/fonts/n021024l.pfb
fontFile Helvetica             /usr/local/share/ghostscript/fonts/n019003l.pfb
fontFile Helvetica-Oblique     /usr/local/share/ghostscript/fonts/n019023l.pfb
fontFile Helvetica-Bold        /usr/local/share/ghostscript/fonts/n019004l.pfb
fontFile Helvetica-BoldOblique /usr/local/share/ghostscript/fonts/n019024l.pfb
fontFile Courier               /usr/local/share/ghostscript/fonts/n022003l.pfb
fontFile Courier-Oblique       /usr/local/share/ghostscript/fonts/n022023l.pfb
fontFile Courier-Bold          /usr/local/share/ghostscript/fonts/n022004l.pfb
fontFile Courier-BoldOblique   /usr/local/share/ghostscript/fonts/n022024l.pfb
fontFile Symbol                /usr/local/share/ghostscript/fonts/s050000l.pfb
fontFile ZapfDingbats          /usr/local/share/ghostscript/fonts/d050000l.pfb
# set some PostScript options
psPaperSize          letter
psDuplex             no
psLevel              level2
psFile               &quot;| lpr -Pprinter5&quot;
# set the text output options
textEncoding UTF-8
# misc options
launchCommand   viewer-script
urlCommand      &quot;netscape -remote 'openURL(%s)'&quot;
</pre> <h2>FILES</h2>
<dl> 
<dt><b>/etc/xpdf/xpdfrc</b></dt> 
<dd>This is the default location for the system-wide configuration file. Depending on build options, it may be placed elsewhere.</dd> 
<dt><b>$HOME/.xpdfrc</b></dt> 
<dd>This is the user's configuration file. If it exists, it will be read in place of the system-wide file.</dd>
</dl> <h2>AUTHORS</h2>
<p>The original Xpdf software and documentation are copyright 1996–2014 Glyph &amp; Cog, LLC. Modifications for Poppler support and further development were done by the Debian and Gentoo Xpdf maintainers, and by xpopple contributors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xpdf/">xpdf</a></b>(1), <b><a href="/docs/linux/man/1-pdftops/">pdftops</a></b>(1), <b><a href="/docs/linux/man/1-pdftotext/">pdftotext</a></b>(1), <b><a href="/docs/linux/man/1-pdftohtml/">pdftohtml</a></b>(1), <b><a href="/docs/linux/man/1-pdfinfo/">pdfinfo</a></b>(1), <b><a href="/docs/linux/man/1-pdffonts/">pdffonts</a></b>(1), <b><a href="/docs/linux/man/1-pdfdetach/">pdfdetach</a></b>(1), <b><a href="/docs/linux/man/1-pdftoppm/">pdftoppm</a></b>(1), <b><a href="/docs/linux/man/1-pdftopng/">pdftopng</a></b>(1), <b><a href="/docs/linux/man/1-pdfimages/">pdfimages</a></b>(1)</p>
