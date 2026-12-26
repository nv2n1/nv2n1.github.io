---

title: "pnmhistmap(1)"
name: "pnmhistmap"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pnmhistmap/"
description: "pnmhistmap – draw a histogram for a PGM or PPM file"
---

<p>pnmhistmap – draw a histogram for a PGM or PPM file</p>
 <h2>SYNOPSIS</h2>
<p>pnmhistmap</p><p>[-red] [-green] [-blue]</p><p>[-black] [-white]</p><p>[-max N]</p><p>[-lval] [-rval]</p><p>[-height] [-width]</p><p>[-dots]</p><p>[-verbose]</p><p>[pnmfile]</p><p>Minimum unique abbreviation of option is acceptable. You may use double hyphens instead of single hyphen to denote options. You may use white space in place of the equals sign to separate an option name from its value.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pnmhistmap</b> reads a PNM image as input and produces an image showing a histogram of the color (or gray) values in the input. A PGM input results in a PBM output. A PPM input results in a PPM output with three overlaid histograms: a red one for the red input, a green one for the green input, and a blue one for the blue input.</p>
<p>For example, from the following image produces the following histogram:</p>
<p><b>image</b> <b>histogram from image</b></p>
<p>If the input is PBM, <b>pnmhistmap</b> produces an error message and no output image.</p>
 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pnmhistmap</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-red</b></dt> 
 
<dt><b>-green</b></dt> 
 
<dt><b>-blue</b></dt> 
<dd>Include the indicated color component in the output. If you specify none of these, <b>pnmhistmap</b> include all three. <p>These options are meaningless if the input is PGM.</p> <p>These options were new in Netpbm 10.26 (January 2005). Before that, <b>pnmhistmap</b> always included all three color components.</p>  </dd> 
<dt><b>-dots</b></dt> 
<dd>Plot the histogram as dots. By default, <b>pnmhistmap</b> plots bars. <p>Example of dots:.B -dots example</p> <p>This option was new in Netpbm 10.26 (January 2005). Before that, <b>pnmhistmap</b> always plotted bars.</p>  </dd> 
<dt><b>-lval</b> <i>minpixval</i></dt> 
 
<dt><b>-rval</b> <i>maxpixval</i></dt> 
<dd>These options specify the range of intensity values to include. <b>pnmhistmap</b> ignores intensities less than <i>minpixval</i> and greater than <i>maxpixval</i>. So the left side of the histogram corresponds to <i>minpixval</i> and the right side corresponds to <i>maxpixval</i>. <p>By default, <b>pnmhistmap</b> plots the entire possible range: zero to the maxval.</p> <p>These options were new in Netpbm 10.26 (January 2005). Before that, <b>pnmhistmap</b> always plotted from zero to the maxval.</p>  </dd> 
<dt>-height</dt> 
 
<dt>-width</dt> 
<dd>These options specify the dimensions, in pixels of the histogram image. <p>The default height is 200 pixels.</p> <p>The default width is one pixel for each plotted intensity value (so it's controlled by the maxval of the image and the <b>-lval</b> and <b>-rval</b> options). The &quot;count buckets&quot; in the histogram are always one pixel wide. If you specify a width less than the number of plotted intensity values, a bucket represents more than one intensity value. If you specify a width greater that the number of plotted intensity values, some buckets represent no color (the count is zero).</p> <p>This option was new in Netpbm 10.26 (January 2005). Before that, the dimensions were always what the default is today.</p>  </dd> 
<dt><b>-black </b></dt> 
<dd>Ignore the count of black pixels when scaling the histogram.  </dd> 
<dt><b>-white</b></dt> 
<dd>Ignore the count of white pixels when scaling the histogram. <p>The -black and -white options, which can be used separately or together, are useful for images with a large percentage of pixels whose value is zero or 255, which can cause the remaining histogram data to become unreadably small. Note that, for color inputs, these options apply to all colors; if, for example, the input has a large number of bright-red areas, you will probably want to use the -white option.</p>  </dd> 
<dt><b>-max N</b></dt> 
<dd>Force the scaling of the histogram to use N as the largest-count value. This is useful for inputs with a large percentage of single-color pixels which are not black or white.  </dd> 
<dt><b>-verbose</b></dt> 
<dd>Report the progress of making the histogram, including the largest-count value used to scale the output.     </dd>
</dl> <h2>LIMITATIONS</h2>
<p><b>pnmhistmap</b> assumes maxval is always 255. Images with a smaller maxval will only use the lower-value side of the histogram. You can overcome this either by piping the input through <b>pamdepth</b> or by cutting and scaling the lower-value side of the histogram. Neither is a particularly elegant solution to the problem.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pgmhist/">pgmhist</a></b>(1), <b><a href="/docs/linux/man/1-ppmhist/">ppmhist</a></b>(1), <b>pgm</b>(1), <b>ppm</b>(1)</p>
 <h2>AUTHOR</h2>
<p>Wilson H. Bent. Jr. (<i>whb@usc.edu</i>).</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pnmhistmap.html</b></dd>
</dl>
