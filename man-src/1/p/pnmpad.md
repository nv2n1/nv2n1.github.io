---

title: "pnmpad(1)"
name: "pnmpad"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pnmpad/"
description: "pnmpad – add borders to a PNM image"
---

<p>pnmpad – add borders to a PNM image</p>
 <h2>SYNOPSIS</h2>
<pre><code>pnmpad  [-color=color
    [-promote={none|format|all}]
    |-detect-background |-extend-edge |-white
    |-black ] [-width=pixels] [-halign=ratio]
    [-mwidth=pixels] [-left=pixels]
    [-right=pixels] [-height=pixels]
    [-valign=ratio] [-mheight=pixels]
    [-top=pixels] [-bottom=pixels]
    [-reportonly] [-verbose] [pnmfile]</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pnmpad</b> reads a Netpbm image as input and outputs a PNM image that is the input image plus borders of the color and sizes specified.</p>
<p>You can use <b>pamcomp</b> to add borders of any content - solid color, <br/> pattern, or whatever. For example, if you wanted to add 10 pixels of <br/> rainbow borders to the top and bottom of a 100x100 image, you could create a <br/> 100x120 rainbow image (e.g. with <b>ppmrainbow</b>) and then <br/> use <b>pamcomp</b> to insert your 100x100 image into the center of it.</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pnmpad</b> recognizes the following command line options:</p>
<p>All options can be abbreviated to their shortest unique prefix. You may use two hyphens instead of one to designate an option. You may use either white space or an equals sign between an option name and its value.</p>

<dl> 
<dt><b>-color=</b><i>color</i></dt> 
 
<dt><b>-detect-background</b></dt> 
 
<dt><b>-extend-edge</b></dt> 
 
<dt><b>-white</b></dt> 
 
<dt><b>-black</b></dt> 
<dd>This specifies the color of the padding. <i>color</i> is like the <a href="libnetpbm_image.html#colorname">argument of the <b>pnm_parsecolor()</b> library routine</a> . <p><b>-detect-background</b> means the program uses the color of the top left pixel of the input as the pad color. Note that this could cause odd results if you aren't padding the top or left of the image.</p> <p>You may specify only one of <b>-white</b>, <b>-black</b>, <b>-color</b>, and <b>-detect-background</b>.</p> <p><b>-extend-edge</b> says to pad by duplicating the adjacent edge of the image pixel by pixel. E.g. if the top row of the image is 20 white pixels followed by 10 black pixels, every row of padding added to the top of the image is 20 white pixels followed by 20 black pixels.</p> <p>By default, the padding is black.</p> <p><b>-white</b> and <b>-black</b> are for backward compatibility; they do the same thing as <b>-color=white</b> and <b>-color=black</b> respectively (except that the latter fail if you don't have a color dictionary set up in your environment, so they are really more like <b>-color=rgbi:0/0/0</b> and <b>-color=rgbi:1/1/1</b>. <b>-color</b>, <b>-detect-background</b>, and <b>-extend-edge</b> were new with Netpbm 11.05 (December 2023).</p>  </dd> 
<dt><b>-left=</b><i>pixels</i></dt> 
 
<dt><b>-right=</b><i>pixels</i></dt> 
 
<dt><b>-width=</b><i>width</i></dt> 
 
<dt><b>-halign=</b><i>ratio</i></dt> 
 
