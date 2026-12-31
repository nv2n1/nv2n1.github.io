---

title: "pnm2ppa(1)"
name: "pnm2ppa"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pnm2ppa/"
description: "pnm2ppa – convert portable anymap (PNM) images to HP's PPA printer format."
---

<p>pnm2ppa – convert portable anymap (PNM) images to HP's PPA printer format.</p> <h2>SYNOPSIS</h2>
<pre><code>pnm2ppa [options] [ -i infile ] [ -o outfile ]</code></pre><h2>DESCRIPTION</h2>
<p>Reads portable anymap (PNM) format as input. Binary PNM formats pnmraw = {ppmraw (color pixmap), pgmraw (graymap), and pbmraw (black-and-white bitmap)} are strongly preferred. Output stream can be locally processed by Hewlett-Packard's Printing Performance Architecture (PPA) printers (HP DeskJet 710C, 712C, 720C, 722C, 820C, and 1000C series).</p>
<p>(PNM format output can be produced from PostScript(tm) input by the GhostScript output devices &quot;pbmraw&quot;, &quot;pgmraw&quot; or &quot;ppmraw&quot;, or by &quot;pnmraw&quot;, which will choose one of these formats as appropriate for the document.) <b>pnm2ppa</b> assumes the input resolution is 600dpi (or 300dpi if the command-line option <b>--dpi300</b> is used): input at higher/lower resolutions will result in a correspondingly larger/smaller printed image, provided it is within the printer's allowed size range.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b </b><i>bottommargin</i><i></i></dt> 
<dd>Sets the bottom margin <i>bottommargin</i> in units of 1/600 inches (e.g., <b> -b 150</b> corresponds to 0.25&quot;).  </dd> 
<dt><b>-B </b><i>blackness</i><i></i></dt> 
<dd>Sets the black ink density <i>blackness</i> in drops per pixel (0,1,2,3,4).  </dd> 
<dt><b>--bi</b></dt> 
<dd>Force bidirectional print sweeps.  </dd> 
<dt><b>--bw</b></dt> 
<dd>Disables the color cartridge; will print in grey scale using only the black cartridge.  </dd> 
<dt><b>-d</b></dt> 
<dd>Displays the current configuration.  </dd> 
<dt><b>--dpi300</b></dt> 
<dd>Treat input resolution as 300dpi instead of 600dpi.  </dd> 
<dt><b>--eco</b></dt> 
<dd>Econofast mode: lower print quality that is faster and saves ink.  </dd> 
<dt><b>-f </b><i>configFile</i><i></i></dt> 
<dd>Re-reads configuration from <i>configFile</i> (after initially reading it from /etc/pnm2ppa.conf).  </dd> 
<dt><b>-F </b><i>GammaFile</i><i></i></dt> 
<dd>Overrides reading the color-correction table (Gamma curve) from the default file /etc/pnm2ppa.gamma, and uses <i>GammaFile</i> instead.  </dd> 
<dt><b>--fd</b></dt> 
<dd>Enable fast ordered dithering instead of using the slower, but beautiful, Floyd-Steinberg dithering. (Has no effect in --bw mode.)  </dd> 
<dt><b>-g</b></dt> 
<dd>Prints a page of color intensity samples (for comparison with gamma.ppm data produced by calibrate_ppa). This is part of a <b>color-correction</b> procedure; see COLOR.txt for more details.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Displays program usage.  </dd> 
<dt><b>-i </b><i>infile</i><i></i></dt> 
<dd>Input file <i>infile</i> is either a path to a PPM file, or '-' to indicate stdin (defaults to stdin).  </dd> 
<dt><b>-l </b><i>leftmargin</i><i></i></dt> 
<dd>Sets the left margin <i>leftmargin</i> in units of 1/600 inches (e.g., <b>-l 150</b> corresponds to 0.25&quot;).  </dd> 
<dt><b>--noGamma</b></dt> 
<dd>Switches off any color-correction.  </dd> 
<dt><b>-o </b><i>outfile</i> | - <i></i></dt> 
<dd>Output file <i>outfile</i> is either a path to a file or device, or '-' to indicate stdout (defaults to stdout).  </dd> 
<dt><b>-p</b></dt> 
<dd>Disables the black ink cartridge; i.e., print using only the color ink cartridge, even for printing &quot;black&quot;. This might be useful for printing high-quality color images.  </dd> 
<dt><b>-r </b><i>rightmargin</i><i></i></dt> 
<dd>Sets the right margin <i>rightmargin</i> in units of 1/600 inches (e.g., <b>-r 150</b> corresponds to 0.25&quot;).  </dd> 
<dt><b>-s </b><i>papersize</i><i></i></dt> 
<dd>Sets the default paper size (now used only for color-correction output produced by the <b>-g</b> option). In normal use, pnm2ppa now instead reads the paper dimensions from pnm input file headers, and checks that it is a valid papersize for the given printer model. Possible values for <i>papersize</i> are <b>a4</b> (A4), <b>letter</b> or <b>us</b> (US Letter, 8.5&quot;x11&quot;), <b>legal</b> (US Legal, 8.5&quot;x14&quot;). The default is US Letter.  </dd> 
<dt><b>-t </b><i>topmargin</i><i></i></dt> 
<dd>Sets the top margin <i>topmargin</i> in units of 1/600 inches (ie <b>-t 150</b> corresponds to 0.25&quot;).  </dd> 
<dt><b>--uni</b></dt> 
<dd>Force unidirectional (left to right) print sweeps. Useful if &quot;shearing&quot; is a problem for high quality color images.  </dd> 
<dt><b>-v </b><i>printertype</i><b></b></dt> 
<dd>Selects the printer model. Possible values of <i>printertype</i> are: <b>710</b>, <b>712</b>, <b>720</b>, <b>722</b>, <b>820</b> and <b>1000</b>. The default is the HP DeskJet 7X0 Series (710, 712, 720, 722).  </dd> 
<dt><b>--verbose</b></dt> 
<dd>Displays the program's System Log messages on the standard output, as well.  </dd> 
<dt><b>--version</b></dt> 
<dd>Displays the program's version information.  </dd> 
<dt><b>-x </b><i>xoffset</i><i></i></dt> 
<dd>Sets the x-offset <i>xoffset</i> from the left of the page. Units are 1/600 inches.  </dd> 
<dt><b>-y </b><i>yoffset</i><i></i></dt> 
<dd>Sets the y-offset <i>yoffset</i> from the top of the page. Units are 1/600 inches.   </dd>
</dl> <h2>NOTES</h2>
<p>The default configuration file <i>/etc/pnm2ppa.conf</i> is read in first. Command line arguments then modify the resulting definitions.</p>
<p>The <b>-v</b> option resets all definitions (margins, offsets, etc.) back to the inbuilt defaults for that printer and should be used before subsequent <b>-b</b>, <b>-l</b>, <b>-r</b>, <b>-t</b>, <b>-x</b> and <b>-y</b> arguments.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-pnm/">pnm</a>(5), <a href="/docs/linux/man/5-ppm/">ppm</a>(5), <a href="/docs/linux/man/5-pbm/">pbm</a>(5)</p>
 <h2>FILES</h2>
<dl> 
<dt><b></b><i>/etc/pnm2ppa.conf</i><i></i></dt> 
<dd>Default configuration file.  </dd> 
<dt><b></b><i>/etc/pnm2ppa.gamma</i><i></i></dt> 
<dd>Default Gamma (color-correction) file.  </dd>
</dl> <h2>AUTHOR</h2>
<p>This code is licensed under the GNU Public License version 2. See LICENSE for details.</p>
<p>(c) 1998-1999	Tim Norman</p>
<p>(c) 1999	Giorgio Marzano</p>
<p>(c) 1999	Andrew van der Stock</p>
<p>(c) 1998-2002	Various authors for many, many fixes</p> <h2>HISTORY</h2>
<p>This program was originally pbm2ppa, written by Tim Norman. It originally supported black and white output on the 820 series. Tim added nascent color support in early 1999. In May 1999, Giorgio Marzano started making real headway in getting color support working properly. Andrew van der Stock has maintained the code since September 1999, and made it available at http://sourceforge.net/projects/pnm2ppa.</p> <h2>BUGS</h2>
<p>Faint horizontal lines marking boundaries between print sweeps may be visible. You may get better results when printing images, with the options: <br/> <b> -p --uni </b> (this may no longer apply since recent code improvements).</p>
