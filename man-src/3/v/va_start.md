---
title: "va_start(3)"
name: "va_start"
section: "3"
letter: "v"
url: "/docs/linux/man/3-va_start/"
description: "stdarg, va_start, va_arg, va_end, va_copy – variable argument lists"
---

<p>stdarg, va_start, va_arg, va_end, va_copy – variable argument lists</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdarg.h&gt;
void va_start(va_list ap, last);
type va_arg(va_list ap, type);
void va_end(va_list ap);
void va_copy(va_list dest, va_list src);</code></pre><h2>DESCRIPTION</h2>
<p>A function may be called with a varying number of arguments of varying types. The include file <i>&lt;stdarg.h&gt;</i> declares a type <i>va_list</i> and defines three macros for stepping through a list of arguments whose number and types are not known to the called function.</p>
<p>The called function must declare an object of type <i>va_list</i> which is used by the macros <b>va_start</b>(), <b>va_arg</b>(), and <b>va_end</b>().</p> <h3>va_start()</h3>
<p>The <b>va_start</b>() macro initializes <i>ap</i> for subsequent use by <b>va_arg</b>() and <b>va_end</b>(), and must be called first.</p>
<p>The argument <i>last</i> is the name of the last argument before the variable argument list, that is, the last argument of which the calling function knows the type.</p>
<p>Because the address of this argument may be used in the <b>va_start</b>() macro, it should not be declared as a register variable, or as a function or an array type.</p> <h3>va_arg()</h3>
<p>The <b>va_arg</b>() macro expands to an expression that has the type and value of the next argument in the call. The argument <i>ap</i> is the <i>va_list</i> <i>ap</i> initialized by <b>va_start</b>(). Each call to <b>va_arg</b>() modifies <i>ap</i> so that the next call returns the next argument. The argument <i>type</i> is a type name specified so that the type of a pointer to an object that has the specified type can be obtained simply by adding a * to <i>type</i>.</p>
<p>The first use of the <b>va_arg</b>() macro after that of the <b>va_start</b>() macro returns the argument after <i>last</i>. Successive invocations return the values of the remaining arguments.</p>
<p>If there is no next argument, or if <i>type</i> is not compatible with the type of the actual next argument (as promoted according to the default argument promotions), random errors will occur.</p>
<p>If <i>ap</i> is passed to a function that uses <b>va_arg(</b><i>ap</i><b>,</b><i>type</i><b>),</b> then the value of <i>ap</i> is undefined after the return of that function.</p> <h3>va_end()</h3>
<p>Each invocation of <b>va_start</b>() must be matched by a corresponding invocation of <b>va_end</b>() in the same function. After the call <b>va_end(</b><i>ap</i><b>)</b> the variable <i>ap</i> is undefined. Multiple traversals of the list, each bracketed by <b>va_start</b>() and <b>va_end</b>() are possible. <b>va_end</b>() may be a macro or a function.</p> <h3>va_copy()</h3>
<p>The <b>va_copy</b>() macro copies the (previously initialized) variable argument list <i>src</i> to <i>dest</i>. The behavior is as if <b>va_start</b>() were applied to <i>dest</i> with the same <i>last</i> argument, followed by the same number of <b>va_arg</b>() invocations that was used to reach the current state of <i>src</i>.</p>
<p>An obvious implementation would have a <i>va_list</i> be a pointer to the stack frame of the variadic function. In such a setup (by far the most common) there seems nothing against an assignment</p>

<pre>va_list aq = ap;
</pre><p>Unfortunately, there are also systems that make it an array of pointers (of length 1), and there one needs</p>

<pre>va_list aq;
*aq = *ap;
</pre><p>Finally, on systems where arguments are passed in registers, it may be necessary for <b>va_start</b>() to allocate memory, store the arguments there, and also an indication of which argument is next, so that <b>va_arg</b>() can step through the list. Now <b>va_end</b>() can free the allocated memory again. To accommodate this situation, C99 adds a macro <b>va_copy</b>(), so that the above assignment can be replaced by</p>

<pre>va_list aq;
va_copy(aq, ap);
...
va_end(aq);
</pre><p>Each invocation of <b>va_copy</b>() must be matched by a corresponding invocation of <b>va_end</b>() in the same function. Some systems that do not supply <b>va_copy</b>() have <b>__va_copy</b> instead, since that was the name used in the draft proposal.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>va_start (), va_end (), va_copy ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr> <tr> <td>va_arg ()</td> <td>Thread safety</td> <td>MT-Safe race:ap</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>va_start</b>()</dt> 
 
<dt><b>va_arg</b>()</dt> 
 
<dt><b>va_end</b>()</dt> 
<dd>C89, POSIX.1-2001.</dd> 
<dt><b>va_copy</b>()</dt> 
<dd>C99, POSIX.1-2001.</dd>
</dl> <h2>CAVEATS</h2>
<p>Unlike the historical <b>varargs</b> macros, the <b>stdarg</b> macros do not permit programmers to code a function with no fixed arguments. This problem generates work mainly when converting <b>varargs</b> code to <b>stdarg</b> code, but it also creates difficulties for variadic functions that wish to pass all of their arguments on to a function that takes a <i>va_list</i> argument, such as <b><a href="/docs/linux/man/3-vfprintf/">vfprintf</a></b>(3).</p> <h2>EXAMPLES</h2>
<p>The function <i>foo</i> takes a string of format characters and prints out the argument associated with each format character based on the type.</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;stdarg.h&gt;
void
foo(char *fmt, ...)   /* '...' is C syntax for a variadic function */
{
    va_list ap;
    int d;
    char c;
    char *s;
    va_start(ap, fmt);
    while (*fmt)
        switch (*fmt++) {
        case 's':              /* string */
            s = va_arg(ap, char *);
            printf(&quot;string %s\n&quot;, s);
            break;
        case 'd':              /* int */
            d = va_arg(ap, int);
            printf(&quot;int %d\n&quot;, d);
            break;
        case 'c':              /* char */
            /* need a cast here since va_arg only
               takes fully promoted types */
            c = (char) va_arg(ap, int);
            printf(&quot;char %c\n&quot;, c);
            break;
        }
    va_end(ap);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-vprintf/">vprintf</a></b>(3), <b><a href="/docs/linux/man/3-vscanf/">vscanf</a></b>(3), <b><a href="/docs/linux/man/3-vsyslog/">vsyslog</a></b>(3)</p>
