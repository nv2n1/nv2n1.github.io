---

title: "pnmcrop(1)"
name: "pnmcrop"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pnmcrop/"
description: "pnmcrop – crop a Netpbm image"
---

<p>pnmcrop – crop a Netpbm image</p>
 <h2>SYNOPSIS</h2>
<p>pnmcrop</p><p>[-white |-black |-sides |-bg-color=color |-bg-corner={ topleft|topright|bottomleft|bottomright} ]</p><p>[-left]</p><p>[-right]</p><p>[-top]</p><p>[-bottom]</p><p>[-margin=pixels]</p><p>[-closeness=closeness_percent]</p><p>[-borderfile=filename]</p><p>[-blank-image={abort|pass|minimize|maxcrop}]</p><p>{[-reportfull]|[-reportsize]}</p><p>[-verbose]</p><p>[pnmfile]</p><p>Minimum unique abbreviation of option is acceptable. You may use double hyphens instead of single hyphen to denote options. You may use white space in place of the equals sign to separate an option name from its value.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pnmcrop</b> reads a PBM, PGM, or PPM image as input, removes borders that are the background color, and produces the same type of image as output.</p>
<p>If you don't specify otherwise, <b>pnmcrop</b> assumes the background color is whatever color the top left and right corners of the image are and if they are different colors, something midway between them. You can specify that the background is white or black with the <b>-white</b> and <b>-black</b> options or make <b>pnmcrop</b> base its guess on all four corners instead of just two with <b>-sides</b>.</p>
<p>By default, <b>pnmcrop</b> chops off any stripe of background color it finds, on all four sides. You can tell <b>pnmcrop</b> to remove only specific borders with the <b>-left</b>, <b>-right</b>, <br/> <b>-top</b>, and <b>-bottom</b> options.</p>
<p>But note that <b>pnmcrop</b>'s determination of the background color is independent of which edges you crop, which may not be intuitive. For example, imagine an image with a blue border at the top and a black border at the bottom and you say to crop the bottom (<b>-bottom</b>). You may have expected to crop the black border, but you actually won't crop anything, because <b>pnmcrop</b> considers the background color to be whatever color the top two corners are, which is blue, and there is no blue at the bottom of the image. If you do want <b>pnmcrop</b> to take the background color from the edges being cropped, use <b>-bg-corner</b>.</p>

