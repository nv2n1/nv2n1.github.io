---
title: "float.h(7)"
name: "float-h"
section: "7"
letter: "f"
url: "/docs/linux/man/7-float-h/"
description: "float.h – floating types"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>float.h – floating types</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;float.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The functionality described on this reference page is aligned with the ISO C standard. Any conflict between the requirements described here and the ISO C standard is unintentional. This volume of POSIX.1‐2017 defers to the ISO C standard.</p>
<p>The characteristics of floating types are defined in terms of a model that describes a representation of floating-point numbers and values that provide information about an implementation's floating-point arithmetic.</p>
<p>The following parameters are used to define the model for each floating-point type:</p>
<dl> 
<dt><i>s</i></dt> 
<dd>Sign (±1).</dd> 
<dt><i>b</i></dt> 
<dd>Base or radix of exponent representation (an integer &gt;1).</dd> 
<dt><i>e</i></dt> 
<dd>Exponent (an integer between a minimum <math> <mrow><mi>e</mi><mo>_</mo><mi>min</mi></mrow> </math> and a maximum <math> <mrow><mi>e</mi><mo>_</mo><mi>max</mi></mrow> </math> ).</dd> 
<dt><i>p</i></dt> 
<dd>Precision (the number of base-<i>b</i> digits in the significand).</dd> 
 