<dt><b>-mwidth=</b><i>pixels</i></dt> 
<dd>Specify amount of left and right padding in pixels. <p><b>-left</b> and <b>-right</b> directly specify the amount of padding added to the left and right sides, respectively, of the image.</p> <p>Alternatively, you can specify <b>-width</b> and just one of <b>-left</b> and <b>-right</b> and <b>pnmpad</b> calculates the required padding on the other side to make the output <i>width</i> pixels wide. If the <b>-width</b> value is less than the width of the input image plus the specified padding, <b>pnmpad</b> ignores <b>-width</b>.</p> <p>If you specify all three of <b>-width</b>, <b>-left</b>, and <b>-right</b>, you must ensure that the <b>-left</b> and <b>-right</b> padding are sufficient to make the image at least as wide as <b>-width</b> specifies, and in that case <b>-width</b> has no effect on the output. Otherwise, <b>pnmpad</b> fails.</p> <p>When you specify <b>-width</b> without <b>-left</b> or <b>-right</b>, and <b>-width</b> is larger than the input image, <b>pnmpad</b> chooses left and right padding amounts in a certain ratio. That ratio defaults to half, but you can set it to anything (from 0 to 1) with the <b>-halign</b> option. If the input image is already at least as wide as <b>-width</b> specifies, <b>pnmpad</b> adds no padding.</p> <p>Common values for <b>-halign</b> are:</p>  </dd> 
<dt><b>0.0</b></dt> 
<dd>left aligned  </dd> 
<dt><b>0.5</b></dt> 
<dd>center aligned (default)  </dd> 
<dt><b>1.0</b></dt> 
<dd>right aligned  <p><b>-mwidth=</b><i>pixels</i> says to pad to a multiple of <i>pixels</i> pixels. E.g. if <i>pixels</i> is 10, the output image width will be a multiple of 10 pixels. <b>pnmpad</b> adds to whatever padding the other options say to do to get to this multiple. It divides that padding between the left and right sides of the image to maintain the ratio the other options produce. E.g. if you say <b>-left=10 -right=10 -mwidth=50</b> with a 100-pixel image, you end up with a 150-pixel image with the extra padding split evenly between left and right for a total of 25 pixels of padding on the left and 25 on the right. If the other options indicate no padding, <b>pnmpad</b> adds padding in the ratio specified by <b>-halign</b> and if <b>-halign</b> is not specified, equally on both sides.</p> <p>Before Netpbm 10.97 (December 2021), <b>pnmpad</b> does not allow <b>-halign</b> with <b>-mwidth</b> and adds padding only on the right when <b>-mwidth</b> is specified and the other options indicate no padding.</p> <p>Before Netpbm 10.72 (September 2015), there is no <b>-mwidth</b>.</p> <p>Before Netpbm 10.23 (July 2004), <b>pnmpad</b> did not allow the <b>-left</b> or <b>-right</b> option together with <b>-width</b>.</p>  </dd> 
<dt><b>-top=</b><i>pixels</i></dt> 
 
<dt><b>-bottom=</b><i>pixels</i></dt> 
 
<dt><b>-height=</b><i>height</i></dt> 
 
<dt><b>-valign=</b><i>ratio</i></dt> 
 
<dt><b>-mheight=</b><i>pixels</i></dt> 
<dd>These options determine the vertical padding. They are analogous to the horizontal padding options above.  </dd> 
<dt><b>-promote=</b>{<b>none</b>|<b>format</b>|<b>all</b>}</dt> 
<dd>This option tells what to do when the <b>-color</b> option specifies a color that cannot be represented in the input format, which ordinarily is also the output format. For example, if the input is PGM (which can represent only shades of gray), and you specify <b>-color=red</b>, should <b>pnmpad</b> make the padding gray or make the output PPM?   </dd> 
<dt><b>none</b></dt> 
<dd> <p>Make the output have the same format and maxval as the input. <br/> Adjust the pad color to the nearest color possible in that format <br/> (black, white, or a shade of gray).</p> </dd> 
<dt><b>format</b></dt> 
<dd> <p>Make the output have the same maxval as the input, but make <br/> the output format PPM if the pad color is not black, white, or gray.</p> </dd> 
<dt><b>all</b></dt> 
<dd> <p>Make the format and maxval of the output capable of representing the <br/> pad color. Make the format the least expressive format capable of <br/> representing the pad color. Make the maxval the larger of 255 and <br/> the maxval of the input image.</p>  <p>The default is <b>-promote=all</b>.</p> <p>Note that this promotion happens even if no actual padding happens, meaning it isn't really necessary. The promotion is based on what <i>would</i> be required to represent padding of the specified color.</p> <p>This option is valid only when you also specify <b>-color</b>.</p> <p>This option was new in Netpbm 11.05 (December 2023).</p>  </dd> 
<dt><b>-reportonly</b></dt> 
<dd>This causes <b>pnmpad</b> to write to Standard Output a description of the <br/> padding it would have done instead of producing an output image. See <p>below for a description of this output and ways <br/> to use it.</p> <p>This option was new in Netpbm 10.89 (December 2019).</p>  </dd> 
<dt><b>-verbose</b></dt> 
<dd>This causes verbose messages.    </dd>
</dl> <h2>REPORT ONLY</h2>
<p>When you specify <b>-reportonly</b>, <b>pnmpad</b> does not produce an <br/> output image. Instead, it writes to Standard Output a description of the <br/> padding it would have done without <b>-reportonly</b>.</p>
<p>That description is one line of text, containing 6 decimal numbers of <br/> pixels, separated by spaces:</p>

