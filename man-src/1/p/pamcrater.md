---
title: "pamcrater(1)"
name: "pamcrater"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamcrater/"
description: "pamcrater – create cratered terrain by fractal forgery"
---

<p>pamcrater – create cratered terrain by fractal forgery</p>

 <h2>SYNOPSIS</h2>
<p>pamcrater</p><p>[-number n]</p><p>[-height pixels]</p><p>[-width pixels]</p><p>[-randomseed=integer]</p><p>[-verbose]</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pamcrater</b> creates a PAM image which is a terrain map (not a visual image) of cratered terrain. The terrain is as if a given number of impacts into a surface create craters with random position and size.</p>
<p>The size distribution of the craters is based on a power law which results in many more small craters than large ones. The number of craters of a given size varies as the reciprocal of the area as described on pages 31 and 32 of Peitgen and Saupe[1]; cratered bodies in the Solar System are observed to obey this relationship. The formula used to obtain crater radii governed by this law from a uniformly distributed pseudorandom sequence was developed by Rudy Rucker.</p>
<p>A terrain map is a two dimensional map of terrain elevations. the PAM image that <b>pamcrater</b> produces is therefore not a visual image but a depth-one image of tuple type &quot;elevation&quot;, with the sample value being proportional to an elevation.</p>
<p>You can visualize the terrain map by generating a shaded relief image of it with <b>pamshadedrelief</b>.</p>
<p>High resolution images with large numbers of craters often benefit from being piped through <b>pnmsmooth</b>. The averaging performed by this process eliminates some of the jagged pixels and lends a mellow ``telescopic image'' feel to the overall picture.</p>
<p><b>pamcrater</b> generates only small craters, which are hemispherical in shape (regardless of the incidence angle of the impacting body, as long as the velocity is sufficiently high). Large craters, such as Copernicus and Tycho on the Moon, have a ``walled plain'' shape with a cross-section more like:</p>

<pre>                /\                            /\
          _____/  \____________/\____________/  \_____
</pre>
<p>Larger craters should really use this profile, including the central peak, and totally obliterate the pre-existing terrain.</p>
<p>The maxval of the PAM image is always 65535.</p>
<p>The randomness in the image is limited before Netpbm 10.37 (December 2006) -- if you run the program twice in the same second, you may get identical output.</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see Common Options ), <b>pamcrater</b> recognizes the following command line options:</p>
<p>All options can be abbreviated to their shortest unique prefix.</p>

<dl> 
<dt><b>-number</b> <i>n</i></dt> 
<dd>This causes <b>pamcrater</b> to generate <i>n</i> craters. If you do not specify <b>-number</b>, it generates 50000 craters. Don't expect to see them all! For every large crater there are many, many more tiny ones which tend simply to erode the landscape. In general, the more craters you specify, the more realistic the result; ideally you want the entire terrain to have been extensively turned over again and again by cratering. High resolution images containing five to ten million craters are stunning but take longer to create.  </dd> 
<dt><b>-height</b> <i>height</i></dt> 
<dd>This sets the height of the generated image to <i>height</i> pixels. The default height is 256 pixels.  </dd> 
<dt><b>-width</b> <i>width</i></dt> 
<dd>This sets the width of the generated image to <i>width</i> pixels. The default width is 256 pixels.  </dd> 
<dt><b>-randomseed=</b><i>integer</i></dt> 
<dd>This is the seed for the random number generator that generates the pixels. <p>Use this to ensure you get the same image on separate invocations.</p> <p>By default, <b>pamcrater</b> uses a seed derived from the time of day and process ID, which gives you fairly uncorrelated results in multiple invocations.</p> <p>This option was new in Netpbm 10.61 (December 2012).</p>  </dd> 
<dt><b>-verbose</b></dt> 
<dd>This causes <b>pamcrater</b> to issue additional messages about what it is doing. <p>This option was new in Neptbm 10.69 (December 2014).</p>    </dd>
</dl> <h2>EXAMPLES</h2>
<pre>    $ pamcrater | pamshadedrelief | pamx
    $ pamcrater -number=500000 -height=1000 -width=1000 &gt;craters.pam
  
</pre>
 <h2>DESIGN NOTES</h2>
<p>Real craters have two distinct morphologies.</p>

 <h2>SEE ALSO</h2>
<p><b>pamshadedrelief</b>(1), <b><a href="/docs/linux/man/1-ppmrelief/">ppmrelief</a></b>(1), <b><a href="/docs/linux/man/1-pnmsmooth/">pnmsmooth</a></b>(1) <b>pam</b>(1),</p>

<dl> 
<dt>[1]</dt> 
<dd>Peitgen, H.-O., and Saupe, D. eds., The Science Of Fractal Images, New York: Springer Verlag, 1988.    </dd>
</dl> <h2>AUTHOR</h2>
<p><b>pgmcrater</b>, from which this is derived, was written by John Walker:</p>

<pre>John Walker
Autodesk SA
Avenue des Champs-Montants 14b
CH-2074 MARIN
Suisse/Schweiz/Svizzera/Svizra/Switzerland
    <b>Usenet:</b><i>kelvin@Autodesk.com</i>
    <b>Fax:</b>038/33 88 15
    <b>Voice:</b>038/33 76 33
</pre>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, without any conditions or restrictions. This software is provided &quot;as is&quot; without express or implied warranty.</p>

 <h2>HISTORY</h2>
<p>John Walker wrote <b>pgmcrater</b> in 1991 and it was included in Pbmplus. <b>pgmcrater</b> did the equivalent of pamcrater | pamshadedrelief. In Netpbm 10.68 (September 2014), Bryan Henderson split the functions of <b>pgmcrater</b> into two programs, one (<b>pamcrater</b>) to compute elevations, and the other (<b>pamshadedrelief</b>) to generate a shaded relief visual image showing those elevations. Bryan did this because it is more in keeping with Netpbm's modular architecture, and because the <b>pamshadedrelief</b> might be useful with other inputs.</p>
<p>(Like all Netpbm programs, <b>pgmcrater</b> was not static between the two events described above; minor changes, including replacement of most of the code, happened in between).</p>
<p>The original 1991 <b>pgmcrater</b> manual contains the following:</p>
 <h3>PLUGWARE!</h3>
<p>If you like this kind of stuff, you may also enjoy &quot;James Gleick's Chaos--The Software&quot; for MS-DOS, available for $59.95 from your local software store or directly from Autodesk, Inc., Attn: Science Series, 2320 Marinship Way, Sausalito, CA 94965, USA. Telephone: (800) 688-2344 toll-free or, outside the U.S. (415) 332-2344 Ext 4886. Fax: (415) 289-4718. &quot;Chaos--The Software&quot; includes a more comprehensive fractal forgery generator which creates three-dimensional landscapes as well as clouds and planets, plus five more modules which explore other aspects of Chaos. The user guide of more than 200 pages includes an introduction by James Gleick and detailed explanations by Rudy Rucker of the mathematics and algorithms used by each program.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pamcrater.html</b></dd>
</dl>
