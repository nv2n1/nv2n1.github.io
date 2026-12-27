---
title: "picttoppm(1)"
name: "picttoppm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picttoppm/"
description: "picttoppm – convert a Macintosh PICT file to a PPM"
---

<p>picttoppm – convert a Macintosh PICT file to a PPM</p>
 <h2>SYNOPSIS</h2>
<p>picttoppm</p><p>[-verbose=n]</p><p>[-fullres]</p><p>[-noheader]</p><p>[-quickdraw] [-fontdir file]</p><p>[pictfile]</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>picttoppm</b> reads a PICT file (version 1 or 2) and outputs a PPM image.</p>
<p>PICT is an image format that was developed by Apple Computer in 1984 as the native format for Macintosh graphics. A PICT image is encoded in QuickDraw commands. The PICT format is a meta-format that can be used for both bitmap images and vector images. PICT is also known as &quot;Macintosh Picture&quot; format, or the QuickDraw Picture format.</p>
<p>PICT files are primarily used to exchange graphics between various Macintosh applications.</p>
<p>In MacOS X, PDF replaces PICT as the main graphics format.</p>
 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see Common Options ), <b>picttoppm</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-fontdir </b><i>file</i></dt> 
<dd>Make the list of BDF fonts in <i>file</i> available for use by <b>picttoppm</b> when drawing text. See below for the format of the fontdir file. This is in addition to the built-in fonts and those in the file <b>fontdir</b>.  </dd> 
<dt><b>-fullres</b></dt> 
<dd>Force any images in the PICT file to be output with at least their full resolution. A PICT file may indicate that a contained image is to be scaled down before output. This option forces images to retain their sizes and prevent information loss. This option disables all PICT operations except images.  </dd> 
<dt><b>-noheader</b></dt> 
<dd>Do not assume the first 512 bytes of the file are a header. All PICT files have such a header, but this is useful when you have PICT data that was not stored in the data fork of a PICT file.  </dd> 
<dt><b>-quickdraw</b></dt> 
<dd>Execute only pure quickdraw operations. In particular, turn off the interpretation of special PostScript printer operations.  </dd> 
<dt><b>-verbose=</b><i>n</i></dt> 
<dd>Print a whole bunch of information about the PICT file and the conversion process that only <b>picttoppm</b> hackers really care about. <p><i>n</i> is the verbosity level, 0-2.</p> <p>Before Netpbm 10.98 (March 2022), this option is a flag option that you specify multiple times to specify increasing verbosity.</p>    </dd>
</dl> <h2>LIMITATIONS</h2>
<p>The PICT file format is a general drawing format. <b>picttoppm</b> does not recognize all the drawing commands, but it does fully implement all image commands and mostly implements line, rectangle, polygon and text drawing. It is useful for converting scanned images and some drawing conversion.</p>
<p>With <b>-fullres</b>, <b>picttoppm</b> ignores text drawing commands. Beginning in Netpbm 10.45 (December 2008), it issues a warning message when it omits text for this reason.</p>
 <h2>FONTS</h2>
<p>Some of the information in a PICT file is text, with a number indicating the font in which the text is supposed to rendered. <b>picttoppm</b> has one built-in font, but you can add others by directing <b>picttoppm</b> to BDF font files, which you do with font directory files.</p>
<p><b>picttoppm</b> automatically uses the file named <b>fontdir</b> in the current directory, if it exists. You may specify an additional font directory file with the <b>-fontdir</b> option.</p>
<p>Obviously the font definitions are strongly related to the Macintosh. You can find more font numbers and information about fonts in Macintosh documentation.</p>
 <h3>Font Directory File Format</h3>
<p>Each line in the file is either a comment or font information. A comment begins with <b>#</b>. The font information consists of 4 whitespace separated fields. The first is the font number, the second is the font size in pixels, the third is the font style and the fourth is the name of a BDF file containing the font. The BDF format is defined by the X Window System and is beyond the scope of this document.</p>
<p>The font number indicates the type face. Here is a list of known font numbers and their faces.</p>

<dl> 
<dt>0</dt> 
<dd>Chicago</dd> 
<dt>1</dt> 
<dd>application font</dd> 
<dt>2</dt> 
<dd>New York</dd> 
<dt>3</dt> 
<dd>Geneva</dd> 
<dt>4</dt> 
<dd>Monaco</dd> 
<dt>5</dt> 
<dd>Venice</dd> 
<dt>6</dt> 
<dd>London</dd> 
<dt>7</dt> 
<dd>Athens</dd> 
<dt>8</dt> 
<dd>San Franciso</dd> 
<dt>9</dt> 
<dd>Toronto</dd> 
<dt>11</dt> 
<dd>Cairo</dd> 
<dt>12</dt> 
<dd>Los Angeles</dd> 
<dt>20</dt> 
<dd>Times Roman</dd> 
<dt>21</dt> 
<dd>Helvetica</dd> 
<dt>22</dt> 
<dd>Courier</dd> 
<dt>23</dt> 
<dd>Symbol</dd> 
<dt>24</dt> 
<dd>Taliesin  </dd>
</dl>
<p>The font style indicates a variation on the font. Multiple variations may apply to a font and the font style is the sum of the variation numbers which are:</p>

<dl> 
<dt>1</dt> 
<dd>Boldface</dd> 
<dt>2</dt> 
<dd>Italic</dd> 
<dt>4</dt> 
<dd>Underlined</dd> 
<dt>8</dt> 
<dd>Outlined</dd> 
<dt>16</dt> 
<dd>Shadow</dd> 
<dt>32</dt> 
<dd>Condensed</dd> 
<dt>64</dt> 
<dd>Extended    </dd>
</dl> <h2>SEE ALSO</h2>
<p>Inside Macintosh volumes 1 and 5, <b><a href="/docs/linux/man/1-ppmtopict/">ppmtopict</a></b>(1), <b>ppm</b>(1)</p>

 <h2>AUTHOR</h2>
<p>Copyright 1993 George Phillips</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/picttoppm.html</b></dd>
</dl>