<ul> <li>left padding</li> <li>right padding</li> <li>top padding</li> <li>bottom padding</li> <li>output width</li> <li>output height  </li>
</ul>
<p>Example:</p>
<pre>    
      4 3 0 2 100 100
    
</pre>
<p>One use for this is to make padding which is fancier than the black and <br/> white that <b>pnmpad</b> can do.</p>
<p>In the following example, we pad an image with 10 pixels of gray all <br/> around, without knowing the original image dimensions beforehand. We do <br/> this by generating a gray image with <b>pbmmake</b> and then pasting the <br/> subject image into the middle of it.</p>
<p>The example uses shell arrays, such as exist in Bash, but not Dash.</p>

<pre>    
    pad=($(pnmpad -reportonly -left=10 -right=10 -top=10 -bottom=10 input.ppm))
    pbmmake -gray ${pad[4]} ${pad[5]} | \
      pnmpaste input.ppm ${pad[0]} ${pad[2]} -
    
</pre>

 <h2>HISTORY</h2>
<p>The command line syntax was originally more of a traditional Unix syntax, <br/> with single-character margin size options <b>-l</b>, <b>-r</b>, <b>-t</b>, <br/> and <b>-b</b> that took arguments concatenated to the option name, such <br/> as <b>-l50</b>. This is in contrast to the more modern syntax used by <br/> essentially all Netpbm programs, in which an option such as <b>-left</b> <br/> (which can still be abbreviated <b>-l</b>) must have its name and value as <br/> separate command line arguments (e.g. <b>-l 50</b>).</p>
<p> <br/> The new syntax was accepted and the old syntax deprecated and removed from <br/> documentation in Netpbm 9.25 (March 2002), and was no longer accepted in <br/> Netpbm 11.05 (December 2023).</p>
<p> <br/> The code was broken for most of that time so that an attempt to use the old <br/> syntax would fail anyway. The bug was discovered only in testing; no user <br/> ever reported encountering it.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pbmmake/">pbmmake</a></b>(1), <b><a href="/docs/linux/man/1-pnmpaste/">pnmpaste</a></b>(1), <b><a href="/docs/linux/man/1-pamcut/">pamcut</a></b>(1), <b><a href="/docs/linux/man/1-pnmcrop/">pnmcrop</a></b>(1), <b><a href="/docs/linux/man/1-pamcomp/">pamcomp</a></b>(1), <b><a href="/docs/linux/man/1-pnmmargin/">pnmmargin</a></b>(1), <b>pbm</b>(1)</p>

 <h2>AUTHOR</h2>
<p>Copyright (C) 2002 by Martin van Beilen</p>
<p>Copyright (C) 1990 by Angus Duggan</p>
<p>Copyright (C) 1989 by Jef Poskanzer.</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. This software is provided &quot;as is&quot; without express or implied warranty.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pnmpad.html</b></dd>
</dl>
