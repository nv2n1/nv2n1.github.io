---

title: "pamstereogram(1)"
name: "pamstereogram"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamstereogram/"
description: "pamstereogram – create a single-image stereogram from a PAM depth map"
---

<p>pamstereogram – create a single-image stereogram from a PAM depth map</p>
 <h2>SYNOPSIS</h2>
<pre><code>pamstereogram [-help] [-verbose]
    [-blackandwhite | -grayscale | -color]
    [-maxval=value] [-patfile=pamfile]
    [-texfile=pamfile] [-bgcolor=color]
    [-smoothing=pixels] [-xbegin=pixels]
    [-xshift=pixels] [-yshift=pixels]
    [-yfillshift pixels] [-magnifypat=scale]
    [-guidetop] [-guidebottom] [-guidesize=pixels]
    [-dpi=resolution] [-crosseyed] [-makemask]
    [-eyesep=inches] [-depth=fraction]
    [-planes=near_pixels,far_pixels]
    [-randomseed=integer] [-tileable] [infile]</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pamstereogram</b> inputs a depth map (a map of the distances from your eye of the points in a scene) and outputs a single-image stereogram (SIS). A SIS is a 2-D image specially designed to appear three dimensional when viewed with relaxed, slightly unfocused eyes. What's exciting about single-image stereograms is that they don't require special glasses to view, although it does require a bit of practice to train your eyes to unfocus properly. The <b>pamstereogram</b> program provides a wealth of control over how the stereogram is generated, including the following:</p>

<ul> <li>black and white, grayscale, or color output  </li> <li>single-image random-dot stereograms (SIRDS), single-image stereograms (SIS) using a tiled image, or mapped-texture stereograms (MTS)  </li> <li>images targeting a given device resolution and eye separation  </li> <li>optional guide boxes to assist in focusing  </li> <li>the ability to trade off depth levels for easier viewing  </li> <li>choice of wall-eyed or cross-eyed stereograms   </li>
</ul>
<p>The output is a PAM image on standard output. Options control the exact format of the PAM. If you want a PNM (PBM, PGM, or PPM) image, use <b>pamtopnm</b> on the output. There is no need to convert if you will use the image as input to a current Netpbm program, but many other programs don't know what a PAM is.</p>
<p>To make a red/cyan type of stereogram (that you view with 3-D glasses) instead, see <b>ppm3d</b>.</p>

 <h2>OPTIONS</h2>
