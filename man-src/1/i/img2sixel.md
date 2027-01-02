---
title: "img2sixel(1)"
name: "img2sixel"
section: "1"
letter: "i"
url: "/docs/linux/man/1-img2sixel/"
description: "img2sixel – image converter to DEC SIXEL graphics"
---

<p>img2sixel – image converter to DEC SIXEL graphics</p>

 <h2>SYNOPSIS</h2>
<pre><code>img2sixel [ -options ] imagefiles
img2sixel [ -options ] &lt; imagefiles</code></pre><h2>DESCRIPTION</h2>
<p><i>img2sixel</i> converts various images into high quality DEC SIXEL image format.</p>

 <h2>COMMAND-LINE OPTIONS</h2>
<p><i>img2sixel</i> has the following command-line options:</p>
<dl> 
<dt><b>-o, --outfile</b></dt> 
<dd>specify output file name (default:stdout).</dd> 
<dt><b>-7, --7bit-mode</b></dt> 
<dd>generate a sixel image for 7bit terminals or printers (default).</dd> 
<dt><b>-8, --8bit-mode</b></dt> 
<dd>generate a sixel image for 8bit terminals or printers.</dd> 
<dt><b>-R, --gri-limit</b></dt> 
<dd>limit arguments of DECGRI('!') to 255.</dd> 
<dt><b>-p <i>COLORS</i>, --colors=<i>COLORS</i></b></dt> 
<dd>specify number of colors to reduce the image to (default=256).</dd> 
<dt><b>-m <i>FILE</i>, --mapfile=<i>FILE</i></b></dt> 
<dd>transform image colors to match this set of colorsspecify map.</dd> 
<dt><b>-e, --monochrome</b></dt> 
<dd>output monochrome sixel image. this option assumes the terminal background color is black.</dd> 
<dt><b>-k, --insecure</b></dt> 
<dd>allow to connect to SSL sites without certs (enabled only when configured with --with-libcurl)</dd> 
<dt><b>-i, --invert</b></dt> 
<dd>assume the terminal background color is white. make sense only when -e option is given.</dd> 
<dt><b>-I, --high-color</b></dt> 
<dd>output 15bpp sixel image</dd> 
<dt><b>-u, --use-macro</b></dt> 
<dd>use DECDMAC and DEVINVM sequences to optimize GIF animation rendering.</dd> 
<dt><b>-n <i>MACRONO</i>, --macro-number=<i>MACRONO</i></b></dt> 
<dd>specify an number argument for DECDMAC and make terminal memorize SIXEL image. No image is shown if this option is specified</dd> 
<dt><b>-C <i>COMPLEXIONSCORE</i>, --complexion-score=<i>COMPLEXIONSCORE</i></b></dt> 
<dd>specify an number argument for the score of complexion correction. <i>COMPLEXIONSCORE</i> must be 1 or more.</dd> 
<dt><b>-g, --ignore-delay</b></dt> 
<dd>render GIF animation without delay.</dd> 
<dt><b>-S, --static</b></dt> 
<dd>render animated GIF as a static image.</dd> 
<dt><b>-d <i>DIFFUSIONTYPE</i>, --diffusion=<i>DIFFUSIONTYPE</i></b></dt> 
<dd>choose diffusion method which used with color reduction. <br/> <i>DIFFUSIONTYPE</i> is one of them: <br/> auto -&gt; choose diffusion type automatically (default) <br/> none -&gt; do not diffuse <br/> fs -&gt; Floyd-Steinberg method <br/> atkinson -&gt; Bill Atkinson's method <br/> jajuni -&gt; Jarvis, Judice &amp; Ninke <br/> stucki -&gt; Stucki's method <br/> burkes -&gt; Burkes' method <br/> a_dither -&gt; positionally stable arithmetic dither <br/> x_dither -&gt; positionally stable arithmetic xor based dither</dd> 
<dt><b>-f <i>FINDTYPE</i>, --find-largest=<i>FINDTYPE</i></b></dt> 
<dd>choose method for finding the largest dimension of median cut boxes for splitting, make sense only when -p option (color reduction) is specified. <br/> <i>FINDTYPE</i> is one of them: <br/> auto -&gt; choose finding method automatically (default) <br/> norm -&gt; simply comparing the range in RGB space <br/> lum -&gt; transforming into luminosities before the comparison</dd> 
<dt><b>-s <i>SELECTTYPE</i>, --select-color=<i>SELECTTYPE</i></b></dt> 
<dd>choose the method for selecting representative color from each median-cut box, make sense only when -p option (color reduction) is specified. <br/> <i>SELECTTYPE</i> is one of them: <br/> auto -&gt; choose selecting method automatically (default) <br/> center -&gt; choose the center of the box <br/> average -&gt; calculate the color average into the box <br/> histogram -&gt; similar with average but considers color histogram</dd> 
<dt><b>-c <i>REGION</i>, --crop=<i>REGION</i></b></dt> 
<dd>crop source image to fit the specified geometry. <br/> REGION should be formatted as '%dx%d+%d+%d'.</dd> 
<dt><b>-w <i>WIDTH</i>, --width=<i>WIDTH</i></b></dt> 
<dd>resize image to specified width. <br/> <i>WIDTH</i> is represented by the following syntax: <br/> auto -&gt; preserving aspect ratio (default) <br/> &lt;number&gt;% -&gt; scale width with given percentage <br/> &lt;number&gt; -&gt; scale width with pixel counts <br/> &lt;number&gt;px -&gt; scale width with pixel counts</dd> 
<dt><b>-h <i>HEIGHT</i>, --height=<i>HEIGHT</i></b></dt> 
<dd>resize image to specified height. <br/> <i>HEIGHT</i> is represented by the following syntax <br/> auto -&gt; preserving aspect ratio (default) <br/> &lt;number&gt;% -&gt; scale height with given percentage <br/> &lt;number&gt; -&gt; scale height with pixel counts <br/> &lt;number&gt;px -&gt; scale height with pixel counts</dd> 
<dt><b>-r <i>RESAMPLINGTYPE</i>, --resampling=<i>RESAMPLINGTYPE</i></b></dt> 
<dd>choose resampling method used with -w or -h option (scaling). <br/> <i>RESAMPLINGTYPE</i> is one of them: <br/> nearest -&gt; Nearest-Neighbor method <br/> gaussian -&gt; Gaussian filter <br/> hanning -&gt; Hanning filter <br/> hamming -&gt; Hamming filter <br/> bilinear -&gt; Bilinear filter (default) <br/> welsh -&gt; Welsh filter <br/> bicubic -&gt; Bicubic filter <br/> lanczos2 -&gt; Lanczos-2 filter <br/> lanczos3 -&gt; Lanczos-3 filter <br/> lanczos4 -&gt; Lanczos-4 filter</dd> 
<dt><b>-q <i>QUALITYMODE</i>, --quality=<i>QUALITYMODE</i></b></dt> 
<dd>select quality of color quanlization. <br/> <i>QUALITYMODE</i> is one of them: <br/> auto -&gt; decide quality mode automatically (default) <br/> high -&gt; high quality and low speed mode <br/> low -&gt; low quality and high speed mode <br/> full -&gt; quality and careful speed mode</dd> 
<dt><b>-l <i>LOOPMODE</i>, --loop-control=<i>LOOPMODE</i></b></dt> 
<dd>select loop control mode for GIF animation. <br/> auto -&gt; honer the setting of GIF header (default) <br/> force -&gt; always enable loop <br/> disable -&gt; always disable loop</dd> 
<dt><b>-t <i>PALETTETYPE</i>, --palette-type=<i>PALETTETYPE</i></b></dt> 
<dd>select palette color space type. <br/> auto -&gt; choose palette type automatically (default) <br/> hls -&gt; use HLS color space <br/> rgb -&gt; use RGB color space</dd> 
<dt><b>-b <i>BUILTINPALETTE</i>, --builtin-palette=<i>BUILTINPALETTE</i></b></dt> 
<dd>select built-in palette type <br/> xterm16 -&gt; X default 16 color map <br/> xterm256 -&gt; X default 256 color map <br/> vt340mono -&gt; VT340 monochrome map <br/> vt340color -&gt; VT340 color map</dd> 
<dt><b>-E <i>ENCODEPOLICY</i>, --encode-policy=<i>ENCODEPOLICY</i></b></dt> 
<dd>select encoding policy <br/> auto -&gt; choose encoding policy automatically (default) <br/> fast -&gt; encode as fast as possible <br/> size -&gt; encode to as small sixel sequence as possible</dd> 
<dt><b>-B <i>BGCOLOR</i>, --bgcolor=<i>BGCOLOR</i></b></dt> 
<dd>specify background color <br/> <i>BGCOLOR</i> is represented by the following syntax <br/> #rgb <br/> #rrggbb <br/> #rrrgggbbb <br/> #rrrrggggbbbb <br/> rgb:r/g/b <br/> rgb:rr/gg/bb <br/> rgb:rrr/ggg/bbb <br/> rgb:rrrr/gggg/bbbb</dd> 
<dt><b>-P, --penetrate</b></dt> 
<dd>penetrate GNU Screen using DCS pass-through sequence.</dd> 
<dt><b>-D, --pipe-mode</b></dt> 
<dd>[[deprecated]] read source images from stdin continuously.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>show debugging info.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>show version and license info.</dd> 
<dt><b>-H, --help</b></dt> 
<dd>print help.   </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p><i>img2sixel</i> has the following command-line options:</p>
<dl> 
<dt><b>SIXEL_BGCOLOR</b></dt> 
<dd>specify background color. <br/> overrided by -B(--bgcolor) option. <br/> represented by the following syntax: <br/> #rgb <br/> #rrggbb <br/> #rrrgggbbb <br/> #rrrrggggbbbb <br/> rgb:r/g/b <br/> rgb:rr/gg/bb <br/> rgb:rrr/ggg/bbb <br/> rgb:rrrr/gggg/bbbb</dd> 
<dt><b>SIXEL_NCOLORS</b></dt> 
<dd>specify number of colors to reduce the image to (default=256). <br/> overrided by -p(--colors) option.   </dd>
</dl> <h2>Image loaders</h2>
<p><i>img2sixel</i> includes two or more image decoder components.</p>

