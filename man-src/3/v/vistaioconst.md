---
title: "VistaIOConst(3)"
name: "vistaioconst"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioconst/"
description: "VistaIOConst – generate constants of the appropriate type"
---

<p>VistaIOConst – generate constants of the appropriate type</p> <h2>SYNOPSIS</h2>
<pre><code>VistaIOFloat VistaIOFloatConst (f)
VistaIODouble VistaIODoubleConst (f)
VistaIOBit VistaIOBitConst (i)
VistaIOUByte VistaIOUByteConst (i)
VistaIOSByte VistaIOSByteConst (i)
VistaIOShort VistaIOShortConst (i)
VistaIOLong VistaIOLongConst (i)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>f</i></dt> 
<dd>Specifies a floating-point constant.</dd> 
<dt><i>i</i></dt> 
<dd>Specifies an integer constant.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>In expressions that get executed within inner loops, you may wish to avoid unnecessary coercions between the C types <b>float</b> and <b>double</b>, or between <b>int</b> and <b>long</b>. By allowing you to specify constants of the appropriate type in a portable, platform-independent manner, these macros allow you to avoid unintended coercions.</p>
<p>In ANSI C, one can specify that a floating point constant is of type <b>float</b> be appending an <b>f</b> character to it. This can be used to avoid coercions in expressions involving other <b>float</b> values. For example, this fragment of code uses a <b>float</b> constant within its loop:</p>
 <pre><b>int i;</b>
<b>float f = 0.0;</b>
<b>for (i = 0; i &lt; 10000000; i++)</b>
<b>    f += 1.0f;</b></pre> <p>It runs about three times faster than this one, which uses a <b>double</b> constant:</p>
 <pre><b>int i;</b>
<b>float f = 0.0;</b>
<b>for (i = 0; i &lt; 10000000; i++)</b>
<b>    f += 1.0;</b></pre> <p>The <b>VistaIOFloatConst</b> and <b>VistaIODoubleConst</b> macros allow you to avoid unnecessary coercions in expressions involving values of type <b>VistaIOFloat</b> and <b>VistaIODouble</b>. Whether or not <b>VistaIOFloat</b> and <b>VistaIODouble</b> are equivalent to <b>float</b> and <b>double</b> may depend on what platform your code is being compiled for. Regardless, you can generate constants of the appropriate type by using the <b>VistaIOFloatConst</b> and <b>VistaIODoubleConst</b> macros. On a platform where <b>VistaIOFloat</b> is defined as <b>float</b>, <b>VistaIOFloatConst(1.0)</b> expands to <b>1.0f</b>; where <b>VistaIOFloat</b> is defined as <b>double</b>, it expands to <b>1.0</b>. Similarly, <b>VistaIODoubleConst</b> may or may not append an <b>f</b> character to the constant, depending on how <b>VistaIODouble</b> is defined.</p>
<p>Similarly, the <b>VistaIOBitConst</b>, <b>VistaIOUByteConst</b>, <b>VistaIOSByteConst</b>, <b>VistaIOShortConst</b>, and <b>VistaIOLongConst</b> take an integer constant; each one, depending on the platform, may or may not append an <b>l</b> character to the constant to specify that it is of type <b>long</b>. On platforms where <b>int</b> and <b>long</b> have different representations, using these macros may prevent unintended coercions between the two representations.</p>
<p>So if your want your inner loops to run blindingly fast on any platform, you should write them like this to avoid unnecessary coercions:</p>
 <pre><b>int i;</b>
<b>VistaIOFloat f = 0.0;</b>
<b>for (i = 0; i &lt; 10000000; i++)</b>
<b>    f += VistaIOFloatConst (1.0);</b></pre> <h2>SEE ALSO</h2>
<p><b>VistaIORepn</b>(3),</p>
 <h2>NOTES</h2>
<p>The macros can be used with a C compiler that doesn't meet the ANSI standard, but in that case they may not eliminate all type coercions between <b>float</b> and <b>double</b>.</p>
<p>If you're more concerned about your code being easy to read, you may be better off not using these macros.</p> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