<dd> <math> <mrow><mi>f</mi><mo>_</mo><mi>k</mi></mrow> </math> &quot; 6 Non-negative integers less than <i>b</i> (the significand digits).</dd>
</dl>
<p>A floating-point number <i>x</i> is defined by the following model:</p>
<p> <math> <mrow><mi>x</mi><mo fontstyle="italic"> </mo><mo>=</mo><mo fontstyle="italic"> </mo><mi fontstyle="italic">sb</mi><mo fontstyle="italic">^</mo><mi>e</mi><mo fontstyle="italic"> </mo><mo fontstyle="italic"> </mo><munderover><mo>∑</mo><mrow><mi>k</mi><mo>=</mo><mn>1</mn></mrow><mi>p</mi></munderover><mo fontstyle="italic"> </mo><mi>f</mi><mo>_</mo><mi>k</mi><mo fontstyle="italic"> </mo><mo fontstyle="italic"> </mo><mi>b</mi><mo fontstyle="italic">^</mo><mo fontstyle="italic"> </mo><mo>-</mo><mi>k</mi><mo>,</mo><mo fontstyle="italic"> </mo><mi>e</mi><mo>_</mo><mi>min</mi><mo fontstyle="italic"> </mo><mo fontstyle="italic"> </mo><mo>≤</mo><mo fontstyle="italic"> </mo><mi>e</mi><mo fontstyle="italic"> </mo><mo>≤</mo><mo fontstyle="italic"> </mo><mi>e</mi><mo>_</mo><mi>max</mi><mo fontstyle="italic"> </mo></mrow> </math>
</p>
<p>In addition to normalized floating-point numbers ( <math> <mrow><mi>f</mi><mo>_</mo><mn>1</mn></mrow> </math> &gt;0 if <i>x</i>≠0), floating types may be able to contain other kinds of floating-point numbers, such as subnormal floating-point numbers (<i>x</i>≠0, <i>e</i>= <math> <mrow><mi>e</mi><mo>_</mo><mi>min</mi></mrow> </math> , <math> <mrow><mi>f</mi><mo>_</mo><mn>1</mn></mrow> </math> =0) and unnormalized floating-point numbers (<i>x</i>≠0, <i>e</i>&gt; <math> <mrow><mi>e</mi><mo>_</mo><mi>min</mi></mrow> </math> , <math> <mrow><mi>f</mi><mo>_</mo><mn>1</mn></mrow> </math> =0), and values that are not floating-point numbers, such as infinities and NaNs. A <i>NaN</i> is an encoding signifying Not-a-Number. A <i>quiet NaN</i> propagates through almost every arithmetic operation without raising a floating-point exception; a <i>signaling NaN</i> generally raises a floating-point exception when occurring as an arithmetic operand.</p>
<p>An implementation may give zero and non-numeric values, such as infinities and NaNs, a sign, or may leave them unsigned. Wherever such values are unsigned, any requirement in POSIX.1‐2008 to retrieve the sign shall produce an unspecified sign and any requirement to set the sign shall be ignored.</p>
<p>The accuracy of the floating-point operations (<b>'+'</b>, <b>'-'</b>, <b>'*'</b>, <b>'/'</b>) and of the functions in <i>&lt;math.h&gt;</i> and <i>&lt;complex.h&gt;</i> that return floating-point results is implementation-defined, as is the accuracy of the conversion between floating-point internal representations and string representations performed by the functions in <i>&lt;stdio.h&gt;</i>, <i>&lt;stdlib.h&gt;</i>, and <i>&lt;wchar.h&gt;</i>. The implementation may state that the accuracy is unknown.</p>
<p>All integer values in the <i>&lt;float.h&gt;</i> header, except FLT_ROUNDS, shall be constant expressions suitable for use in <b>#if</b> preprocessing directives; all floating values shall be constant expressions. All except DECIMAL_DIG, FLT_EVAL_METHOD, FLT_RADIX, and FLT_ROUNDS have separate names for all three floating-point types. The floating-point model representation is provided for all values except FLT_EVAL_METHOD and FLT_ROUNDS.</p>
<p>The rounding mode for floating-point addition is characterized by the implementation-defined value of FLT_ROUNDS:</p>
<dl> 
<dt>-1</dt> 
<dd>Indeterminable.</dd> 
<dt> 0</dt> 
<dd>Toward zero.</dd> 
<dt> 1</dt> 
<dd>To nearest.</dd> 
<dt> 2</dt> 
<dd>Toward positive infinity.</dd> 
<dt> 3</dt> 
<dd>Toward negative infinity.</dd>
</dl>
<p>All other values for FLT_ROUNDS characterize implementation-defined rounding behavior.</p>
<p>The values of operations with floating operands and values subject to the usual arithmetic conversions and of floating constants are evaluated to a format whose range and precision may be greater than required by the type. The use of evaluation formats is characterized by the implementation-defined value of FLT_EVAL_METHOD:</p>
<dl> 
<dt>-1</dt> 
<dd>Indeterminable.</dd> 
<dt> 0</dt> 
<dd>Evaluate all operations and constants just to the range and precision of the type.</dd> 
<dt> 1</dt> 
<dd>Evaluate operations and constants of type <b>float</b> and <b>double</b> to the range and precision of the <b>double</b> type; evaluate <b>long double</b> operations and constants to the range and precision of the <b>long double</b> type.</dd> 
<dt> 2</dt> 
<dd>Evaluate all operations and constants to the range and precision of the <b>long double</b> type.</dd>
</dl>
<p>All other negative values for FLT_EVAL_METHOD characterize implementation-defined behavior.</p>
<p>The <i>&lt;float.h&gt;</i> header shall define the following values as constant expressions with implementation-defined values that are greater or equal in magnitude (absolute value) to those shown, with the same sign.</p>
<dl> 
<dt> *</dt> 
<dd>Radix of exponent representation, <i>b</i>.</dd>
</dl> <dl> 
<dt>FLT_RADIX</dt> 
<dd>2</dd>
</dl> <dl> 
<dt> *</dt> 
<dd>Number of base-FLT_RADIX digits in the floating-point significand, <i>p</i>.</dd>
</dl> <dl> 
<dt>FLT_MANT_DIG</dt> 
 
<dt>DBL_MANT_DIG</dt> 
 
<dt>LDBL_MANT_DIG</dt> 