<dl> 
<dt><b>stb_image</b></dt> 
<dd> <p><i>libsixel</i> includes <i>stb_image</i>, a public domain image loader. <br/> <i>img2sixel</i> uses it as default built-in image decoder. It can decode almost all images. but a few images can not be decoded by its limitations.</p> <p><b>Supported source formats:</b> <br/> JPEG baseline &amp; progressive (12 bpc/arithmetic not supported, same as stock IJG lib) <br/> PNG 1/2/4/8/16-bit-per-channel <br/> TGA (not sure what subset, if a subset) <br/> BMP non-1bpp, non-RLE <br/> PSD (composited view only, no extra channels) <br/> PIC (Softimage PIC) <br/> PNM (PPM and PGM binary only)</p> <p><b>Limitations:</b> <br/> no 12-bit-per-channel JPEG <br/> no JPEGs with arithmetic coding / JPEG 2000 <br/> no 1-bit BMP</p>  </dd> 
<dt><b>libpng</b></dt> 
<dd> <p> <br/> If <i>libpng</i> library is linked at compile time, <i>img2sixel</i> uses it for decoding PNG image.</p>  </dd> 
<dt><b>libjpeg</b></dt> 
<dd> <p> <br/> If <i>libjpeg</i> library is linked at compile time, <i>img2sixel</i> uses it for decoding JPEG image.</p>  </dd> 
<dt><b>gdk-pixbuf2</b></dt> 
<dd> <p> <br/> If <i>gdk-pixbuf2</i> library is linked at compile time, <i>img2sixel</i> uses it automatically in some cases.</p>  </dd> 
<dt><b>GD</b></dt> 
<dd> <p> <br/> If <i>GD</i> library is linked at compile time, <i>img2sixel</i> uses it automatically in some cases.</p>  </dd> 
<dt><b>libsixel</b></dt> 
<dd> <p> <br/> <i>img2sixel</i> can load SIXEL as source image format, because it uses <i>libsixel</i> as a SIXEL image decoder.</p>   </dd>
</dl> <h2>HISTORY</h2>
<p>Former SIXEL encoders(such as <i>ppmtosixel</i>) are mainly designed for dot-matrix printers. They minimize the amount of printer-head movement distance. But nowadays this method did not represent the best performance for displaying sixel data on terminal emulators. Encoded SIXEL data for VT-2xx/VT-3xx terminals were found in 80's Usenet, But the technology of how to create them seems to be lost.</p>
<p><b>kmiya's sixel</b>(kmiya,2014) introduces an efficient encoding method which is re-designed for terminal emulators to optimize the overhead of transporting SIXEL with keeping compatibility with former SIXEL terminal. Now <i>libsixel</i> and <i>ImageMagick</i>'s sixel coder follow it.</p>
<p><b>Araki Ken</b>, known as the maintainer of mlterm, proposed the method for more compressed SIXEL encoding. Now <i>libsixel</i> adopted that method. <b>Araki Ken</b> describes about the way to generate high quality SIXEL.</p>
<p>See http://mlterm.sourceforge.net/libsixel.pdf(in Japanese).</p>

 <h2>SEE ALSO</h2>
