---
title: "uniprint(1)"
name: "uniprint"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uniprint/"
description: "uniprint – produce postscript output from Unicode text for printing"
---

<p>uniprint – produce postscript output from Unicode text for printing</p> <h2>SYNOPSIS</h2>
<pre><code>uniprint [ -out output-file ] [ -in input-file ] [ -decode encoding ] [ -printer printer ] [ -L ] [ -media media ] [ -us ] [ -nus ] [ -break ] [ -wrap ] [ -left ] [ -right ] [ -size font-size ] [ -hsize header-font-size ] [ -font font-set ]</code></pre><h2>DESCRIPTION</h2>
<p><b>uniprint</b> is a program from the yudit package. It makes a formatted poscript output that can be saved or directly sent to the printer. The program needs TrueType/OpenType/CFF fonts that have Unicode table in order to operate.</p>
<p>If you are running Linux you most probably have Unicode TrueType/OpenType fonts in /usr/share/fonts directory.</p>
<p>The postcript output contains all information needed to draw glyps. No fonts are needed on the printer side. You may encounter problems with old ghostview or old printers.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-out </b><i>ouput-file</i></dt> 
<dd>Do not sent the output to the printer, put it in the file instead. If the <b>'-'</b> character is specified, send the postscript data to the standard output.</dd> 
<dt><b>-in </b><i>input-file</i></dt> 
<dd>If specified read the document from a file. Read stdin otherwise.</dd> 
<dt><b>-decode </b><i>encoding</i></dt> 
<dd>specifies the encoding of the input text. All encoding methods that are available for <b>uniconv</b> can be used. If not specified encoding is set to utf-8.</dd> 
<dt><b>-printer </b><i>printer</i></dt> 
<dd>Send the postscript output to printer through the 'lpr -P Printer' command.</dd> 
<dt><b>-break </b></dt> 
<dd>option makes this program print a graphical representation of line breaking characters.  </dd> 
<dt><b>-us </b></dt> 
<dd>option turns on uniscribe emulation. For some scripts emulation is turned on by default.  </dd> 
<dt><b>-nus </b></dt> 
<dd>option turns off uniscribe emulation. For some scripts emulation is turned off by default.  </dd> 
<dt><b>-wrap </b></dt> 
<dd>option makes this program do a simplistic line breaking on word boundaries.  </dd> 
<dt><b>-left </b></dt> 
<dd>option sets the embedding of the document to Left.  </dd> 
<dt><b>-right </b></dt> 
<dd>option sets the embedding of the document to Right.  </dd> 
<dt><b>-L </b></dt> 
<dd>Selects landscape printing. The default is portrait.  </dd> 
<dt><b>-media </b><i>media</i></dt> 
<dd>Sets paper size. The default is A4. The following <i>media</i> values are accepted: <i>A3, A4, A5, B4, B5, Executive, Folio, Ledger, Legal, Letter, Quarto, Statement, Tabloid</i>  </dd> 
<dt><b>-size </b><i>font-size</i></dt> 
<dd>sets the size of the font for the text body in <b>points.</b></dd> 
<dt><b>-hsize </b><i>heder-font-size</i></dt> 
<dd>sets the size of the font for the header in <b>points.</b> If zero size is specified, no header is printed.</dd> 
<dt><b>-font </b><i>font-set</i></dt> 
<dd>specifies the font to be used for printing. <p><i>font-set</i> is the filename part of the font, like <b>Arial.ttf</b> or a font set, defined in yudit.properties as yudit.font. For instance <b>Terminal</b> font-set that contains ipag.ttf,unifont.ttf can be used if you have the following property in yudit.properties:</p> <p>yudit.font.Terminal=ipag.ttf,unifont.ttf</p> <p>By default ~/.yudit/fonts, yudit.fontpath and /usr/share/yudit/fonts are searched for font files. This option can be specified multiple times with font file names or only once if a yudit font-set is used.</p> </dd>
</dl> <h2>FILES</h2>
<p>~/.yudit/yudit.properties and /usr/share/yudit/config/yudit.properties have yudit.fontpath and the font-sets defined.</p>
 <h2>SEE ALSO</h2>
<p>uniconv</p> <h2>AUTHOR</h2>
<p>This program was written by gaspar@yudit.org (Gaspar Sinai), based upon the TrueType curve conversion code of <b>ttf2pfa</b> program that was written by Adrew Weeks. Last Updated Tokyo, 5 February, 2023.</p>