</dl> <dl> 
<dt> *</dt> 
<dd>Number of decimal digits, <i>n</i>, such that any floating-point number in the widest supported floating type with <math> <mrow><mi>p</mi><mo>_</mo><mi>max</mi></mrow> </math> radix <i>b</i> digits can be rounded to a floating-point number with <i>n</i> decimal digits and back again without change to the value.</dd>
</dl> <p> <math> <mrow><mtable><mtr><mtd><mi>p</mi><mo>_</mo><mi>max</mi><mo fontstyle="italic"> </mo><mo fontstyle="italic"> </mo><mi fontstyle="italic">log</mi><mo>_</mo><mn>10</mn><mo fontstyle="italic"> </mo><mo fontstyle="italic"> </mo><mi>b</mi></mtd></mtr><mtr><mtd><mfenced open="⌈" close="⌉"><mrow><mo fontstyle="italic"> </mo><mn>1</mn><mo fontstyle="italic"> </mo><mo>+</mo><mo fontstyle="italic"> </mo><mi>p</mi><mo>_</mo><mi>max</mi><mo fontstyle="italic"> </mo><mo fontstyle="italic"> </mo><mi fontstyle="italic">log</mi><mo>_</mo><mn>10</mn><mo fontstyle="italic"> </mo><mo fontstyle="italic"> </mo><mi>b</mi></mrow></mfenced></mtd></mtr></mtable><mo fontstyle="italic"> </mo><mo fontstyle="italic"> </mo><mtable><mtr><mtd><mi>if</mi><mo fontstyle="italic"> </mo><mi>b</mi><mo fontstyle="italic"> </mo><mi fontstyle="italic">is</mi><mo fontstyle="italic"> </mo><mi>a</mi><mo fontstyle="italic"> </mo><mi fontstyle="italic">power</mi><mo fontstyle="italic"> </mo><mi fontstyle="italic">of</mi><mo fontstyle="italic"> </mo><mn>10</mn></mtd></mtr><mtr><mtd><mi fontstyle="italic">otherwise</mi></mtd></mtr></mtable></mrow> </math>
</p>
<dl> 
<dt>DECIMAL_DIG</dt> 
<dd>10</dd>
</dl><dl> 
<dt> *</dt> 
<dd>Number of decimal digits, <i>q</i>, such that any floating-point number with <i>q</i> decimal digits can be rounded into a floating-point number with <i>p</i> radix <i>b</i> digits and back again without change to the <i>q</i> decimal digits.</dd>
</dl> <p> <math> <mrow><mtable><mtr><mtd><mi>p</mi><mo fontstyle="italic"> </mo><mi fontstyle="italic">log</mi><mo>_</mo><mn>10</mn><mo fontstyle="italic"> </mo><mo fontstyle="italic"> </mo><mi>b</mi></mtd></mtr><mtr><mtd><mfenced open="⌊" close="⌋"><mrow><mo fontstyle="italic"> </mo><mo>(</mo><mi>p</mi><mo fontstyle="italic"> </mo><mo>−</mo><mo fontstyle="italic"> </mo><mn>1</mn><mo>)</mo><mo fontstyle="italic"> </mo><mi fontstyle="italic">log</mi><mo>_</mo><mn>10</mn><mo fontstyle="italic"> </mo><mo fontstyle="italic"> </mo><mi>b</mi><mo fontstyle="italic"> </mo></mrow></mfenced></mtd></mtr></mtable><mo fontstyle="italic"> </mo><mo fontstyle="italic"> </mo><mtable><mtr><mtd><mi>if</mi><mo fontstyle="italic"> </mo><mi>b</mi><mo fontstyle="italic"> </mo><mi fontstyle="italic">is</mi><mo fontstyle="italic"> </mo><mi>a</mi><mo fontstyle="italic"> </mo><mi fontstyle="italic">power</mi><mo fontstyle="italic"> </mo><mi fontstyle="italic">of</mi><mo fontstyle="italic"> </mo><mn>10</mn></mtd></mtr><mtr><mtd><mi fontstyle="italic">otherwise</mi></mtd></mtr></mtable></mrow> </math>
</p>
<dl> 
<dt>FLT_DIG</dt> 
<dd>6</dd> 
<dt>DBL_DIG</dt> 
<dd>10</dd> 
<dt>LDBL_DIG</dt> 
<dd>10</dd>
</dl> <dl> 
<dt> *</dt> 
<dd>Minimum negative integer such that FLT_RADIX raised to that power minus 1 is a normalized floating-point number, <math> <mrow><mi>e</mi><mo>_</mo><mi>min</mi></mrow> </math> .</dd>
</dl> <dl> 
<dt>FLT_MIN_EXP</dt> 
 