<p>You may use either single or double hyphens to denote options. You may use either whitespace or an equals sign to separate an option name from its value.</p>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pamstereogram</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-verbose</b></dt> 
<dd>Display messages about image sizes and formats and properties of the stereogram being generated.  </dd> 
<dt><b>-blackandwhite</b></dt> 
<dd>Produce a single-image random-dot black-and-white stereogram. This is the default.  </dd> 
<dt><b>-grayscale</b></dt> 
<dd>Produce a single-image random-dot grayscale stereogram.  </dd> 
<dt><b>-color</b></dt> 
<dd>Produce a single-image random-dot color stereogram.  </dd> 
<dt><b>-maxval=</b><i>value</i></dt> 
<dd>Designate the maximum value of each gray/color component, i.e. the color resolution. Smaller values make the output image have smaller numbers of unique grays/colors. If you don't specify <b>-maxval</b>, <b>pamstereogram</b> uses the maxval of the input image. This option has no effect with <b>-blackandwhite</b>.  </dd> 
<dt><b>-patfile=</b><i>pamfile</i></dt> 
<dd>Specify an image to use as a repeated background pattern for the stereogram instead of a random-dot pattern. Intricate images generally produce a crisper 3-D effect that simpler images. The output file will have the same maxval and format (black and white, grayscale or color) as the pattern file. You cannot specify the <b>-patfile</b> option along with <b>-blackandwhite</b>, <b>-grayscale</b>, <b>-color</b>, or <b>-maxval</b>. The <b>-verbose</b> option will give you information on the ideal dimensions of the pattern file.  </dd> 
<dt><b>-xbegin=</b><i>pixels</i></dt> 
<dd>Specify the horizontal coordinate at which to begin stereogram generation. The background pattern will be minimally distorted at this point and more distorted at greater distances. Consider using this in conjunction with <b>-xshift</b> to align the horizontal start of the pattern with the horizontal start of stereogram generation. <b>-xbegin</b> is meaningful only in conjunction with <b>-patfile</b>, <b>-makemask</b>, or <b>-texfile</b>, and <b>pamstereogram</b> actually ignores it with respect to <b>-texfile</b> (but may not in a future version of <b>pamstereogram</b>). <p>The default is to begin in the center.</p> <p>This option was new in Netpbm 10.71 (June 2015).</p>  </dd> 
<dt><b>-texfile=</b><i>pamfile</i></dt> 
<dd>Specify an image to use as the texture for a mapped-texture stereogram. The idea is that the depth-map image provides the depth values of the 3-D object/scene while the texture image provides the true-color values. Consequently, the texture image should align with the depth-map image. (Note that it's required to have the same dimensions.) The texture image's background color is ignored when blending colors. <p>This option was new in Netpbm 10.53 (December 2010).</p>   </dd> 
<dt><b>-bgcolor=</b><i>color</i></dt> 
<dd>Use <i>color</i> as the texture image's background color instead of letting <b>pamstereogram</b> determine it automatically. Specify the color as described for the <a href="libnetpbm_image.html#colorname">argument of the pnm_parsecolor() library routine</a> . The <b>-bgcolor</b> option is meaningful only in conjunction with <b>-texfile</b>. <p>This option was new in Netpbm 10.53 (December 2010).</p>   </dd> 
<dt><b>-smoothing=</b><i>pixels</i></dt> 
<dd>When used without <b>-texfile</b>, attempt to eliminate artifacts introduced by edges in the depth map if <i>pixels</i> is greater than zero. <p>When used with <b>-texfile</b>, horizontally blur non-background colors into background pixels up to a distance of <i>pixels</i> pixels. This helps smooth over distracting glitches introduced by the stereogram's color constraints when producing a mapped-texture stereogram. In this case, the <b>-smoothing</b> option is helpful when the texture image includes smooth color transitions (as in a photograph) but makes crisp texture images (as in a line drawing) appear blurry.</p> <p>This option was new in Netpbm 10.53 (December 2010). Before Netpbm 10.61 (December 2012), it has no effect without <b>-texfile</b>.</p>   </dd> 
<dt><b>-xshift=</b><i>pixels</i></dt> 
<dd>Shift the pattern image (designated by <b>-patfile</b>) to the right by <i>pixels</i> pixels (default: 0). <p>This option is valid only along with <b>-patfile</b>.</p>  </dd> 
<dt><b>-yshift</b> <i>pixels</i></dt> 
<dd>Shift the pattern image (designated by <b>-patfile</b>) downwards by <i>pixels</i> pixels (default: 0). This option is valid only along with <b>-patfile</b>.  </dd> 
<dt><b>-yfillshift</b> <i>pixels</i></dt> 
<dd>Shift the pattern image (designated by <b>-patfile</b>) downwards by <i>pixels</i> pixels (default: 0) but only after the initial population of the pattern. (If used with <b>-yshift</b> the resulting shifts are summed.) A small <b>-yfillshift</b> helps reduce visual artifacts in the 3-D image. Steer's website, referenced under SEE ALSO , recommends a shift of approximately 1/16&quot; (6-7 pixels at <b>pamstereogram</b>'s default of 100 DPI). <p>This option was new in Netpbm 10.94 (March 2021).</p>  </dd> 
<dt><b>-magnifypat=</b><i>scale</i></dt> 
<dd>Magnify each pixel in the pattern file or each random dot by integral scaling factor <i>scale</i>. Note that <b>pamstereogram</b> applies the pattern magnification <i>after</i> pattern shifting (<b>-xshift</b> and <b>-yshift</b>).  </dd> 
<dt><b>-guidebottom</b></dt> 
<dd>Draw a pair of black squares on a white background underneath the stereogram proper. These squares help you guide your eyes into proper focus to view the 3-D image. The trick is to focus your eyes some distance behind the image, causing you to see four black squares, then continue altering your focus distance until the middle two black squares fuse into a single black square. At that point, a crisp, 3-D image will appear. <p>This option was new in Netpbm 10.61 (December 2012). Before that, the presence of <b>-guidesize</b>, with a positive value, has the same effect.</p>   </dd> 
<dt><b>-guidetop</b></dt> 
<dd>Same as <b>-guidebottom</b>, except the guides go at the top of the image. <p>This option was new in Netpbm 10.61 (December 2012). Before that, the presence of <b>-guidesize</b>, with a negative value, has the same effect.</p>  </dd> 
<dt><b>-guidesize=</b><i>pixels</i></dt> 
<dd>The size (width and height) of each guide box. <p>This is valid only with <b>-guidetop</b> or <b>-guidebottom</b>.</p> <p>Default is 20.</p> <p>Before Netpbm 10.61 (December 2012), if you don't specify this option, <b>pamstereogram</b> draws no guides. If you specify it with a positive value, <b>pamstereogram</b> behaves as if you specified <b>-guidebottom</b> too, and if you specify it with a negative value, it behaves as if you specified <b>-guidetop</b> and specified <b>guidesize</b> with the absolute value of that negative value.</p>  </dd> 
<dt><b>-dpi=</b><i>resolution</i></dt> 
<dd>Specify the resolution of the output device in dots per inch. The default is 100 DPI, which represents a fairly crisp screen resolution. <p>Before Netpbm 10.53 (December 2010), the default was 96 DPI.</p>   </dd> 
<dt><b>-crosseyed</b></dt> 
<dd>Invert the gray levels in the depth map (input image) so that the 3-D image pops out of the page where it would otherwise sink into the page and vice versa. Some people are unable to diverge their eyes and can only cross them. The <b>-crosseyed</b> option enables such people to see the 3-D image as intended. You can also specify the <b>-crosseyed</b> option if you prefer using depth maps in which darker colors are closer to the eye and lighter colors are farther from the eye. <p>Before Netpbm 10.53 (December 2010), <b>pamstereogram</b> used higher (lighter) numbers for things closer to the eye <i>without</i> <b>-crosseyed</b> and vice versa.</p>   </dd> 
<dt><b>-makemask</b></dt> 
<dd>Instead of a stereogram, output a PAM mask image showing coloring constraints. New pixels will be taken from the pattern file where the mask is black. Copies of existing pixels will be taken from the pattern file where the mask is white. The <b>-makemask</b> option can be used to help create more sophisticated pattern files (to use with <b>-patfile</b>) Note that <b>-makemask</b> ignores <b>-magnifypat</b>; it always produces masks that assume a pattern magnification of 1.  </dd> 
<dt><b>-eyesep=</b><i>inches</i></dt> 
<dd>Specify the separation in inches between your eyes. The default, 2.5 inches (6.4 cm), should be sufficient for most people and probably doesn't need to be changed.  </dd> 
<dt><b>-depth=</b><i>fraction</i></dt> 
<dd>Specify the output image's depth of field. That is, <i>fraction</i> represents the fractional distance of the near plane from the far plane. Smaller numbers make the 3-D image easier to perceive but flatter. Larger numbers make the 3-D image more difficult to perceive but deeper. The default, 0.3333, generally works fairly well.  </dd> 
<dt><b>-planes=</b><i>near_pixels</i>,<i>far_pixels</i></dt> 
<dd>Explicitly specify the distance between repeated pixels in the near plane and in the far plane. This is an alternative to <b>-eyesep</b> and <b>-depth</b>. The following equalities hold:   </dd>
</dl>
<ul> <li><i>eyesep</i> = 2 * <i>far</i></li> <li><i>depth</i> = 2 * (<i>far</i> - <i>near</i>) / <br/> (2 * <i>far</i> - <i>near</i>)  <p>The number of distinct 3-D depths is <i>far</i> - <i>near</i> + 1. One might say that <b>-eyesep</b> and <b>-depth</b> are a more human-friendly way to specify stereoscopic parameters (distance between eyes and tradeoff between perceptibility and depth) while <b>-planes</b> is a more computer-centric way (pixel distances in the resulting stereogram).</p> <p>This option was new in Netpbm 10.59 (June 2012).</p>   </li>
</ul>
<dl> 
<dt><b>-randomseed=</b><i>integer</i></dt> 
<dd>Specify a seed to be used for the random number generator. The default is to use a seed based on the time of day, to one second granularity. <p>It is useful to specify the seed if you want to create reproducible results. With the same random seed, you should get identical results every time you run <b>pamstereogram</b>.</p> <p>This is irrelevant if you use a pattern file (<b>-patfile</b> option), because there is no random element to <b>pamstereogram</b>'s behavior.</p> <p>This option was new in Netpbm 10.32 (February 2006).</p>  </dd> 
<dt><b>-tileable</b></dt> 
<dd>Make the generated image horizontally tileable. This works by blending a left-to-right rendering (the equivalent of <b>-xbegin</b>=0) with a right-to-left rendering (the equivalent of <b>-xbegin</b>=<i>width-1</i>). <p>This option was new in Netpbm 10.91 (June 2020).</p>     </dd>
</dl> <h2>PARAMETERS</h2>
<p>The only parameter, <i>infile</i>, is the name of an input file that is a depth map image. If you don't specify <i>infile</i>, the input is from standard input.</p>
<p>The input is a PAM image of depth 1. Each sample represents the distance from the eye that the 3-D image at that location should be. Lower (darker) numbers mean further from the eye.</p>
 <h2>NOTES</h2> <h3>Input Images</h3>
