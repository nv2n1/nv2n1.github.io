---
title: "stdint.h(7)"
name: "stdint-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-stdint-h/"
description: "stdint.h – integer types"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>stdint.h – integer types</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Some of the functionality described on this reference page extends the ISO C standard. Applications shall define the appropriate feature test macro (see the System Interfaces volume of POSIX.1‐2017, <i>Section 2.2</i>, <i>The Compilation Environment</i>) to enable the visibility of these symbols in this header.</p>
<p>The <i>&lt;stdint.h&gt;</i> header shall declare sets of integer types having specified widths, and shall define corresponding sets of macros. It shall also define macros that specify limits of integer types corresponding to types defined in other standard headers.</p>
<dl> 
<dt><b>Note:</b></dt> 
<dd>The ``width'' of an integer type is the number of bits used to store its value in a pure binary system; the actual type may use more bits than that (for example, a 28-bit type could be stored in 32 bits of actual storage). An <i>N</i>-bit signed type has values in the range -2<i>N</i>-1 or 1-2<i>N</i>-1 to 2<i>N</i>-1-1, while an <i>N</i>-bit unsigned type has values in the range 0 to 2<i>N</i>-1.</dd>
</dl>
<p>Types are defined in the following categories:</p>
<dl> 
<dt> *</dt> 
<dd>Integer types having certain exact widths</dd> 
<dt> *</dt> 
<dd>Integer types having at least certain specified widths</dd> 
<dt> *</dt> 
<dd>Fastest integer types having at least certain specified widths</dd> 
<dt> *</dt> 
<dd>Integer types wide enough to hold pointers to objects</dd> 
<dt> *</dt> 
<dd>Integer types having greatest width</dd>
</dl>
<p>(Some of these types may denote the same type.)</p>
<p>Corresponding macros specify limits of the declared types and construct suitable constants.</p>
<p>For each type described herein that the implementation provides, the <i>&lt;stdint.h&gt;</i> header shall declare that <b>typedef</b> name and define the associated macros. Conversely, for each type described herein that the implementation does not provide, the <i>&lt;stdint.h&gt;</i> header shall not declare that <b>typedef</b> name, nor shall it define the associated macros. An implementation shall provide those types described as required, but need not provide any of the others (described as optional).</p> <h3>Integer Types</h3>
<p>When <b>typedef</b> names differing only in the absence or presence of the initial <i>u</i> are defined, they shall denote corresponding signed and unsigned types as described in the ISO/IEC 9899:1999 standard, Section 6.2.5; an implementation providing one of these corresponding types shall also provide the other.</p>
<p>In the following descriptions, the symbol <i>N</i> represents an unsigned decimal integer with no leading zeros (for example, 8 or 24, but not 04 or 048).</p>
<dl> 
<dt> *</dt> 
<dd>Exact-width integer types</dd>
</dl> <p>The <b>typedef</b> name <b>int</b><i>N</i><b>_t</b> designates a signed integer type with width <i>N</i>, no padding bits, and a two's-complement representation. Thus, <b>int8_t</b> denotes a signed integer type with a width of exactly 8 bits.</p>
<p>The <b>typedef</b> name <b>uint</b><i>N</i><b>_t</b> designates an unsigned integer type with width <i>N</i>. Thus, <b>uint24_t</b> denotes an unsigned integer type with a width of exactly 24 bits.</p>
<p>The following types are required:</p>