<dt>DBL_MIN_EXP</dt> 
 
<dt>LDBL_MIN_EXP</dt> 

</dl> <dl> 
<dt> *</dt> 
<dd>Minimum negative integer such that 10 raised to that power is in the range of normalized floating-point numbers.</dd>
</dl> <p> <math> <mrow><mfenced open="⌈" close="⌉"><mrow><mo fontstyle="italic"> </mo><mi fontstyle="italic">log</mi><mo>_</mo><mn>10</mn><mo fontstyle="italic"> </mo><mo fontstyle="italic"> </mo><mi>b</mi><mo fontstyle="italic">^</mo><mo fontstyle="italic"> </mo><mrow><mi>e</mi><mo>_</mo><mi>min</mi><mo fontstyle="italic"> </mo><mo fontstyle="italic"> </mo><mo fontstyle="italic">^</mo><mo fontstyle="italic"> </mo><mo>-</mo><mn>1</mn></mrow><mo fontstyle="italic"> </mo></mrow></mfenced></mrow> </math>
</p>
<dl> 
<dt>FLT_MIN_10_EXP</dt> 
<dd>-37</dd> 
<dt>DBL_MIN_10_EXP</dt> 
<dd>-37</dd> 
<dt>LDBL_MIN_10_EXP</dt> 
<dd>-37</dd>
</dl> <dl> 
<dt> *</dt> 
<dd>Maximum integer such that FLT_RADIX raised to that power minus 1 is a representable finite floating-point number, <math> <mrow><mi>e</mi><mo>_</mo><mi>max</mi></mrow> </math> .</dd>
</dl> <dl> 
<dt>FLT_MAX_EXP</dt> 
 
<dt>DBL_MAX_EXP</dt> 
 
<dt>LDBL_MAX_EXP</dt> 

