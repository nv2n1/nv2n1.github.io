---

title: "ppmtoilbm(1)"
name: "ppmtoilbm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppmtoilbm/"
description: "ppmtoilbm – convert a PPM image into an ILBM file"
---

<p>ppmtoilbm – convert a PPM image into an ILBM file</p>
 <h2>SYNOPSIS</h2>
<p>ppmtoilbm</p><p>[-maxplanes|-mp N]</p><p>[-fixplanes|-fp N]</p><p>[-ham6|-ham8]</p><p>[{-dcbits|-dcplanes} r g b]</p><p>[ -normal|-hamif|-hamforce|-24if|-24force| -dcif|-dcforce|-cmaponly ]</p><p>[-ecs|-aga]</p><p>[-compress|-nocompress]</p><p>[-cmethod type]</p><p>[-map ppmfile]</p><p>[ppmfile]</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>ppmtoilbm</b> reads a PPM image as input. Produces an ILBM file as output. <b>ppmtoilbm</b> understands the following ILBM types:</p>

<ul> <li>Normal ILBMs with 1-16 planes  </li> <li>Amiga HAM with 3-16 planes  </li> <li>24 bit  </li> <li>Color map (BMHD + CMAP chunk only, nPlanes = 0)  </li> <li>Unofficial direct color. 1-16 planes for each color component.   </li>
</ul>
<p>Chunks written: BMHD, CMAP, CAMG (only for HAM), BODY (not for colormap files) unofficial DCOL chunk for direct color ILBM.</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>ppmtoilbm</b> recognizes the following command line options:</p>
<p>Options marked with (*) can be prefixed with a &quot;no&quot;, e.g. &quot;-nohamif&quot;. All options can be abbreviated to their shortest unique prefix.</p>

<dl> 
<dt><b>-maxplanes</b> | <b>-mp</b> <i>n</i></dt> 
<dd>(default 5, minimum 1, maximum 16) Maximum planes to write in a normal ILBM. If the image does not fit into &lt;n&gt; planes, ppmtoilbm writes a HAM file (if -hamif is used), a 24bit file (if -24if is used) or a direct color file (if -dcif is used) or aborts with an error.  </dd> 
<dt><b>-fixplanes</b> | <b>-fp</b> <i>b</i></dt> 
<dd>(min 1, max 16) If a normal ILBM is written, it will have exactly &lt;n&gt; planes.  </dd> 
<dt><b>-hambits</b> | <b>-hamplanes</b> <i>n</i></dt> 
<dd>(default 6, min 3, max 16) Select number of planes for HAM picture. The current Amiga hardware understands 6 and 8 planes, so for now you should only use this values.  </dd> 
<dt><b>-normal</b></dt> 
<dd>Turns off -hamif/-24if/-dcif, -hamforce/-24force/-dcforce and -cmaponly. Also sets compression type to byterun1. <p>This is the default.</p>  </dd> 
<dt><b>-hamif</b> (*)</dt> 
 
<dt><b>-24if</b> (*)</dt> 
 
<dt><b>-dcif</b> (*)</dt> 
<dd>Write a HAM/24bit/direct color file if the image does not fit into &lt;maxplanes&gt; planes.  </dd> 
<dt><b>-hamforce</b> (*)</dt> 
 
<dt><b>-24force</b> (*)</dt> 
 
<dt><b>-dcforce</b> (*)</dt> 
<dd>Write a HAM/24bit/direct color file.  </dd> 
<dt><b>-dcbits</b> <i>r</i> <i>g</i> <i>b</i></dt> 
 
<dt><b>-dcplanes</b> <i>r</i> <i>g</i> <i>b</i></dt> 
<dd>(default 5, min 1, max 16). Select number of bits for red, green and blue in a direct color ILBM.  </dd> 
<dt><b>-ecs</b></dt> 
<dd>Shortcut for: -hamplanes 6 -maxplanes 5 <p>This is the default.</p>  </dd> 
<dt><b>-aga</b></dt> 
<dd>Shortcut for: <b>-hamplanes 8 -maxplanes 8</b>  </dd> 
<dt><b>-ham6</b></dt> 
<dd>Shortcut for: <b>-hamplanes 6 -hamforce</b>  </dd> 
<dt><b>-ham8</b></dt> 
<dd>Shortcut for: <b>-hamplanes 8 -hamforce</b>  </dd> 
<dt><b>-compress</b> (*)</dt> 
<dd>This is the default. Compress the BODY chunk. The default compression method is byterun1. Compression requires building the ILBM image in memory; turning compression off allows stream-writing of the image, but the resulting file will usually be 30% to 50% larger. Another alternative is the -savemem option, this will keep memory requirements for compression at a minimum, but is very slow.  </dd> 
<dt><b>-cmethod</b> <b>none</b>|<b>byterun1</b></dt> 
<dd>This option does the same thing as <b>-compress</b>.  </dd> 
<dt><b>-map</b> <i>ppmfile</i></dt> 
<dd>Write a normal ILBM using the colors in &lt;ppmfile&gt; as the colormap. The colormap file also determines the number of planes; <b>-maxplanes</b> and <b>-fixplanes</b> are ignored.  </dd> 
<dt><b>-cmaponly</b></dt> 
<dd>Write a colormap file: only BMHD and CMAP chunks, no BODY chunk, nPlanes = 0.  </dd> 
<dt><b>-savemem</b></dt> 
<dd>See the <b>-compress</b> option.     </dd>
</dl> <h2>LIMITATIONS</h2>
<p>HAM pictures will always get a grayscale colormap; a real color selection algorithm might give better results. On the other hand, this allows row-by-row operation on HAM images, and all HAM images of the same depth (no. of planes) share a common colormap, which is useful for building HAM animations.</p>
 <h2>REFERENCES</h2>
<p>Amiga ROM Kernel Reference Manual - Devices (3rd Ed.) Addison Wesley, ISBN 0-201-56775-X</p>

 <h2>SEE ALSO</h2>
<p><b>ppm</b>(1), <b><a href="/docs/linux/man/1-ilbmtoppm/">ilbmtoppm</a></b>(1)</p>

 <h2>HISTORY</h2>
<p>For about a year in 1993-1994, there was a <b>-savemem</b> option.</p>
<p>There used to be a <b>-floyd</b> (aka <b>-fs</b>) option that was supposed <br/> to cause images to be dithered so that a larger number of colors in the PPM <br/> input could be represented in a smaller number of colors in the ILBM output. <br/> But it was never documented. Furthermore, developers discovered in January <br/> 2022 that the code for this was nonfunctional because of defects, and had <br/> been for a very long time and maybe always. Finally,, this functions is not <br/> appropriate in the Netpbm philosophy, because dithering should be done by a <br/> separate dithering program, not a format conversion program. Indeed, <br/> the programs <b>ppmdither</b>, <b>pnmquant</b>, and <b>pnmremap</b> can do <br/> this.</p>
<p>Therefore, since Netpbm 10.98 (March 2022), the dithering code has not been <br/> in the program and any attempt to use the options fails with a simple <br/> invalid option message. But the <b>-nofloyd</b> and <b>-nofs</b> options <br/> remain, doing nothing as they were designed to do, and still not documented. <br/> This is just in case something uses those options, since the cost of <br/> maintaining them is so small.</p>

 <h2>AUTHORS</h2>
<p>Copyright (C) 1989 by Jef Poskanzer.</p>
<p>Modified October 1993 by Ingo Wilken (<i>Ingo.Wilken@informatik.uni-oldenburg.de</i>)</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/ppmtoilbm.html</b></dd>
</dl>
