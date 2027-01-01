---
title: "convert_T(3)"
name: "convert_t"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert_t/"
description: "Explicit_conversions_with_convert_T() – Explicit type conversions using convert_T()"
---

<p>Explicit_conversions_with_convert_T() – Explicit type conversions using convert_T()</p> <h3></h3>
<table> <tr> <td>convert_<i>destType</i>(<i>sourceType</i>) <i>destType</i> convert_<i>destType</i>&lt;_sat&gt;&lt;<i>roundingMode</i>&gt; (<i>sourceType</i>) <i>destTypen</i> convert_<i>destTypen</i>&lt;_sat&gt;&lt;<i>roundingMode</i>&gt; (<i>sourceType</i>)</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>Explicit conversions may be performed using the convert_destType(sourceType) suite of functions. These provide a full set of type conversions between supported types (see <b>scalarDataTypes</b>(3clc)) except for the following types: <b>bool</b>, <b>half</b>, <b>size_t</b>, <b>ptrdiff_t</b>, <b>intptr_t</b>, <b>uintptr_t</b>, and <b>void</b>.</p>
<p>The number of elements in the source and destination vectors must match.</p>
<p>The behavior of the conversion may be modified by one or two optional modifiers that specify saturation for out-of-range inputs and rounding behavior.</p>
<p>The full form of the scalar convert function is:</p>
 <pre><i>destType</i>
convert_<i>destType</i>&lt;_sat&gt;&lt;<i>_roundingMode</i>&gt;(<i>sourceType</i>)</pre> <p>The full form of the vector convert function is:</p>
 <pre><i>destTypen</i>
convert_<i>destTypen</i>&lt;_sat&gt;&lt;<i>_roundingMode</i>&gt;(<i>sourceTypen</i>)</pre><p>Conversions are available for the following scalar types: <b>char</b>, <b>uchar</b>, <b>short</b>, <b>ushort</b>, <b>int</b>, <b>uint</b>, <b>long</b>, <b>ulong</b>, <b>float</b>, and built-in vector types derived therefrom. The operand and result type must have the same number of elements. The operand and result type may be the same type in which case the conversion has no effect on the type or value of an expression.</p><p>Conversions between integer types follow the conversion rules specified in sections 6.3.1.1 and 6.3.1.3 of the C99 specification except for out-of-range behavior and saturated conversions which are described in section 6.2.3.3 below. Rounding Modes.PP Conversions to and from floating-point type shall conform to IEEE-754 rounding rules. Conversions may have an optional rounding mode modifier described in the table below.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Modifier</b></td> <td><b>Rounding Mode Description</b></td> </tr> <tr> <td> _rte</td> <td> Round to nearest even</td> </tr> <tr> <td> _rtz</td> <td> Round towards zero</td> </tr> <tr> <td> _rtp</td> <td> Round toward positive infinity</td> </tr> <tr> <td> _rtn</td> <td> Round toward negative infinity</td> </tr> <tr> <td> no modifier specified</td> <td> Use the default rounding mode for this destination type, _rtz for conversion to integers or the default rounding mode for conversion to floating-point types.</td> </tr>
</table>

<p>By default, conversions to integer type use the _rtz (round toward zero) rounding mode and conversions to floating-point type use the default rounding mode. The only default floating-point rounding mode supported is round to nearest even, i.e the default rounding mode will be _rte for floating-point types.</p>
<p>For conversions to floating-point format, when a finite source value exceeds the maximum representable finite floating-point destination value, the rounding mode will affect whether the result is the maximum finite floating point value or infinity of same sign as the source value, per IEEE-754 rules for rounding.</p>
<p>Out-of-Range Behavior and Saturated Conversions</p>
<p>When the conversion operand is either greater than the greatest representable destination value or less than the least representable destination value, it is said to be out-of-range. The result of out-of-range conversion is determined by the conversion rules specified by the C99 specification in section 6.3. When converting from a floating-point type to integer type, the behavior is implementation-defined.</p>
<p>Conversions to integer type may opt to convert using the optional saturated mode by appending the _sat modifier to the conversion function name. When in saturated mode, values that are outside the representable range shall clamp to the nearest representable value in the destination format. (NaN should be converted to 0).</p>
<p>Conversions to floating-point type shall conform to IEEE-754 rounding rules. The _sat modifier may not be used for conversions to floating-point formats.</p> <h3>Examples</h3>
<p>In the following example, <b>convert_int4</b> converts a <b>uchar4</b> vector u to an <b>int4</b> vector c:</p>
<table> <tr> <td>uchar4 u; int4 c = convert_int4(u);</td> </tr>
</table>

<p>In the following example, <b>convert_int</b> converts a float scalar f to an int scalar i:</p>
<table> <tr> <td>float f; int i = convert_int(f);</td> </tr>
</table>
 <h3></h3>
<p>Example:</p>
<table> <tr> <td>short4 s; // negative values clamped to 0 ushort4 u = convert_ushort4_sat( s ); // values &gt; CHAR_MAX converted to CHAR_MAX // values &lt; CHAR_MIN converted to CHAR_MIN char4 c = convert_char4_sat( s );</td> </tr>
</table>
 <h3></h3>
<p>Example:</p>
<table> <tr> <td>float4 f; // values implementation defined for // f &gt; INT_MAX, f &lt; INT_MIN or NaN int4 i = convert_int4( f ); // values &gt; INT_MAX clamp to INT_MAX, values &lt; INT_MIN clamp // to INT_MIN. NaN should produce 0. // The _rtz rounding mode is // used to produce the integer values. int4 i2 = convert_int4_sat( f ); // similar to convert_int4, except that // floating-point values are rounded to the nearest // integer instead of truncated int4 i3 = convert_int4_rte( f ); // similar to convert_int4_sat, except that // floating-point values are rounded to the // nearest integer instead of truncated int4 i4 = convert_int4_sat_rte( f );</td> </tr>
</table>
 <h3></h3>
<p>Example:</p>
<table> <tr> <td>int4 i; // convert ints to floats using the default rounding mode. float4 f = convert_float4( i ); // convert ints to floats. integer values that cannot // be exactly represented as floats should round up to the // next representable float. float4 f = convert_float4_rtp( i );</td> </tr>
</table>
 <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>scalarDataTypes</b>(3clc), <b>vectorDataTypes</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 207, section 6.2.3 - Explicit Conversions</p>
