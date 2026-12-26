---

title: "pamfunc(1)"
name: "pamfunc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamfunc/"
description: "pamfunc – Apply a simple monadic arithmetic function to a Netpbm image"
---

<p>pamfunc – Apply a simple monadic arithmetic function to a Netpbm image</p>
 <h2>SYNOPSIS</h2>
<p>pamfunc { -multiplier=realnum | -divisor=realnum | -adder=integer | -subtractor=integer | -min=wholenum | -max=wholenum -andmask=hexmask -ormask=hexmask -xormask=hexmask -not -shiftleft=count -shiftright=count [-changemaxval] } [filespec]</p><p>All options can be abbreviated to their shortest unique prefix. You may use two hyphens instead of one. You may separate an option name and its value with white space instead of an equals sign.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pamfunc</b> reads a Netpbm image as input and produces a Netpbm image as output, with the same format, and dimensions as the input. <b>pamfunc</b> applies a simple transfer function to each sample in the input to generate the corresponding sample in the output. The options determine what function.</p>
<p>The samples involved are PAM samples. If the input is PBM, PGM, or PPM, the output will be that same format, but <b>pamfunc</b> applies the functions to the PAM equivalent samples, yielding PAM equivalent samples. This can be nonintuitive in the PBM case.</p>

<p><b>pamarith</b> is the same thing for binary functions -- it takes two images as input and applies a specified simple arithmetic function (e.g. addition) on pairs of samples from the two to produce the single output image.</p>

 <h3>Values</h3>