</dl>
<p>Additionally, FLT_MAX_EXP shall be at least as large as FLT_MANT_DIG, DBL_MAX_EXP shall be at least as large as DBL_MANT_DIG, and LDBL_MAX_EXP shall be at least as large as LDBL_MANT_DIG; which has the effect that FLT_MAX, DBL_MAX, and LDBL_MAX are integral.</p> <dl> 
<dt> *</dt> 
<dd>Maximum integer such that 10 raised to that power is in the range of representable finite floating-point numbers.</dd>
</dl> <p> <math> <mrow><mfenced open="⌊" close="⌋"><mrow><mo fontstyle="italic"> </mo><mi fontstyle="italic">log</mi><mo>_</mo><mn>10</mn><mo fontstyle="italic"> </mo><mo>(</mo><mo>(</mo><mn>1</mn><mo fontstyle="italic"> </mo><mo>−</mo><mo fontstyle="italic"> </mo><mi>b</mi><mo fontstyle="italic">^</mo><mo fontstyle="italic"> </mo><mo>-</mo><mi>p</mi><mo>)</mo><mo fontstyle="italic"> </mo><mi>b</mi><mo fontstyle="italic">^</mo><mi>e</mi><mo fontstyle="italic"> </mo><mo>_</mo><mi>max</mi><mo fontstyle="italic"> </mo><mo>)</mo><mo fontstyle="italic"> </mo></mrow></mfenced></mrow> </math>
</p>
<dl> 
<dt>FLT_MAX_10_EXP</dt> 
<dd>+37</dd> 
<dt>DBL_MAX_10_EXP</dt> 
<dd>+37</dd> 
<dt>LDBL_MAX_10_EXP</dt> 
<dd>+37</dd>
</dl> <p>The <i>&lt;float.h&gt;</i> header shall define the following values as constant expressions with implementation-defined values that are greater than or equal to those shown:</p>
<dl> 
<dt> *</dt> 
<dd>Maximum representable finite floating-point number.</dd>
</dl> <p> <math> <mrow><mo>(</mo><mn>1</mn><mo fontstyle="italic"> </mo><mo>−</mo><mo fontstyle="italic"> </mo><mi>b</mi><mo fontstyle="italic">^</mo><mo fontstyle="italic"> </mo><mo>-</mo><mi>p</mi><mo>)</mo><mo fontstyle="italic"> </mo><mi>b</mi><mo fontstyle="italic">^</mo><mi>e</mi><mo fontstyle="italic"> </mo><mo>_</mo><mi>max</mi><mo fontstyle="italic"> </mo></mrow> </math>
</p>
<dl> 
<dt>FLT_MAX</dt> 
<dd>1E+37</dd> 
<dt>DBL_MAX</dt> 
<dd>1E+37</dd> 
<dt>LDBL_MAX</dt> 
<dd>1E+37</dd>
</dl> <p>The <i>&lt;float.h&gt;</i> header shall define the following values as constant expressions with implementation-defined (positive) values that are less than or equal to those shown:</p>
<dl> 
<dt> *</dt> 
<dd>The difference between 1 and the least value greater than 1 that is representable in the given floating-point type, <math> <mrow><mi>b</mi><mo fontstyle="italic">^</mo><mo fontstyle="italic"> </mo><mrow><mn>1</mn><mo fontstyle="italic"> </mo><mo>−</mo><mo fontstyle="italic"> </mo><mi>p</mi></mrow></mrow> </math> .</dd>
</dl> <dl> 
<dt>FLT_EPSILON</dt> 
<dd>1E-5</dd> 
<dt>DBL_EPSILON</dt> 
<dd>1E-9</dd> 
<dt>LDBL_EPSILON</dt> 
<dd>1E-9</dd>
</dl> <dl> 
<dt> *</dt> 
<dd>Minimum normalized positive floating-point number, <math> <mrow><mi>b</mi><mo fontstyle="italic">^</mo><mo fontstyle="italic"> </mo><mrow><mi>e</mi><mo>_</mo><mi>min</mi><mo fontstyle="italic"> </mo><mo fontstyle="italic"> </mo><mo fontstyle="italic">^</mo><mo fontstyle="italic"> </mo><mo>-</mo><mn>1</mn></mrow></mrow> </math> .</dd>
</dl> <dl> 
<dt>FLT_MIN</dt> 
<dd>1E-37</dd> 
<dt>DBL_MIN</dt> 
<dd>1E-37</dd> 
<dt>LDBL_MIN</dt> 
<dd>1E-37</dd>
</dl> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>All known hardware floating-point formats satisfy the property that the exponent range is larger than the number of mantissa digits. The ISO C standard permits a floating-point format where this property is not true, such that the largest finite value would not be integral; however, it is unlikely that there will ever be hardware support for such a floating-point format, and it introduces boundary cases that portable programs should not have to be concerned with (for example, a non-integral DBL_MAX means that <i>ceil</i>() would have to worry about overflow). Therefore, this standard imposes an additional requirement that the largest representable finite value is integral.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;complex.h&gt;</b></i>, <i><b>&lt;math.h&gt;</b></i>, <i><b>&lt;stdio.h&gt;</b></i>, <i><b>&lt;stdlib.h&gt;</b></i>, <i><b>&lt;wchar.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
