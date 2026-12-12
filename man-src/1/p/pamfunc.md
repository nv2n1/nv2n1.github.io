---

title: "pamfunc(1)"
name: "pamfunc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamfunc/"
description: "pamfunc – Apply a simple monadic arithmetic function to a Netpbm image"
---

<p> pamfunc &#8211; Apply a simple monadic arithmetic function to a Netpbm image</p>
<h2>SYNOPSIS</h2>
<p> <code>pamfunc</code> { <code>-multiplier=</code><i>realnum</i> | <code>-divisor=</code><i>realnum</i> | <code>-adder=</code><i>integer</i> | <code>-subtractor=</code><i>integer</i> | <code>-min=</code><i>wholenum</i> | <code>-max=</code><i>wholenum</i> <code>-andmask=</code><i>hexmask</i> <code>-ormask=</code><i>hexmask</i> <code>-xormask=</code><i>hexmask</i> <code>-not</code> <code>-shiftleft=</code><i>count</i> <code>-shiftright=</code><i>count</i> } [<i>filespec</i>] </p>
<p> All options can be abbreviated to their shortest unique prefix. You may use two hyphens instead of one. You may separate an option name and its value with white space instead of an equals sign. </p>
<h2>DESCRIPTION</h2>
<p> This program is part of <code><a href="/docs/linux/man/1-netpbm/">Netpbm</a></code>(1) </p>
<p> <code>pamfunc</code> reads a Netpbm image as input and produces a Netpbm image as output, with the same format, maxval, and dimensions as the input. <code>pamfunc</code> applies a simple transfer function to each sample in the input to generate the corresponding sample in the output. The options determine what function. </p>
<p> <code>pamarith</code> is the same thing for binary functions &#8212; it takes two images as input and applies a specified simple arithmetic function (e.g. addition) on pairs of samples from the two to produce the single output image. </p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-multiplier=</code><i>realnum</i></dt>
<dd>
<p> This option makes the transfer function that of multiplying by<br/>
&nbsp;&nbsp;<i>realnum</i>.&nbsp;&nbsp;<i>realnum</i>&nbsp;must be nonnegative.&nbsp;&nbsp;If the result<br/>
&nbsp;&nbsp;is greater than the image maxval, it is clipped to the maxval. </p>
<p> Where the input is a PGM or PPM image, this has the effect of<br/>
&nbsp;&nbsp;dimming or brightening it.&nbsp;&nbsp;For a different kind of brightening,<br/>
&nbsp;&nbsp;see <code><a href="/docs/linux/man/1-ppmbrighten/">ppmbrighten</a></code>(1)<br/>
&nbsp;and <code><a href="/docs/linux/man/1-ppmflash/">ppmflash</a></code>(1) </p>
<p> Also, see <code><a href="/docs/linux/man/1-ppmdim/">ppmdim</a></code>(1) , which does the<br/>
&nbsp;&nbsp;same thing as&nbsp;<code>pamfunc -multiplier</code>&nbsp;on a PPM image with a<br/>
&nbsp;&nbsp;multiplier between 0 and 1,<br/>
&nbsp;&nbsp;except it uses integer arithmetic, so it may be faster. </p>
<p> And <code><a href="/docs/linux/man/1-ppmfade/">ppmfade</a></code>(1)<br/>
&nbsp;can generate a whole<br/>
&nbsp;&nbsp;sequence of images of brightness declining to black or increasing to<br/>
&nbsp;&nbsp;white, if that&#8217;s what you want.<br/>
&nbsp;&nbsp;</p>
</dd><dt><code>-divisor=</code><i>realnum</i></dt>
<dd>
<p> This option makes the transfer function that of dividing by<br/>
&nbsp;&nbsp;<i>realnum</i>.&nbsp;&nbsp;<i>realnum</i>&nbsp;must be nonnegative.&nbsp;&nbsp;If the result<br/>
&nbsp;&nbsp;is greater than the image maxval, it is clipped to the maxval. </p>
<p> This is the same function as you would get with <code>-multiplier</code>,<br/>
&nbsp;&nbsp;specifying the multiplicative inverse of&nbsp;<i>realnum</i>.<br/>
&nbsp;&nbsp;</p>
</dd><dt><code>-adder=</code><i>integer</i></dt>
<dd>
<p> This option makes the transfer function that of adding<br/>
&nbsp;&nbsp;<i>wholenum</i>.&nbsp;&nbsp;If the result is greater than the image maxval,<br/>
&nbsp;&nbsp;it is clipped to the maxval.&nbsp;&nbsp;If it is less than zero, it is<br/>
&nbsp;&nbsp;clipped to zero. </p>
<p> Note that in mathematics, this entity is called an &#8216;addend,&#8217;<br/>
&nbsp;&nbsp;and an&nbsp;&#8216;adder&#8217;&nbsp;is a snake.&nbsp;&nbsp;We use&nbsp;&#8216;adder&#8217;&nbsp;because<br/>
&nbsp;&nbsp;it makes more sense.<br/>
&nbsp;&nbsp;</p>
</dd><dt><code>-subtractor=</code><i>integer</i></dt>
<dd>
<p> This option makes the transfer function that of subtracting<br/>
&nbsp;&nbsp;<i>wholenum</i>.&nbsp;&nbsp;If the result is greater than the image maxval,<br/>
&nbsp;&nbsp;it is clipped to the maxval.&nbsp;&nbsp;If it is less than zero, it is<br/>
&nbsp;&nbsp;clipped to zero. </p>
<p> Note that in mathematics, this entity is called a<br/>
&nbsp;&nbsp;&#8216;subtrahend&#8217;&nbsp;rather than a&nbsp;&#8216;subtractor.&#8217;&nbsp;&nbsp;We<br/>
&nbsp;&nbsp;use&nbsp;&#8216;subtractor&#8217;&nbsp;because it makes more sense. </p>
<p> This is the same function as you would get with <code>-adder</code>,<br/>
&nbsp;&nbsp;specifying the negative of&nbsp;<i>integer</i>.<br/>
&nbsp;&nbsp;</p>
</dd><dt><code>-min=</code><i>wholenum</i></dt>
<dd>
<p> This option makes the transfer function that of taking the<br/>
&nbsp;&nbsp;maximum of the argument and&nbsp;<i>wholenum</i>.&nbsp;&nbsp;I.e the minimum<br/>
&nbsp;&nbsp;value in the output will be&nbsp;<i>wholenum</i>. </p>
<p>&nbsp;&nbsp;If&nbsp;<i>wholenum</i>&nbsp;is greater than the maxval, though, every sample<br/>
&nbsp;&nbsp;in the output will be maxval. </p>
</dd><dt><code>-max=</code><i>wholenum</i></dt>
<dd>
<p> This option makes the transfer function that of taking the<br/>
&nbsp;&nbsp;minimum of the argument and&nbsp;<i>wholenum</i>.&nbsp;&nbsp;I.e the maximum<br/>
&nbsp;&nbsp;value in the output will be&nbsp;<i>wholenum</i>. </p>
<p>&nbsp;&nbsp;If&nbsp;<i>wholenum</i>&nbsp;is greater than the maxval, the function is<br/>
&nbsp;&nbsp;idempotent &#8212; the output is identical to the input.<br/>
&nbsp;&nbsp;</p>
</dd><dt><code>-andmask=</code><i>hexmask</i></dt>
<dd>
<p> This option makes the transfer function that of bitwise anding<br/>
&nbsp;&nbsp;with&nbsp;<i>hexmask</i>. </p>
<p> <i>hexmask</i> is in hexadecimal. Example: <tt>0f</tt> </p>
<p> See section Maxval for the special<br/>
&nbsp;&nbsp;meaning of maxval with respect to bit string operations such as<br/>
&nbsp;&nbsp;this. </p>
<p> This option was new in Netpbm 10.40 (September 2007). </p>
</dd><dt><code>-ormask=</code><i>hexmask</i></dt>
<dd>
<p> This option makes the transfer function that of bitwise<br/>
&nbsp;&nbsp;inclusive oring with&nbsp;<i>hexmask</i>. </p>
<p> This is analogous to <code>-andmask</code>. </p>
<p> This option was new in Netpbm 10.40 (September 2007). </p>
</dd><dt><code>-xormask=</code><i>hexmask</i></dt>
<dd>
<p> This option makes the transfer function that of bitwise<br/>
&nbsp;&nbsp;exclusive oring with&nbsp;<i>hexmask</i>. </p>
<p> This is analogous to <code>-andmask</code>. </p>
<p> This option was new in Netpbm 10.40 (September 2007). </p>
</dd><dt><code>-not</code></dt>
<dd>
<p> This option makes the transfer function that of bitwise logical<br/>
&nbsp;&nbsp;inversion&nbsp;(e.g. sample value 0xAA becomes 0x55). </p>
<p> See section Maxval for the special<br/>
&nbsp;&nbsp;meaning of maxval with respect to bit string operations such as<br/>
&nbsp;&nbsp;this. </p>
<p> <code>pnminvert</code> does the same thing for a bilevel visual image<br/>
&nbsp;&nbsp;which has maxval 1 or is of PBM type. </p>
<p> This option was new in Netpbm 10.40 (September 2007). </p>
</dd><dt><code>-shiftleft=</code><i>count</i></dt>
<dd>
<p> This option makes the transfer function that of bitwise shifting<br/>
&nbsp;&nbsp;left by&nbsp;<i>count</i>&nbsp;bits. </p>
<p> See section Maxval for the special<br/>
&nbsp;&nbsp;meaning of maxval with respect to bit string operations such as<br/>
&nbsp;&nbsp;this. </p>
<p> This option was new in Netpbm 10.40 (September 2007). </p>
</dd><dt><code>-shiftright=</code><i>count</i></dt>
<dd>
<p> This option makes the transfer function that of bitwise shifting<br/>
&nbsp;&nbsp;right by&nbsp;<i>count</i>&nbsp;bits. </p>
<p> This is analogous to <code>-shiftleft</code>. </p>
<p> This option was new in Netpbm 10.40 (September 2007). </p>
</dd></dl>
<h2>MAXVAL</h2>
<p> For the arithmetic functions, the maxval has no meaning. The function applies to the sample value as an integer. (Note that this differs from the usual interpretation of PAM samples as being a fraction of a maxval, but <i>does</i> produce more intuitive result: 2 times 5 is 10. </p>
<p> But with the bit string operations, the maxval has a special meaning. The functions in question are: <code>-andmask</code>, <code>-ormask</code>, <code>-xormask</code>, <code>-not</code>, <code>-shiftleft</code>, and <code>-shiftright</code>. </p>
<p> With these, each sample value the input image, and in the output image, represents a bit string, not a number. The maxval tells how wide the bit string is. The maxval must be a full binary count (a power of two minus one, such as 0xff) and the number of ones in it is the width of the bit string. </p>
<p> For a masking function, the mask value you specify must not have more significant bits than the width indicated by the maxval. </p>
<p> For a shifting operation, the shift count you specify must not be greater than the width indicated by the maxval. </p>
<p> The maxval of the output image is the same as that of the input image. </p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-ppmdim/">ppmdim</a></code>(1) , <code><a href="/docs/linux/man/1-ppmbrighten/">ppmbrighten</a></code>(1) , <code><a href="/docs/linux/man/1-pamdepth/">pamdepth</a></code>(1) , <code><a href="/docs/linux/man/1-pamarith/">pamarith</a></code>(1) , <code><a href="/docs/linux/man/1-pamsummcol/">pamsummcol</a></code>(1) , <code><a href="/docs/linux/man/1-pamsumm/">pamsumm</a></code>(1) , <code><a href="/docs/linux/man/1-ppmfade/">ppmfade</a></code>(1) , <code><a href="/docs/linux/man/1-pnminvert/">pnminvert</a></code>(1) , <code>pam</code>(1) , <code>pnm</code>(1) , </p>
<h2>HISTORY</h2>
<p> This program was added to Netpbm in Release 10.3 (June 2002). </p>