<pre><b>int8_t</b>
<b>int16_t</b>
<b>int32_t</b>
<b>uint8_t</b>
<b>uint16_t</b>
<b>uint32_t</b></pre>
<p>If an implementation provides integer types with width 64 that meet these requirements, then the following types are required: <b>int64_t</b> <b>uint64_t</b></p>
<p>In particular, this will be the case if any of the following are true:</p>
<dl> 
<dt>--</dt> 
<dd>The implementation supports the _POSIX_V7_ILP32_OFFBIG programming environment and the application is being built in the _POSIX_V7_ILP32_OFFBIG programming environment (see the Shell and Utilities volume of POSIX.1‐2017, <i>c99</i>, Programming Environments).</dd> 
<dt>--</dt> 
<dd>The implementation supports the _POSIX_V7_LP64_OFF64 programming environment and the application is being built in the _POSIX_V7_LP64_OFF64 programming environment.</dd> 
<dt>--</dt> 
<dd>The implementation supports the _POSIX_V7_LPBIG_OFFBIG programming environment and the application is being built in the _POSIX_V7_LPBIG_OFFBIG programming environment.</dd>
</dl>
<p>All other types of this form are optional.</p> <dl> 
<dt> *</dt> 
<dd>Minimum-width integer types</dd>
</dl> <p>The <b>typedef</b> name <b>int_least</b><i>N</i><b>_t</b> designates a signed integer type with a width of at least <i>N</i>, such that no signed integer type with lesser size has at least the specified width. Thus, <b>int_least32_t</b> denotes a signed integer type with a width of at least 32 bits.</p>
<p>The <b>typedef</b> name <b>uint_least</b><i>N</i><b>_t</b> designates an unsigned integer type with a width of at least <i>N</i>, such that no unsigned integer type with lesser size has at least the specified width. Thus, <b>uint_least16_t</b> denotes an unsigned integer type with a width of at least 16 bits.</p>
<p>The following types are required: <b>int_least8_t</b> <b>int_least16_t</b> <b>int_least32_t</b> <b>int_least64_t</b> <b>uint_least8_t</b> <b>uint_least16_t</b> <b>uint_least32_t</b> <b>uint_least64_t</b></p>
<p>All other types of this form are optional.</p> <dl> 
<dt> *</dt> 
<dd>Fastest minimum-width integer types</dd>
</dl> <p>Each of the following types designates an integer type that is usually fastest to operate with among all integer types that have at least the specified width.</p>
<p>The designated type is not guaranteed to be fastest for all purposes; if the implementation has no clear grounds for choosing one type over another, it will simply pick some integer type satisfying the signedness and width requirements.</p>
<p>The <b>typedef</b> name <b>int_fast</b><i>N</i><b>_t</b> designates the fastest signed integer type with a width of at least <i>N</i>. The <b>typedef</b> name <b>uint_fast</b><i>N</i><b>_t</b> designates the fastest unsigned integer type with a width of at least <i>N</i>.</p>
<p>The following types are required: <b>int_fast8_t</b> <b>int_fast16_t</b> <b>int_fast32_t</b> <b>int_fast64_t</b> <b>uint_fast8_t</b> <b>uint_fast16_t</b> <b>uint_fast32_t</b> <b>uint_fast64_t</b></p>
<p>All other types of this form are optional.</p> <dl> 
<dt> *</dt> 
<dd>Integer types capable of holding object pointers</dd>
</dl> <p>The following type designates a signed integer type with the property that any valid pointer to <b>void</b> can be converted to this type, then converted back to a pointer to <b>void</b>, and the result will compare equal to the original pointer: <b>intptr_t</b></p>
<p>The following type designates an unsigned integer type with the property that any valid pointer to <b>void</b> can be converted to this type, then converted back to a pointer to <b>void</b>, and the result will compare equal to the original pointer: <b>uintptr_t</b></p>
<p>On XSI-conformant systems, the <b>intptr_t</b> and <b>uintptr_t</b> types are required; otherwise, they are optional.</p> <dl> 
<dt> *</dt> 
<dd>Greatest-width integer types</dd>
</dl> <p>The following type designates a signed integer type capable of representing any value of any signed integer type: <b>intmax_t</b></p>
<p>The following type designates an unsigned integer type capable of representing any value of any unsigned integer type: <b>uintmax_t</b></p>
<p>These types are required.</p> <dl> 
<dt><b>Note:</b></dt> 
<dd>Applications can test for optional types by using the corresponding limit macro from <i>Limits of Specified-Width Integer Types</i>.</dd>
</dl> <h3>Limits of Specified-Width Integer Types</h3>
<p>The following macros specify the minimum and maximum limits of the types declared in the <i>&lt;stdint.h&gt;</i> header. Each macro name corresponds to a similar type name in <i>Integer Types</i>.</p>
<p>Each instance of any defined macro shall be replaced by a constant expression suitable for use in <b>#if</b> preprocessing directives, and this expression shall have the same type as would an expression that is an object of the corresponding type converted according to the integer promotions. Its implementation-defined value shall be equal to or greater in magnitude (absolute value) than the corresponding value given below, with the same sign, except where stated to be exactly the given value.</p>
<dl> 
<dt> *</dt> 
<dd>Limits of exact-width integer types</dd>
</dl> <dl> 
<dt>--</dt> 
<dd>Minimum values of exact-width signed integer types:</dd>
</dl> <dl> 
<dt>{INT<i>N</i>_MIN}</dt> 
<dd>Exactly -( <math> <mrow><mn>2</mn><mo fontstyle="italic">^</mo><mi>N</mi><mi>-1</mi></mrow> </math> )</dd>
</dl> <dl> 
<dt>--</dt> 
<dd>Maximum values of exact-width signed integer types:</dd>
</dl> <dl> 
<dt>{INT<i>N</i>_MAX}</dt> 
<dd>Exactly <math> <mrow><mn>2</mn><mo fontstyle="italic">^</mo><mi>N</mi><mi>-1</mi></mrow> </math> -1</dd>
</dl> <dl> 
<dt>--</dt> 
<dd>Maximum values of exact-width unsigned integer types:</dd>
</dl> <dl> 
<dt>{UINT<i>N</i>_MAX}</dt> 
<dd>Exactly <math> <mrow><mn>2</mn><mo fontstyle="italic">^</mo><mi>N</mi></mrow> </math> -1</dd>
</dl> <dl> 
<dt> *</dt> 
<dd>Limits of minimum-width integer types</dd>
</dl> <dl> 
<dt>--</dt> 
<dd>Minimum values of minimum-width signed integer types:</dd>
</dl> <dl> 
<dt>{INT_LEAST<i>N</i>_MIN}</dt> 
<dd>-( <math> <mrow><mn>2</mn><mo fontstyle="italic">^</mo><mi>N</mi><mi>-1</mi></mrow> </math> -1)</dd>
</dl> <dl> 
<dt>--</dt> 
<dd>Maximum values of minimum-width signed integer types:</dd>
</dl> <dl> 
<dt>{INT_LEAST<i>N</i>_MAX}</dt> 
<dd> <math> <mrow><mn>2</mn><mo fontstyle="italic">^</mo><mi>N</mi><mi>-1</mi></mrow> </math> -1</dd>
</dl> <dl> 
<dt>--</dt> 
<dd>Maximum values of minimum-width unsigned integer types:</dd>
</dl> <dl> 
<dt>{UINT_LEAST<i>N</i>_MAX}</dt> 
<dd> <math> <mrow><mn>2</mn><mo fontstyle="italic">^</mo><mi>N</mi></mrow> </math> -1</dd>
</dl> <dl> 
<dt> *</dt> 
<dd>Limits of fastest minimum-width integer types</dd>
</dl> <dl> 
<dt>--</dt> 
<dd>Minimum values of fastest minimum-width signed integer types:</dd>
</dl> <dl> 
<dt>{INT_FAST<i>N</i>_MIN}</dt> 
<dd>-( <math> <mrow><mn>2</mn><mo fontstyle="italic">^</mo><mi>N</mi><mi>-1</mi></mrow> </math> -1)</dd>
</dl> <dl> 
<dt>--</dt> 
<dd>Maximum values of fastest minimum-width signed integer types:</dd>
</dl> <dl> 
<dt>{INT_FAST<i>N</i>_MAX}</dt> 
<dd> <math> <mrow><mn>2</mn><mo fontstyle="italic">^</mo><mi>N</mi><mi>-1</mi></mrow> </math> -1</dd>
</dl> <dl> 
<dt>--</dt> 
<dd>Maximum values of fastest minimum-width unsigned integer types:</dd>
</dl> <dl> 
<dt>{UINT_FAST<i>N</i>_MAX}</dt> 
<dd> <math> <mrow><mn>2</mn><mo fontstyle="italic">^</mo><mi>N</mi></mrow> </math> -1</dd>
</dl> <dl> 
<dt> *</dt> 
<dd>Limits of integer types capable of holding object pointers</dd>
</dl> <dl> 
<dt>--</dt> 
<dd>Minimum value of pointer-holding signed integer type:</dd>
</dl> <dl> 
<dt>{INTPTR_MIN}</dt> 
<dd>-( <math> <mrow><mn>2</mn><mo fontstyle="italic">^</mo><mn>15</mn></mrow> </math> -1)</dd>
</dl> <dl> 
<dt>--</dt> 
<dd>Maximum value of pointer-holding signed integer type:</dd>
</dl> <dl> 
<dt>{INTPTR_MAX}</dt> 
<dd> <math> <mrow><mn>2</mn><mo fontstyle="italic">^</mo><mn>15</mn></mrow> </math> -1</dd>
</dl> <dl> 
<dt>--</dt> 
<dd>Maximum value of pointer-holding unsigned integer type:</dd>
</dl> <dl> 
<dt>{UINTPTR_MAX}</dt> 
<dd> <math> <mrow><mn>2</mn><mo fontstyle="italic">^</mo><mn>16</mn></mrow> </math> -1</dd>
</dl> <dl> 
<dt> *</dt> 
<dd>Limits of greatest-width integer types</dd>
</dl> <dl> 
<dt>--</dt> 
<dd>Minimum value of greatest-width signed integer type:</dd>
</dl> <dl> 
<dt>{INTMAX_MIN}</dt> 
<dd>-( <math> <mrow><mn>2</mn><mo fontstyle="italic">^</mo><mn>63</mn></mrow> </math> -1)</dd>
</dl> <dl> 
<dt>--</dt> 
<dd>Maximum value of greatest-width signed integer type:</dd>
</dl> <dl> 
<dt>{INTMAX_MAX}</dt> 
<dd> <math> <mrow><mn>2</mn><mo fontstyle="italic">^</mo><mn>63</mn></mrow> </math> -1</dd>
</dl> <dl> 
<dt>--</dt> 
<dd>Maximum value of greatest-width unsigned integer type:</dd>
</dl> <dl> 
<dt>{UINTMAX_MAX}</dt> 
<dd> <math> <mrow><mn>2</mn><mo fontstyle="italic">^</mo><mn>64</mn></mrow> </math> -1</dd>
</dl> <h3>Limits of Other Integer Types</h3>
<p>The following macros specify the minimum and maximum limits of integer types corresponding to types defined in other standard headers.</p>
<p>Each instance of these macros shall be replaced by a constant expression suitable for use in <b>#if</b> preprocessing directives, and this expression shall have the same type as would an expression that is an object of the corresponding type converted according to the integer promotions. Its implementation-defined value shall be equal to or greater in magnitude (absolute value) than the corresponding value given below, with the same sign.</p>
<dl> 
<dt> *</dt> 
<dd>Limits of <b>ptrdiff_t</b>:</dd>
</dl> <dl> 
<dt>{PTRDIFF_MIN}</dt> 
<dd>-65535</dd> 
<dt>{PTRDIFF_MAX}</dt> 
<dd>+65535</dd>
</dl> <dl> 
<dt> *</dt> 
<dd>Limits of <b>sig_atomic_t</b>:</dd>
</dl> <dl> 
<dt>{SIG_ATOMIC_MIN}</dt> 
<dd>See below.</dd> 
<dt>{SIG_ATOMIC_MAX}</dt> 
<dd>See below.</dd>
</dl> <dl> 
<dt> *</dt> 
<dd>Limit of <b>size_t</b>:</dd>
</dl> <dl> 
<dt>{SIZE_MAX}</dt> 
<dd>65535</dd>
</dl> <dl> 
<dt> *</dt> 
<dd>Limits of <b>wchar_t</b>:</dd>
</dl> <dl> 
<dt>{WCHAR_MIN}</dt> 
<dd>See below.</dd> 
<dt>{WCHAR_MAX}</dt> 
<dd>See below.</dd>
</dl> <dl> 
<dt> *</dt> 
<dd>Limits of <b>wint_t</b>:</dd>
</dl> <dl> 
<dt>{WINT_MIN}</dt> 
<dd>See below.</dd> 
<dt>{WINT_MAX}</dt> 
<dd>See below.</dd>
</dl> <p>If <b>sig_atomic_t</b> (see the <i>&lt;signal.h&gt;</i> header) is defined as a signed integer type, the value of {SIG_ATOMIC_MIN} shall be no greater than -127 and the value of {SIG_ATOMIC_MAX} shall be no less than 127; otherwise, <b>sig_atomic_t</b> shall be defined as an unsigned integer type, and the value of {SIG_ATOMIC_MIN} shall be 0 and the value of {SIG_ATOMIC_MAX} shall be no less than 255.</p>
<p>If <b>wchar_t</b> (see the <i>&lt;stddef.h&gt;</i> header) is defined as a signed integer type, the value of {WCHAR_MIN} shall be no greater than -127 and the value of {WCHAR_MAX} shall be no less than 127; otherwise, <b>wchar_t</b> shall be defined as an unsigned integer type, and the value of {WCHAR_MIN} shall be 0 and the value of {WCHAR_MAX} shall be no less than 255.</p>
<p>If <b>wint_t</b> (see the <i>&lt;wchar.h&gt;</i> header) is defined as a signed integer type, the value of {WINT_MIN} shall be no greater than -32767 and the value of {WINT_MAX} shall be no less than 32767; otherwise, <b>wint_t</b> shall be defined as an unsigned integer type, and the value of {WINT_MIN} shall be 0 and the value of {WINT_MAX} shall be no less than 65535.</p> <h3>Macros for Integer Constant Expressions</h3>
<p>The following macros expand to integer constant expressions suitable for initializing objects that have integer types corresponding to types defined in the <i>&lt;stdint.h&gt;</i> header. Each macro name corresponds to a similar type name listed under <i>Minimum-width integer types</i> and <i>Greatest-width integer</i> <i>types</i>.</p>
<p>Each invocation of one of these macros shall expand to an integer constant expression suitable for use in <b>#if</b> preprocessing directives. The type of the expression shall have the same type as would an expression that is an object of the corresponding type converted according to the integer promotions. The value of the expression shall be that of the argument.</p>
<p>The argument in any instance of these macros shall be an unsuffixed integer constant with a value that does not exceed the limits for the corresponding type.</p>
<dl> 
<dt> *</dt> 
<dd>Macros for minimum-width integer constant expressions</dd>
</dl> <p>The macro <i>INTN_C</i>(<i>value</i>) shall expand to an integer constant expression corresponding to the type <b>int_least</b><i>N</i><b>_t</b>. The macro <i>UINTN_C</i>(<i>value</i>) shall expand to an integer constant expression corresponding to the type <b>uint_least</b><i>N</i><b>_t</b>. For example, if <b>uint_least64_t</b> is a name for the type <b>unsigned long long</b>, then <i>UINT64_C</i>(0x123) might expand to the integer constant 0x123ULL.</p> <dl> 
<dt> *</dt> 
<dd>Macros for greatest-width integer constant expressions</dd>
</dl> <p>The following macro expands to an integer constant expression having the value specified by its argument and the type <b>intmax_t</b>: INTMAX_C(<i>value</i>)</p>
<p>The following macro expands to an integer constant expression having the value specified by its argument and the type <b>uintmax_t</b>: UINTMAX_C(<i>value</i>)</p> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The <i>&lt;stdint.h&gt;</i> header is a subset of the <i>&lt;inttypes.h&gt;</i> header more suitable for use in freestanding environments, which might not support the formatted I/O functions. In some environments, if the formatted conversion support is not wanted, using this header instead of the <i>&lt;inttypes.h&gt;</i> header avoids defining such a large number of macros. <br/>
</p>
<p>As a consequence of adding <b>int8_t</b>, the following are true:</p>
<dl> 
<dt> *</dt> 
<dd>A byte is exactly 8 bits.</dd> 
<dt> *</dt> 
<dd>{CHAR_BIT} has the value 8, {SCHAR_MAX} has the value 127, {SCHAR_MIN} has the value -128, and {UCHAR_MAX} has the value 255.</dd>
</dl>
<p>(The POSIX standard explicitly requires 8-bit char and two's-complement arithmetic.)</p> <h2>FUTURE DIRECTIONS</h2>
<p><b>typedef</b> names beginning with <b>int</b> or <b>uint</b> and ending with _t may be added to the types defined in the <i>&lt;stdint.h&gt;</i> header. Macro names beginning with INT or UINT and ending with _MAX, _MIN, or _C may be added to the macros defined in the <i>&lt;stdint.h&gt;</i> header.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;inttypes.h&gt;</b></i>, <i><b>&lt;signal.h&gt;</b></i>, <i><b>&lt;stddef.h&gt;</b></i>, <i><b>&lt;wchar.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i>Section 2.2</i>, <i>The Compilation Environment</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
