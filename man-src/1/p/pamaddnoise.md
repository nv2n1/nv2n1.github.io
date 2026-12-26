---

title: "pamaddnoise(1)"
name: "pamaddnoise"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamaddnoise/"
description: "pamaddnoise – add noise to a Netpbm image"
---

<p>pamaddnoise – add noise to a Netpbm image</p>
 <h2>SYNOPSIS</h2>
<p>pamaddnoise { [-type gaussian]</p><p>[-sigma1 value]</p><p>[-sigma2 value] | -type multiplicative_gaussian</p><p>[-mgsigma value] | -type impulse</p><p>[-tolerance ratio] | -type laplacian</p><p>[-lsigma value] | -type poisson</p><p>[-lambda value] } [-seed int]</p><p>[netpbmfile]</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pamaddnoise</b> adds the specified noise type to a Netpbm image. <b>pamaddnoise</b> treats a PPM image as 3 independent planes, not as a plane of colors in a color space.</p>
 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pamaddnoise</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-type</b> <i>noise_type</i></dt> 
<dd>Select type of noise by name. The following noise types are available: gaussian, multiplicative_gaussian, impulse, laplacian, poisson. Only enough letters to be unique are required for the noise type option. The default noise type is <b>gaussian</b>.   </dd> 
<dt><b>gaussian</b></dt> 
<dd> <p>To each sample value is added the value of a two Gaussian random variables. <br/> The variance of one is independent of the sample value, while the variance <br/> of the other is proportional to the sample value. You control these <br/> variances with options <b>-sigma1</b> and <b>-sigma2</b> (and can eliminate <br/> either by setting the variance to 0). The mean of the Gaussian <br/> distributions is 0.</p>  </dd> 
<dt><b>multiplicative_gaussian</b></dt> 
 
<dt><b>impulse</b></dt> 
<dd> <p>This is 'salt and pepper' noise. Samples are changed randomly <br/> to zero or full brightness or left alone. This is also know as salt and <br/> pepper noise, as in a grayscale picture, it adds white pixels and black <br/> pixels, which look like salt and pepper, respectively. Control this with <br/> options <b>-tolerance</b> and <b>-salt</b>.</p>  </dd> 
<dt><b>laplacian</b></dt> 
 
<dt><b>poisson</b></dt> 
 
<dt><b>-lambda</b> <i>value</i></dt> 
<dd>This is valid only with <b>-type=poisson</b>. It is the expected value of the Poisson distribution for a sample value of maximum intensity. The expected value for other intensities is proportional; e.g. for half intensity, it is half this value. <p>The default value is 12.</p>  </dd> 
<dt><b>-lsigma</b> <i>value</i></dt> 
<dd>This is meaningful only for laplacian noise. <p>The default value is 10.0.</p>  </dd> 
<dt><b>-mgsigma</b> <i>value</i></dt> 
<dd>This is valid only for multiplicative gaussian noise. <p>The default value is 0.5.</p>  </dd> 
<dt><b>-seed</b> <i>int</i></dt> 
<dd>This is the random number generator seed value. Use this to get <br/> repeatable results.  </dd> 
<dt><b>-sigma1</b> <i>value</i></dt> 
<dd>This is valid only for gaussian noise. It is the standard deviation <br/> of the Gaussian random variable that is multiplied by the square root of <br/> each sample value and added to that sample value. <p> <br/> The default value is 4.0.</p>  </dd> 
<dt><b>-sigma2</b> <i>value</i></dt> 
<dd>This is valid only for gaussian noise. <br/> It is the standard deviation of the Gaussian random variable that is <br/> added directly to each sample value. <p>The default value is 20.0.</p>  </dd> 
<dt><b>-tolerance</b> <i>fraction</i></dt> 
<dd>This is valid only for impulse noise. <br/> <i>fraction</i> is the fraction of samples that are changed <br/> in the output. Whether each is changed to salt or pepper is controlled by <br/> <b>-salt</b>. <p>The default value is 0.10.</p>  </dd> 
<dt><b>-salt=</b><i>fraction</i><b></b><i></i></dt> 
<dd> <p>This is valid only for impulse noise. <i>fraction</i> is the <br/> fraction of the pixels that are changed that are changed to salt (maxval); <br/> the rest are changed to pepper (0).</p> <p>The default is 0.5 (half salt, half pepper).</p> <p>This option was new in Netpbm 11.04 (September 2023). Before that, the <br/> noise is always half salt and half pepper.</p>    </dd>
</dl> <h2>REFERENCES</h2>
<ul> <li>&quot;Adaptive Image Restoration in Signal-Dependent Noise&quot; by R. Kasturi Institute for Electronic Science, Texas Tech University, 1982  </li> <li>&quot;Digital Image Processing Algorithms&quot; by Ioannis Pitas, Prentice Hall, 1993 ISBN 0-13-145814-0    </li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pgmnoise/">pgmnoise</a></b>(1), <b><a href="/docs/linux/man/1-pgmmedian/">pgmmedian</a></b>(1), <b>pnm</b>(1), <b>pam</b>(1),</p>
 <h2>HISTORY</h2>
<p><b>pamaddnoise</b> was added to Netpbm in Version 10.29 (August 2005). It had been distributed by Mike Burns via his own web site before that (and continued to be so).</p>
<p>Burns' version, and the one in Netpbm 10.29, was called <b>pnmaddnoise</b> and worked only on PNM images. In Netpbm 10.30, it was converted to handle PAM images and renamed to <b>pamaddnoise</b>.</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 1995 by Mike Burns &lt;<i>burns@cac.psu.edu</i>&gt;</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pamaddnoise.html</b></dd>
</dl>
