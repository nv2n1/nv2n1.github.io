---
title: "stdarg.h(7)"
name: "stdarg-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-stdarg-h/"
description: "stdarg.h – handle variable argument list"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>stdarg.h – handle variable argument list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdarg.h&gt;
void va_start(va_list ap, argN);
void va_copy(va_list dest, va_list src);
type va_arg(va_list ap, type);
void va_end(va_list ap);</code></pre><h2>DESCRIPTION</h2>
<p>The functionality described on this reference page is aligned with the ISO C standard. Any conflict between the requirements described here and the ISO C standard is unintentional. This volume of POSIX.1‐2017 defers to the ISO C standard.</p>
<p>The <i>&lt;stdarg.h&gt;</i> header shall contain a set of macros which allows portable functions that accept variable argument lists to be written. Functions that have variable argument lists (such as <i>printf</i>()) but do not use these macros are inherently non-portable, as different systems use different argument-passing conventions.</p>
<p>The <i>&lt;stdarg.h&gt;</i> header shall define the <b>va_list</b> type for variables used to traverse the list.</p>
<p>The <i>va_start</i>() macro is invoked to initialize <i>ap</i> to the beginning of the list before any calls to <i>va_arg</i>().</p>
<p>The <i>va_copy</i>() macro initializes <i>dest</i> as a copy of <i>src</i>, as if the <i>va_start</i>() macro had been applied to <i>dest</i> followed by the same sequence of uses of the <i>va_arg</i>() macro as had previously been used to reach the present state of <i>src</i>. Neither the <i>va_copy</i>() nor <i>va_start</i>() macro shall be invoked to reinitialize <i>dest</i> without an intervening invocation of the <i>va_end</i>() macro for the same <i>dest</i>.</p>
<p>The object <i>ap</i> may be passed as an argument to another function; if that function invokes the <i>va_arg</i>() macro with parameter <i>ap</i>, the value of <i>ap</i> in the calling function is unspecified and shall be passed to the <i>va_end</i>() macro prior to any further reference to <i>ap</i>. The parameter <i>argN</i> is the identifier of the rightmost parameter in the variable parameter list in the function definition (the one just before the ...). If the parameter <i>argN</i> is declared with the <b>register</b> storage class, with a function type or array type, or with a type that is not compatible with the type that results after application of the default argument promotions, the behavior is undefined.</p>
<p>The <i>va_arg</i>() macro shall return the next argument in the list pointed to by <i>ap</i>. Each invocation of <i>va_arg</i>() modifies <i>ap</i> so that the values of successive arguments are returned in turn. The <i>type</i> parameter shall be a type name specified such that the type of a pointer to an object that has the specified type can be obtained simply by postfixing a <b>'*'</b> to type. If there is no actual next argument, or if <i>type</i> is not compatible with the type of the actual next argument (as promoted according to the default argument promotions), the behavior is undefined, except for the following cases:</p>
<dl> 
<dt> *</dt> 
<dd>One type is a signed integer type, the other type is the corresponding unsigned integer type, and the value is representable in both types.</dd> 
<dt> *</dt> 
<dd>One type is a pointer to <b>void</b> and the other is a pointer to a character type.</dd> 
<dt> *</dt> 
<dd>Both types are pointers.</dd>
</dl>
<p>Different types can be mixed, but it is up to the routine to know what type of argument is expected.</p>
<p>The <i>va_end</i>() macro is used to clean up; it invalidates <i>ap</i> for use (unless <i>va_start</i>() or <i>va_copy</i>() is invoked again).</p>
<p>Each invocation of the <i>va_start</i>() and <i>va_copy</i>() macros shall be matched by a corresponding invocation of the <i>va_end</i>() macro in the same function.</p>
<p>Multiple traversals, each bracketed by <i>va_start</i>() ... <i>va_end</i>(), are possible.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>This example is a possible implementation of <i>execl</i>():</p>
 <pre>#include &lt;stdarg.h&gt;</pre>
<pre>#define  MAXARGS     31</pre>
<pre>/*
 * execl is called by
 * execl(file, arg1, arg2, ..., (char *)(0));
 */
int execl(const char *file, const char *args, ...)
{
    va_list ap;
    char *array[MAXARGS +1];
    int argno = 0;</pre>
<pre>    va_start(ap, args);
    while (args != 0 &amp;&amp; argno &lt; MAXARGS)
    {
        array[argno++] = args;
        args = va_arg(ap, const char *);
    }
    array[argno] = (char *) 0;
    va_end(ap);
    return execv(file, array);
}</pre> <h2>APPLICATION USAGE</h2>
<p>It is up to the calling routine to communicate to the called routine how many arguments there are, since it is not always possible for the called routine to determine this in any other way. For example, <i>execl</i>() is passed a null pointer to signal the end of the list. The <i>printf</i>() function can tell how many arguments are there by the <i>format</i> argument.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>exec</i></i>, <i><i>fprintf</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