<p><b>pamstereogram</b> pays no attention to the image's tuple type and ignores all planes other than plane 0.</p>
<p>Like any Netpbm program, <b>pamstereogram</b> will accept PNM input as if it were the PAM equivalent.</p>
 <h3>Mapped-texture Stereograms</h3>
<p>In a <i>mapped-texture stereogram</i> (MTS), the 3-D image can be drawn with true colors. Unlike a SIRDS or tiled-image SIS, however, the image portrayed by an MTS is apparent in normal 2-D viewing. It appears repeated multiple times and overlapped with itself, but it is not hidden.</p>
<p>You create an MTS with <b>pamstereogram</b> by passing the filename of a PAM &quot;texture image&quot; with a <b>-texfile</b> option. A texture image portrays the same 3-D object as the depth-map image but indicates the colors that the program should apply to the object.</p>
<p><b>pamstereogram</b> ignores the texture image's background color when it overlaps copies of the 3-D object. This prevents, for example, a bright-red object on a black background from being drawn as a dark-red object (a blend of 50% bright red and 50% black); instead, the program ignores the black and the object remains bright red. A consequence of this feature is that an MTS looks best when the objects in the texture image have a crisp outline. Smooth transitions to the background color result in unwanted color artifacts around edges because the program ignores only <i>exact</i> matches with the background color.</p>
<p>You should specify a larger-than-normal value for <b>-eyesep</b> (and/or <b>-dpi</b>) when producing an MTS. Otherwise, the 3-D object will repeat so many times that most colored pixels will overlap other colored pixels, reducing the number of true-colored pixels that remain.</p>
<p>An MTS can employ a background pattern (<b>-patfile</b>). In this case, <b>pamstereogram</b> replaces background pixels with pattern pixels in the final step of generating the image.</p>

 <h3>Miscellaneous</h3>