<p>If you want to leave some border, use the <b>-margin</b> option. It will not only spare some of the border from cropping, but will fill in (with what <b>pnmcrop</b> considers the background color) if necessary to get up to that size.</p>
<p>If the input is a multi-image stream, <b>pnmcrop</b> processes each one independently and produces a multi-image stream as output. It chooses where to crop independently for each image. So if you start with a stream of images of the same dimensions, you may end up with images of differing dimensions. Before Netpbm 10.37 (December 2006), <b>pnmcrop</b> ignored all input images but the first.</p>
<p>If you want to chop a specific amount off the side of an image, use <b>pamcut</b>.</p>
<p>If you want to add different borders after removing the existing ones, use <b>pamcat</b> or <b>pamcomp</b>.</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pnmcrop</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-white</b></dt> 
<dd>Take white to be the background color. <b>pnmcrop</b> removes borders which are white. <p>You may specify at most one of <b>-black</b>, <b>-white</b>, <b>-sides</b>, <b>-bg-color</b>, and <b>-bg-corner</b>.</p>  </dd> 
<dt><b>-black</b></dt> 
<dd>Take black to be the background color. <b>pnmcrop </b> removes borders which are black. <p>You may specify at most one of <b>-black</b>, <b>-white</b>, <b>-sides</b>, <b>-bg-color</b>, and <b>-bg-corner</b>.</p>  </dd> 
<dt><b>-bg-color=</b><i>color</i></dt> 
<dd>This tells <b>pnmcrop</b> what color is the background - it will crop areas of this color. <i>color</i> is a value that would be used as the <a href="libnetpbm_image.html#colorname">argument of the <b>pnm_parsecolor()</b> library routine</a> . <p>You may specify at most one of <b>-black</b>, <b>-white</b>, <b>-sides</b>, <b>-bg-color</b>, and <b>-bg-corner</b>.</p> <p>This option was new in Netpbm 10.86 (March 2019).</p>  </dd> 
<dt><b>-sides</b></dt> 
<dd>Determine the background color from the colors of the four corners of the input image. <b>pnmcrop</b> removes borders which are of the background color. <p>If at least three of the four corners are the same color, <b>pnmcrop </b> takes that as the background color. If not, <b>pnmcrop</b> looks for two corners of the same color in the following order, taking the first found as the background color: top, left, right, bottom. If all four corners are different colors, <b>pnmcrop</b> assumes an average of the four colors as the background color.</p> <p>The <b>-sides</b> option slows <b>pnmcrop</b> down, as it reads the entire image to determine the background color in addition to the up to three times that it would read it without <b>-sides</b>.</p> <p>You may specify at most one of <b>-black</b>, <b>-white</b>, <b>-sides</b>, <b>-bg-color</b>, and <b>-bg-corner</b>.</p>  </dd> 
<dt><b>-bg-corner=</b>{<b>topleft</b>|<b>topright</b>|<b>bottomleft</b>|<b>bottomright</b></dt> 
<dd>This option indicates a corner which is background. <b>pnmcrop</b> will use the color of this corner as the background color and crop edges of that color. <p>You may specify at most one of <b>-black</b>, <b>-white</b>, <b>-sides</b>, <b>-bg-color</b>, and <b>-bg-corner</b>.</p> <p>This option was new in Netpbm 10.86 (March 2019).</p>  </dd> 
<dt><b>-left</b></dt> 
<dd>Remove any left border.  </dd> 
<dt><b>-right</b></dt> 
<dd>Remove any right border.  </dd> 
<dt><b>-top</b></dt> 
<dd>Remove any top border.  </dd> 
<dt><b>-bottom</b></dt> 
<dd>Remove any bottom border.  </dd> 
<dt><b>-margin=</b><i>pixels</i></dt> 
<dd>Leave <i>pixels</i> pixels of border. Expand the border to this size if necessary. <p>This option was new in Netpbm 10.29 (August 2005).</p>  </dd> 
<dt><b>-closeness=</b><i>closeness_percent</i></dt> 
<dd>Any color in the image that is at least this close to the operative background color is considered to be background. <p>You can use this if the image has borders that vary slightly in color, such as would be the case in a photograph. Consider a photograph against a white screen. The color of the screen varies slightly with shading and dirt and such, but is still quite distinct in color from the subject of the photograph. <b>pnmcrop</b> will choose some particular shade as the background color and if you specify an appropriate <b>-closeness</b> value, it will correctly identify all of the screen as background and crop it off.</p> <p>To implement more complex rules for identifying background, use <b>-borderfile</b>.</p> <p>The default is zero, which means a pixel's color must exactly match the background color for the pixel to be considered part of a background border.</p> <p>This option was new in Netpbm 10.78 (March 2017). With older Netpbm, colors must match exactly.</p>  </dd> 
<dt><b>-borderfile=</b><i>filename</i></dt> 
<dd>Use the image in the file named <i>filename</i> instead of the input image to determine where the borders of the input image are and the background color. <p>Without this option, <b>pnmcrop</b> examines the input image and figures out what part of the image is border and what part is foreground (not border), as well as the background color. With this option, <b>pnmcrop</b> finds the borders in one image, then uses the those four border sizes (left, right, top, bottom) in cropping a different image. Furthermore, if you use <b>-margin</b> to add borders, the color of those borders is the background color <b>pnmcrop</b> detects in the border file.</p> <p>The point of this is that you may want to help <b>pnmcrop</b> to come to a different conclusion as to where the borders are and what the background color is by preprocessing the input image. For example, consider an image that has speckles of noise in its borders. <b>pnmcrop</b> isn't smart enough to recognize these as noise; it sees them as foreground image. So <b>pnmcrop</b> considers most of your borders to be foreground and does not crop them off as you want. To fix this, run the image through a despeckler such as <b>pbmclean</b> and tell <b>pnmcrop</b> to use the despeckled version of the image as the <b>-borderfile</b> image, but the original speckled version as the input image. That way, you crop the borders, but retain the true foreground image, speckles and all.</p> <p>The border file must have the same number of images in it as the input file; the background color determination for image N of the input is based on the image N of the border file.</p> <p>This option was new in Netpbm 10.29 (August 2005).</p> <p>Before Netpbm 10.46 (March 2009), the original image and not the border file determines the background color. <b>pnmcrop</b> fails if there is no apparent background color in the original image (i.e. the corners of the image don't have a common color).</p>  </dd> 
<dt><b>-blank-image=</b>{<b>abort</b>|<b>pass</b>|<b>minimize</b>|<b>maxcrop</b>}</dt> 
<dd>This determines how <b>pnmcrop</b> handles an image which is entirely <br/> background (blank), a case where cropping doesn't make much sense.   </dd> 
<dt>abort</dt> 
<dd> <p>program fails, with explanatory message (default)</p>  </dd> 
<dt>pass</dt> 
<dd> <p>Output image is the same as the input image. <br/> <b>-margin</b> has no effect.</p>  </dd> 
<dt>minimize</dt> 
<dd> <p>output is a single row, column, or pixel (of the background color). <br/> If you crop both vertically and horizontally (the default), it is a <br/> single pixel. If you crop only vertically, a single row, of the <br/> original width. If you crop only horizontally, it is a single column, <br/> of the original height.</p> <p>This is a somewhat incongruous result; the mathematically consistent <br/> result of cropping the background from an image that is entirely <br/> background would be an image with no pixels at all. But such a thing <br/> does not exist in the Netpbm formats (and you probably wouldn't want <br/> it anyway, because whoever processes this output may not tolerate <br/> that).</p> <p>The background can be more than one color when you specify <br/> <b>-closeness</b>, so it matters which row, column, or pixel remains. <br/> If you crop on the top and not bottom, it is the last row that remains. <br/> If you crop on both the top and bottom, it is the middle row that <br/> remains. The other cases follow similarly.</p> <p>If you specify a margin (<b>-margin</b>), the output image consists <br/> entirely of the margins; there is no single row, column, or pixel <br/> between the margins. So with <b>-margin</b>, the incongruity <br/> mentioned above does not exist. But before Netpbm 10.92 (September <br/> 2020), <b>-margin</b> was ignored with <b>-blank-image=minimize</b>.</p>  </dd> 
<dt>maxcrop</dt> 
<dd> <p>This odd function selects a hypothetical cropping which is not even <br/> possible, and therefore is valid only with <b>-reportfull</b> or <br/> <b>-reportsize</b>. The cropping that this selects is a crop of the <br/> entire image on every side on which you request cropping. So if you <br/> request cropping only on the left, of a 600 pixel wide image, this <br/> selects a cropping of 600 pixels from the left and none from the other <br/> three sides. Note that were this cropping actually applied, this would <br/> produce an image with no pixels, which is not a valid Netpbm image. But <br/> it gets stranger still if you request cropping on both the right and the <br/> left. In that case, the cropping selected is a cropping of 600 pixels <br/> from both the right and left sides, which would leave a negative-width <br/> image.</p> <p> <br/> This is actually useful if you are trying to find a single set of <br/> cropping parameters to crop a stream of images. To do this, you could <br/> do a pass with <b>-reportsize</b> and <b>-blank-image=maxcrop</b> to <br/> compute the maximum crop for each edge, and then use those numbers in <br/> <b>-crop</b><i>xxx</i><b></b><i> options on a </i><b>pamcut</b><i> pass to do the crop.</i> <br/> <i> In this scenario, any all-background (blank) images would have no effect</i> <br/> <i> on the cropping parameters you compute. If you do this, you must give</i> <br/> <i> special consideration to a stream with nothing but blank images.</i></p>   <p><b>-margin</b> is always ignored when the image is all background.</p> <p>This option was new in Netpbm 10.86 (March 2019).</p>  </dd> 
<dt><b>-reportfull</b></dt> 
<dd>With this option, <b>pnmcrop</b> does not actually crop anything. Instead, it just prints to Standard Output parameters of the cropping it would have done. The output is a single line per image, like in this example:  <pre>  
     0 +7 -20 -10 200 300 rgb-255:10/0/255 0.0
  
    </pre> <p>The line is composed of the following blank-delimited tokens:</p>   </dd>
</dl>
<ul> <li>how many pixels would be cropped or padded on the left. This is <br/> a signed decimal number, where + means pad and - means crop. If there <br/> would be no change, this is unsigned zero.  </li> <li>same, but for the right side.  </li> <li>same, but for the top.  </li> <li>same, but for the bottom.  </li> <li>the resulting image width in pixels, in decimal.  </li> <li>the resulting image height in pixels, in decimal.  </li> <li>The color <b>pnmcrop</b> took to be the background color, like <br/> 'rgb-255:10/0/255' (This is a format recognized by <br/> the <a href="libnetpbm_image.html#colorname"><b>pnm_parsecolor()</b></a> <br/> library routine). The maxval in the color specification is the maxval of <br/> the image.  </li> <li>The closeness value (see <b>-closeness</b> option) <b>pnmcrop</b> <br/> used, in floating point decimal.  <p>You cannot use <b>-borderfile</b> together with this option.</p> <p>This option was new in Netpbm 10.86 (March 2019).</p>  </li>
</ul>
<dl> 
<dt><b>-reportsize</b></dt> 
<dd>This is like <b>-reportfull</b>, but reports only the left, right, top, bottom, width, and height. <p>You cannot use <b>-borderfile</b> together with this option.</p> <p>This option was new in Netpbm 10.86 (March 2019).</p>  </dd> 
<dt><b>-verbose</b></dt> 
<dd>Print on Standard Error information about the processing, including exactly how much is being cropped off of which sides.    </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pamcut/">pamcut</a></b>(1), <b><a href="/docs/linux/man/1-pamfile/">pamfile</a></b>(1), <b>pnm</b>(1)</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 1989 by Jef Poskanzer.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pnmcrop.html</b></dd>
</dl>