<p>The functions fall into two categories: arithmetic (such as multiply by 5) and bit string (such as and with 01001000). For the arithmetic functions, the function arguments and results are the fraction that a sample is of the maxval, i.e. normal interpretation of PAM tuples. But for the bit string functions, the value is the the bit string whose value as a binary cipher is the sample value, and the maxval indicates the width of the bit string.</p>
<p><b>Arithmetic functions</b></p>
<p>The arithmetic functions are those selected by the options <b>-multiplier</b>, <b>-divisor</b>, <b>-adder</b>, <b>-subtractor</b>, <b>-min</b>, and <b>-max</b>.</p>
<p>As an example, consider an image with maxval 100 and a sample value of 10 and a function of &quot;multiply by 5.&quot; The argument to the function is 10/100 (0.1) and the result is 5 * 0.1 = 0.5. In the simplest case, the maxval of the output is also 100, so the output sample value is 0.5 * 100 = 50. As you can see, we could just talk about the sample values themselves instead of these fractions and get the same result (10 * 5 = 50), but we don't.</p>
<p>Where it makes a practical difference whether we consider the values to be the fraction of the maxval or the sample value alone is where <b>pamfunc</b> uses a different maxval in the output image than it finds in the input image. See <b>-changemaxval</b>.</p>
<p>So remember in reading the descriptions below that the values are 0.1 and 0.5 in this example, not 10 and 50. All arguments and results are in the range [0,1].</p>
<p><b>Bit string functions</b></p>
<p>The bit string functions are those selected by the options <b>-andmask</b>, <b>-ormask</b>, <b>-xormask</b>, <b>-not</b>, <b>-shiftleft</b>, and <b>-shiftright</b>.</p>
<p>With these functions, the maxval has a very different meaning than in normal Netpbm images: it tells how wide (how many bits) the bit string is. The maxval must be a full binary count (a power of two minus one, such as 0xff) and the number of ones in it is the width of the bit string.</p>
<p>As an example, consider an image with maxval 15 and a sample value of 5 and a function of &quot;and with 0100&quot;. The argument to the function is 0101 and the result is 0100.</p>
<p>In this example, it doesn't make any practical difference what we consider the width of the string to be, as long as it is at least 3. If the maxval were 255, the result would be the same. But with a bit shift operation, it matters. Consider shifting left by 2 bits. In the example, where the input value is 0101, the result is 0100. But if the maxval were 255, the result would be 00010100.</p>
<p>For a masking function, the mask value you specify must not have more significant bits than the width indicated by the maxval.</p>
<p>For a shifting operation, the shift count you specify must not be greater than the width indicated by the maxval.</p>
<p><b>PBM Oddness</b></p>
<p>If you're familiar with the PBM format, you may find <b>pamfunc</b>'s operation on PBM images to be nonintuitive. Because in PBM black is represented as 1 and white as 0 (1.0 and 0.0 normlized), you might be expecting adding 1 to white to yield black.</p>
<p>But the PBM format is irrelevant, because <b>pamfunc</b> operates on the numbers found in the PAM equivalent (see above). In a PAM black and white image, black is 0 and white is 1 (0.0 and 1.0 normalized). So white plus 1 (clipped to the maximum of 1.0) is white.</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pamfunc</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-multiplier=</b><i>realnum</i><b></b><i></i></dt> 
<dd> <p>This option makes the transfer function that of multiplying by <br/> <i>realnum</i>. <i>realnum</i> must be nonnegative. If the result <br/> is greater than one, it is clipped to one.</p> <p>Where the input is a PGM or PPM image, this has the effect of <br/> dimming or brightening it. For a different kind of brightening, <br/> see <b><b>pambrighten</b></b>(1) and <b><b>ppmflash</b></b>(1)</p> <p>Also, see <b><b>ppmdim</b></b>(1), which does the same <br/> thing as <b>pamfunc -multiplier</b> on a PPM image with a multiplier <br/> between zero and one, except it uses integer arithmetic, so it may be <br/> faster.</p> <p>And <b><b>ppmfade</b></b>(1) can generate a whole <br/> sequence of images of brightness declining to black or increasing to <br/> white, if that's what you want.</p>  </dd> 
<dt><b>-divisor=</b><i>realnum</i><b></b><i></i></dt> 
<dd> <p>This option makes the transfer function that of dividing by <br/> <i>realnum</i>. <i>realnum</i> must be nonnegative. If the result <br/> is greater than one, it is clipped to one.</p> <p>This is the same function as you would get with <b>-multiplier</b>, <br/> specifying the multiplicative inverse of <i>realnum</i>.</p>  </dd> 
<dt><b>-adder=</b><i>integer</i><b></b><i></i></dt> 
<dd> <p>This option makes the transfer function that of adding <br/> <i>integer</i>/<i>maxval</i>. If the result is greater than one, it is <br/> clipped to one. If it is less than zero, it is clipped to zero.</p> <p>Note that in mathematics, this entity is called an &quot;addend,&quot; <br/> and an &quot;adder&quot; is a snake. We use &quot;adder&quot; because <br/> it makes more sense.</p>  </dd> 
<dt><b>-subtractor=</b><i>integer</i><b></b><i></i></dt> 
<dd> <p>This option makes the transfer function that of subtracting <br/> <i>integer</i>/<i>maxval</i>. If the result is greater than one, it is <br/> clipped to one. If it is less than zero, it is clipped to zero.</p> <p>Note that in mathematics, this entity is called a <br/> &quot;subtrahend&quot; rather than a &quot;subtractor.&quot; We use <br/> &quot;subtractor&quot; because it makes more sense.</p> <p>This is the same function as you would get with <b>-adder</b>, <br/> specifying the negative of <i>integer</i>.</p>  </dd> 
<dt><b>-min=</b><i>wholenum</i><b></b><i></i></dt> 
<dd> <p>This option makes the transfer function that of taking the maximum of <br/> the argument and <i>wholenum</i>/<i>maxval</i>. I.e the minimum value in <br/> the output will be <i>wholenum</i>/<i>maxval</i>.</p> <p> <br/> If <i>wholenum</i>/<i>maxval</i> is greater than one, though, every value <br/> in the output will be one.</p>  </dd> 
<dt><b>-max=</b><i>wholenum</i><b></b><i></i></dt> 
<dd> <p>This option makes the transfer function that of taking the minimum of <br/> the argument and <i>wholenum</i>/<i>maxval</i>. I.e the maximum value in <br/> the output will be <i>wholenum</i>/<i>maxval</i>.</p> <p> <br/> If <i>wholenum</i>/<i>maxval</i> is greater than one, the function is <br/> idempotent -- the output is identical to the input.</p>  </dd> 
<dt><b>-andmask=</b><i>hexmask</i><b></b><i></i></dt> 
<dd> <p>This option makes the transfer function that of bitwise anding <br/> with <i>hexmask</i>.</p> <p><i>hexmask</i> is in hexadecimal. Example: 0f</p> <p>This option was new in Netpbm 10.40 (September 2007).</p>  </dd> 
<dt><b>-ormask=</b><i>hexmask</i><b></b><i></i></dt> 
<dd> <p>This option makes the transfer function that of bitwise <br/> inclusive oring with <i>hexmask</i>.</p> <p>This is analogous to <b>-andmask</b>.</p> <p>This option was new in Netpbm 10.40 (September 2007).</p>  </dd> 
<dt><b>-xormask=</b><i>hexmask</i><b></b><i></i></dt> 
<dd> <p>This option makes the transfer function that of bitwise <br/> exclusive oring with <i>hexmask</i>.</p> <p>This is analogous to <b>-andmask</b>.</p> <p>This option was new in Netpbm 10.40 (September 2007).</p>  </dd> 
<dt><b>-not</b></dt> 
<dd> <p>This option makes the transfer function that of bitwise logical <br/> inversion (e.g. sample value 0xAA becomes 0x55).</p> <p><b>pnminvert</b> does the same thing for a bilevel visual image <br/> which has maxval 1 or is of PBM type.</p> <p>This option was new in Netpbm 10.40 (September 2007).</p>  </dd> 
<dt><b>-shiftleft=</b><i>count</i><b></b><i></i></dt> 
<dd> <p>This option makes the transfer function that of bitwise shifting <br/> left by <i>count</i> bits.</p> <p>This option was new in Netpbm 10.40 (September 2007).</p>  </dd> 
<dt><b>-shiftright=</b><i>count</i><b></b><i></i></dt> 
<dd> <p>This option makes the transfer function that of bitwise shifting <br/> right by <i>count</i> bits.</p> <p>This is analogous to <b>-shiftleft</b>.</p> <p>This option was new in Netpbm 10.40 (September 2007).</p>  </dd> 
<dt><b>-changemaxval</b></dt> 
<dd> <p>This option tells <b>pamfunc</b> to use a different maxval in the output image than the maxval of the input image, if it helps. By default, the maxval of the output is unchanged from the input and <b>pamfunc</b> modifies the sample values as necessary to perform the operation.</p> <p>But there is one case where <b>pamfunc</b> can achieve the same result just by changing the maxval and leaving the sample values unchanged: dividing by a number 1 or greater, or multiplying by a number 1 or less. For example, to halve all of the values, <b>pamfunc</b> can just double the maxval.</p> <p>With <b>-changemaxval</b>, <b>pamfunc</b> will do just that.</p> <p>As the Netpbm formats have a maximum maxval of 65535, for large divisors, <b>pamfunc</b> may not be able to use this method.</p> <p>An advantage of dividing by changing the maxval is that you don't lose precision. The higher maxval means higher precision. For example, consider an image with a maxval of 100 and sample value of 10. You divide by 21 and then multiply by 21 again. If <b>pamfunc</b> does this by changing the sample values while retaining maxval 100, the division will result in a sample value of 0 and the multiplication will also result in zero. But if <b>pamfunc</b> instead keeps the sample value 10 and changes the maxval, the division will result in a maxval of 2100 and the multiplication will change it back to 100, and the round trip is idempotent.</p> <p>This option was new in Netpbm 10.65 (December 2013).</p>     </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ppmdim/">ppmdim</a></b>(1), <b>pambrighten</b>(1), <b><a href="/docs/linux/man/1-pamdepth/">pamdepth</a></b>(1), <b><a href="/docs/linux/man/1-pamarith/">pamarith</a></b>(1), <b><a href="/docs/linux/man/1-pamsummcol/">pamsummcol</a></b>(1), <b><a href="/docs/linux/man/1-pamsumm/">pamsumm</a></b>(1), <b><a href="/docs/linux/man/1-ppmfade/">ppmfade</a></b>(1), <b><a href="/docs/linux/man/1-pnminvert/">pnminvert</a></b>(1), <b>pam</b>(1), <b>pnm</b>(1),</p>
 <h2>HISTORY</h2>
<p>This program was added to Netpbm in Release 10.3 (June 2002).</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pamfunc.html</b></dd>
</dl>