<p>A good initial test is to input an image consisting of a solid shape of distance 0 within a large field of maximum distance (e.g., a white square on a black background).</p>
<p>With the default values for <b>-dpi</b> and <b>-eyesep</b>, pattern images that are 128 pixels wide can tile seamlessly.</p>

 <h2>EXAMPLES</h2>
<p>Generate a SIRDS out of small, brightly colored squares and prepare it for display on an 87 DPI monitor:</p>

<pre>    pamstereogram depthmap.pam \
        -dpi 87 -verbose -color -maxval 1 -magnifypat 3 \
        &gt;3d.pam
</pre>
<p>Generate a SIS by tiling a PPM file (a prior run with <b>-verbose</b> indicates how wide the pattern file should be for seamless tiling, although any width is acceptable for producing SISes):</p>

<pre>    pamstereogram depthmap.pam -patfile mypattern.ppm &gt;3d.pam
</pre>
<p>Generate an MTS by associating colors with a depth-mapped object (using a large eye separation to reduce the number of repetitions of the texture image) and twice smoothing over background-colored speckles:</p>

<pre>    pamstereogram depthmap.pam \
        -texfile colormap.pam -smoothing 2 -eyesep 3.5 \
        &gt;3d.pam
</pre>

 <h2>SEE ALSO</h2>
<ul> <li><b>pam</b>(1)  </li> <li><b><a href="/docs/linux/man/1-pamsistoaglyph/">pamsistoaglyph</a></b>(1)  </li> <li><b><a href="/docs/linux/man/1-ppm3d/">ppm3d</a></b>(1)  </li> <li>Harold W. Thimbleby, Stuart Inglis, and Ian H. Witten. <i>Displaying 3D Images: Algorithms for Single Image Random Dot</i> <i>Stereograms</i>. In IEEE Computer, <b>27</b>(10):38-48, October 1994. DOI: <a href="http://dx.doi.org/10.1109/2.318576">10.1109/2.318576</a> .  </li> <li>W. A. Steer. <i>Stereograms: Technical Details</i>. URL: <b>http://www.techmind.org/stereo/stech.html</b>(1).    </li>
</ul> <h2>HISTORY</h2>
<p><b>pamstereogram</b> was new in Netpbm 10.22 (April 2004), but probably broken beyond usability until Netpbm 10.32 (February 2006) and Netpbm 10.26.23 (January 2006).</p>
<p>A backward incompatible change to the way you request guide boxes (<b>-guidetop</b>, <b>-guidebottom</b>, <b>-guidesize</b> happened in Netpbm 10.61 (December 2012).</p>

 <h2>AUTHOR</h2>
<p>Copyright © 2006-2020 Scott Pakin, <i>scott+pbm@pakin.org</i>.</p>
 <h2>Table Of Contents</h2>
<ul> <li>SYNOPSIS </li> <li>DESCRIPTION </li> <li>OPTIONS </li> <li>PARAMETERS </li> <li>NOTES  </li> <li>Input Images </li> <li>Mapped-texture Stereograms </li> <li>Miscellaneous  </li> <li>EXAMPLES </li> <li>SEE ALSO </li> <li>HISTORY </li> <li>AUTHOR </li>
</ul> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pamstereogram.html</b></dd>
</dl>
