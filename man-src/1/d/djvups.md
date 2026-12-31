---

title: "djvups(1)"
name: "djvups"
section: "1"
letter: "d"
url: "/docs/linux/man/1-djvups/"
description: "djvups – Convert DjVu documents to PostScript."
---

<p>djvups – Convert DjVu documents to PostScript.</p>
 <h2>SYNOPSIS</h2>
<pre><code>djvups [options] [djvufile] [outputfile]</code></pre><h2>DESCRIPTION</h2>
<p>This program decodes DjVu file <i>djvufile</i>, and generates a PostScript file named <i>outputfile</i>. The DjVu data is read from the standard input when argument <i>djvufile</i> is not specified or when it is equal to a single dash. Similarly, the output data is written to the standard output when argument <i>outputfile</i> is not specified or equal to a single dash.</p>
<p>PostScript printers have various capabilities. Investigate options <b>-level</b> and <b>-gray</b> for obtaining the best results.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints the list of recognized options.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Displays a progress bar.</dd> 
<dt><b>-page=</b><i>pagespec</i></dt> 
<dd>Specify the document pages to be converted. The page specification <i>pagespec</i> contains one or more comma-separated page ranges. A page range is either a page number, or two page numbers separated by a dash. Specification <b>1-10</b>, for instance, prints pages 1 to 10. Specification <b>1,3,99999-4</b> prints pages 1 and 3, followed by all the document pages in reverse order up to page 4.</dd> 
<dt><b>-format=ps</b></dt> 
<dd>Produce a PostScript file. This is the default.</dd> 
<dt><b>-format=eps</b></dt> 
<dd>Produce an Encapsulated PostScript file. Encapsulated PostScript files are suitable for embedding images into other documents. Encapsulated PostScript file can only contain a single page. Setting this option overrides the options <b>-copies</b>, <b>-orientation</b>, <b>-zoom</b>, <b>-cropmarks</b>, and <b>-booklet</b>.</dd> 
<dt><b>-copies=</b><i>n</i></dt> 
<dd>Specify the number of copies to print.</dd> 
<dt><b>-orientation=</b><i>orient</i></dt> 
<dd>Specify whether pages should be printed using the <b>auto</b>, <b>portrait</b>, or <b>landscape</b> orientation.</dd> 
<dt><b>-mode=</b><i>modespec</i></dt> 
<dd>Specify how pages should be decoded. The default mode, <b>color</b>, renders all the layers of the DjVu documents. Mode <b>black</b> only renders the foreground layer mask. This mode does not work with DjVuPhoto images because these files have no foreground layer mask. Modes <b>foreground</b> and <b>background</b> only render the foreground layer or the background layer of a DjVuDocument image.</dd> 
<dt><b>-zoom=</b><i>zoomspec</i></dt> 
<dd>Specify a zoom factor <i>zoomspec</i>. The default zoom factor, <b>auto</b>, scales the image to fit the page. Argument <i>zoomspec</i> also can be a number in range <b>25</b> to <b>2400</b> representing a magnification percentage relative to the original size of the document.</dd> 
<dt><b>-frame=</b><i>yesno</i></dt> 
<dd>Specifying <b>yes</b> causes the generation of a thin gray border representing the boundaries of the document pages. The default is <b>no</b>.</dd> 
<dt><b>-cropmarks=</b><i>yesno</i></dt> 
<dd>Specifying <b>yes</b> causes the generation of crop marks indicating where pages should be cut. The default is <b>no</b>.</dd> 
<dt><b>-level=</b><i>languagelevel</i></dt> 
<dd>Select the language level of the generated PostScript. <i>languagelevel</i>. Valid language levels are <b>1</b>, <b>2</b>, and <b>3</b>. Level <b>3</b> produces the most compact and fast printing PostScript files. Some of these files however require a very modern printer. Level <b>2</b> is the default value. The generated PostScript files are almost as compact and work with all but the oldest PostScript printers. Level <b>1</b> can be used as a last resort option.</dd> 
<dt><b>-color=</b><i>yesno</i></dt> 
<dd>The default value, <b>yes</b>, generates a color PostScript file. Specifying value <b>no</b> converts the image to gray scale. The resulting PostScript file is smaller and marginally more portable.</dd> 
<dt><b>-gray</b></dt> 
<dd>This option is equivalent to option <b>-color=no</b> and is provided for convenience.</dd> 
<dt><b>-colormatch=</b><i>yesno</i></dt> 
<dd>The default value, <b>yes</b>, generates a PostScript file using device independent colors in compliance with the <small>sRGB</small> specification. Modern printers then produce colors that match the original as well as possible. Specifying value <b>no</b> generates a PostScript file using device dependent colors. This is sometimes useful with older printers. You can then use option <b>-gamma</b> to tune the output colors.</dd> 
<dt><b>-gamma=</b><i>gammaspec</i></dt> 
<dd>Specify a gamma correction factor for the device dependent PostScript colors. Argument <i>gammaspec</i> must be in range <b>0.3</b> to <b>5.0</b>. Gamma correction normally pertains to cathodic screens only. It gets meaningful for printers because several models interpret device dependent RGB colors by emulating the color response of a cathodic tube.</dd> 
<dt><b>-booklet=</b><i>opt</i></dt> 
<dd>Turns the booklet printing mode on. The booklet mode prints two pages on each side in a way suitable for making a booklet by folding the sheets. Option <i>opt</i> can take values <b>no</b> for disabling the booklet mode, <b>yes</b> for enabling the recto/verso booklet mode, and <b>recto</b> or <b>verso</b> to print only one side of each sheet.</dd> 
<dt><b>-bookletmax=</b><i>max</i></dt> 
<dd>Specifies the maximal number of pages per booklet. A single printout might then be composed of several booklets. Argument <i>max</i> is rounded up to the next multiple of 4. Specifying <b>0</b> sets no maximal number of pages and ensures that the printout will produce a single booklet. This is the default.</dd> 
<dt><b>-bookletalign=</b><i>align</i></dt> 
<dd>Specifies a positive or negative offset applied to the verso of each sheet. Argument <i>align</i> is expressed in points (one point is 1/72th of an inch, or 0.352 millimeter) This is useful with certain printers to ensure that both recto and verso are properly aligned. The default value is of course <b>0</b>.</dd> 
<dt><b>-bookletfold=</b><i>base[+incr]</i></dt> 
<dd>Specifies the extra margin left between both pages on a single sheet. The base value <i>base</i> is expressed in points (one point is 1/72th of an inch, or 0.352 millimeter). This margin is incremented for each outer sheet by value <i>incr</i> expressed in millipoints. The default value is <b>18+200</b>.  </dd>
</dl> <h2>CREDITS</h2>
<p>This program was written by Léon Bottou &lt;leonb@users.sourceforge.net&gt;, Andrei Erofeev &lt;andrew_erofeev@yahoo.com&gt;, and Florin Nicsa.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-djvu/">djvu</a></b>(1), <b><a href="/docs/linux/man/1-ddjvu/">ddjvu</a></b>(1). <b><a href="/docs/linux/man/1-djview/">djview</a></b>(1)</p>