<p>sixel(5) sixel2png(1)</p>

 <h2>AUTHORS</h2>
<p><i>img2sixel</i> is maintained by Hayaki Saito. We imported whole code of <i>stb_image v2.12</i>, written by Sean Barrett and its contributers, for loading various images, and imported some code from <i>pnmquant.c (netpbm library)</i> for image quantization.</p>

 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014-2016 Hayaki Saito</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
 <h2>THANKS</h2>
<p>This software derives from the following implementations. <br/>
</p>
<dl> 
<dt><b>stb_image-v2.12</b></dt> 
<dd>This software includes <i>stb_image-v2.12</i> (stb_image.h), a public domain JPEG/PNG reader. <br/> <b>https://github.com/nothings/stb</b>  </dd> 
<dt><b>pnmquant.c (netpbm library)</b></dt> 
<dd>The implementation of median cut algorithm for color quantization in quant.c is imported from <i>pnmcolormap</i> included in <i>netpbm library</i>. <br/> http://netpbm.sourceforge.net/ <br/> <i>pnmcolormap</i> was derived from <i>ppmquant</i>, originally by Jef Poskanzer. <br/> <b></b> <br/> Copyright (C) 1989, 1991 by Jef Poskanzer. <br/> Copyright (C) 2001 by Bryan Henderson. <br/> Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. This software is provided &quot;as is&quot; without express or implied warranty. <b></b>  </dd> 
<dt><b>sixel 2014-3-2</b></dt> 
<dd> <p>some part of converters/loader.c are derived from kmiya's &quot;sixel&quot; original version (2014-3-2). <br/> http://nanno.dip.jp/softlib/man/rlogin/sixel.tar.gz <br/> It is written by kmiya@culti. <br/> He distributes it under very permissive license which permits useing, copying, modification, redistribution, and all other public activities without any restrictions. <br/> He declares this is compatible with MIT/BSD/GPL.</p>   </dd>
</dl> <h2>REFERENCES</h2>
<dl> 
<dt><b>resize.c (ImageMagick)</b></dt> 
<dd> <p>We added some resampling filters in reference to the line-up of filters of MagickCore's resize.c.</p> <p><b>http://www.imagemagick.org/api/MagickCore/resize_8c_source.html</b></p>   </dd>
</dl> <h2>CONTRIBUTORS</h2>
<pre>Araki Ken (@arakiken)
Markus Elfring (@elfring)
Akinori Hattori (@hattya)
isaki (@isaki68k)
NOKUBI Takatsugu (@knok)
Yasuhiro MATSUMOTO (@mattn)
Masami HIRATA(@msmhrt)
OBATA Akio (@obache)
Izumi Tsutsui (@tsutsui)
Iwamoto Kouichi (@ttdoda)
haru (@uobikiemukot)
Vertis Sidus (@vrtsds)
Bruce Mitchener (@waywardmonkeys)
Kazuhiro YOSHIKAWA (@yoshikaw)
Turenar &lt;sora@turenar.xyz&gt;
Yusuke Endoh &lt;mame@ruby-lang.org&gt;
mattn &lt;mattn.jp@gmail.com&gt;
Akinori Hattori &lt;hattya@gentoo.org&gt;
Øyvind Kolås &lt;pippin@gimp.org&gt;
Henri Salo (@fgeek)
hongxu (@HongxuChen)
pwd (@YourButterfly)
Nicholas Luedtke (@nluedtke)
cool-tomato (@cool-tomato)
Koichi Murase (@akinomyoga)
Sergey Fedorov (@barracuda156)
Oceane (@chameleon10712)
Fredrick Brennan (@ctrlcctrlv)
nick black (@dankamongmen)
Devendra (@dthadi3)
Tai D. Nguyen (@duytai)
Xudong Cao (@err2zero)
George Nachman (@gnachman)
Henner Zeller (@hzeller)
Philipp (@interkosmos)
James Holderness (@j4james)
Johnny Chen (@johnnychen94)
Ben Davies (@Kaiepi)
Han Zheng (@kdsjZh)
Kreijstal (@Kreijstal)
Max Ambaum (@max-amb)
momo-trip (@momo-trip)
muetzenmann (@muetzenmann)
Ryan Roden-Corrent (@rcorre)
Rin Okuyama (@rokuyama)
shinibufa (@shinibufa)
4ugustus (@waugustus)
</pre>

 <h2>BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>Send bug-reports, fixes, enhancements to <b>saitoha@me.com</b>  </dd>
</dl>
