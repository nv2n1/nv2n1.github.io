---
title: "vacall(3)"
name: "vacall"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vacall/"
description: "vacall – C functions called with variable arguments"
---

<p>vacall – C functions called with variable arguments</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vacall.h&gt;
extern void* vacall_function;
void function (va_alistalist)
{
  va_start_type(alist[, return_type]);
  arg = va_arg_type(alist[, arg_type]);
  va_return_type(alist[[, return_type], return_value]);
}
vacall_function = &amp;function;
val = ((return_type (*) ()) vacall) (arg1,arg2,...);</code></pre><h2>DESCRIPTION</h2>
<p>This set of macros permit a C function <i>function</i> to be called with variable arguments and to return variable return values. This is much like the <b><a href="/docs/linux/man/3-stdarg/">stdarg</a></b>(3) facility, but also allows the return value to be specified at run time.</p>
<p>Function calling conventions differ considerably on different machines, and <i>vacall</i> attempts to provide some degree of isolation from such architecture dependencies.</p>
<p>The function that can be called with any number and type of arguments and which will return any type of return value is <b>vacall</b>. It will do some magic and call the function stored in the variable <b>vacall_function</b>. If you want to make more than one use of <i>vacall</i>, use the <i><a href="/docs/linux/man/3-trampoline/">trampoline</a></i>(3) facility to store <i>&amp;function</i> into <b>vacall_function</b> just before calling <b>vacall</b>.</p>
<p>Within <i>function</i>, the following macros can be used to walk through the argument list and specify a return value:</p> <dl> 
<dt><b>va_start_</b><i>type</i><b>(</b><i>alist</i><b>[, </b><i>return_type</i><b>]);</b></dt> 
<dd>starts the walk through the argument list and specifies the return type.</dd> 
<dt><i>arg</i><b> = va_arg_</b><i>type</i><b>(</b><i>alist</i><b>[, </b><i>arg_type</i><b>]);</b></dt> 
<dd>fetches the next argument from the argument list.</dd> 
<dt><b>va_return_</b><i>type</i><b>(</b><i>alist</i><b>[[, </b><i>return_type</i><b>], </b><i>return_value</i><b>]);</b></dt> 
<dd>ends the walk through the argument list and specifies the return value.</dd>
</dl> <p>The <i>type</i> in <b>va_start_</b><i>type</i> and <b>va_return_</b><i>type</i> shall be one of <b>void</b>, <b>int</b>, <b>uint</b>, <b>long</b>, <b>ulong</b>, <b>longlong</b>, <b>ulonglong</b>, <b>double</b>, <b>struct</b>, <b>ptr</b> or (for ANSI C calling conventions only) <b>char</b>, <b>schar</b>, <b>uchar</b>, <b>short</b>, <b>ushort</b>, <b>float</b>, depending on the class of <i>return_type</i>.</p>
<p>The <i>type</i> specifiers in <b>va_start_</b><i>type</i> and <b>va_return_</b><i>type</i> must be the same. The <i>return_type</i> specifiers passed to <b>va_start_</b><i>type</i> and <b>va_return_</b><i>type</i> must be the same.</p>
<p>The <i>type</i> in <b>va_arg_</b><i>type</i> shall be one of <b>int</b>, <b>uint</b>, <b>long</b>, <b>ulong</b>, <b>longlong</b>, <b>ulonglong</b>, <b>double</b>, <b>struct</b>, <b>ptr</b> or (for ANSI C calling conventions only) <b>char</b>, <b>schar</b>, <b>uchar</b>, <b>short</b>, <b>ushort</b>, <b>float</b>, depending on the class of <i>arg_type</i>.</p>
<p>In <b>va_start_struct(</b><i>alist</i><b>, </b><i>return_type</i><b>, </b><i>splittable</i><b>);</b> the <i>splittable</i> flag specifies whether the struct <i>return_type</i> can be returned in registers such that every struct field fits entirely in a single register. This needs to be specified for structs of size 2*sizeof(long). For structs of size &lt;= sizeof(long), <i>splittable</i> is ignored and assumed to be 1. For structs of size &gt; 2*sizeof(long), <i>splittable</i> is ignored and assumed to be 0. There are some handy macros for this:</p>
<pre><b>va_word_splittable_1 (</b><i>type1</i><b>)</b>
<b>va_word_splittable_2 (</b><i>type1</i><b>, </b><i>type2</i><b>)</b>
<b>va_word_splittable_3 (</b><i>type1</i><b>, </b><i>type2</i><b>, </b><i>type3</i><b>)</b>
<b>va_word_splittable_4 (</b><i>type1</i><b>, </b><i>type2</i><b>, </b><i>type3</i><b>, </b><i>type4</i><b>)</b></pre><p>For a struct with three slots</p><pre><b>struct { </b><i>type1 id1</i><b>; </b><i>type2 id2</i><b>; </b><i>type3 id3</i><b>; }</b></pre><p>you can specify <i>splittable</i> as <b>va_word_splittable_3 (</b><i>type1</i><b>, </b><i>type2</i><b>, </b><i>type3</i><b>)</b> .</p> <h2>NOTES</h2>
<p>Functions which want to emulate Kernighan &amp; Ritchie style functions (i.e., in ANSI C, functions without a typed argument list) cannot use the <i>type</i> values <b>char</b>, <b>schar</b>, <b>uchar</b>, <b>short</b>, <b>ushort</b>, <b>float</b>. As prescribed by the default K&amp;R C expression promotions, they have to use <b>int</b> instead of <b>char</b>, <b>schar</b>, <b>uchar</b>, <b>short</b>, <b>ushort</b> and <b>double</b> instead of <b>float</b>.</p>
<p>The macros <b>va_start_longlong()</b>, <b>va_start_ulonglong()</b>, <b>va_return_longlong()</b>, <b>va_return_ulonglong()</b>, <b>va_arg_longlong()</b> and <b>va_arg_ulonglong()</b> work only if the C compiler has a working <b>long long</b> 64-bit integer type.</p>
<p>The struct types used in <b>va_start_struct()</b> and <b>va_struct()</b> must only contain (signed or unsigned) int, long, long long or pointer fields. Struct types containing (signed or unsigned) char, short, float, double or other structs are not supported.</p>
 <h2>EXAMPLE</h2>
<p>This example, a possible implementation of <b><a href="/docs/linux/man/3-execl/">execl</a></b>(3) on top of <b>execv</b>(2) using <b><a href="/docs/linux/man/3-stdarg/">stdarg</a></b>(3),</p>

<pre><b>#include &lt;stdarg.h&gt;</b>
<b>#define MAXARGS 100</b>
<b>/* execl is called by execl(file, arg1, arg2, ..., (char *)0); */</b>
<b>int execl (...)</b>
<b>{</b>
<b>  va_list ap;</b>
<b>  char* file;</b>
<b>  char* args[MAXARGS];</b>
<b>  int argno = 0;</b>
<b>  va_start (ap);</b>
<b>  file = va_arg(ap, char*);</b>
<b>  while ((args[argno] = va_arg(ap, char*)) != (char *)0)</b>
<b>    argno++;</b>
<b>  va_end (ap);</b>
<b>  return execv(file, args);</b>
<b>}</b>
</pre>
<p>looks like this using <b><a href="/docs/linux/man/3-vacall/">vacall</a></b>(3):</p>

<pre><b>#include &lt;vacall.h&gt;</b>
<b>#define MAXARGS 100</b>
<b>/* execl is called by vacall(file, arg1, arg2, ..., (char *)0); */</b>
<b>void execl (va_alist ap)</b>
<b>{</b>
<b>  char* file;</b>
<b>  char* args[MAXARGS];</b>
<b>  int argno = 0;</b>
<b>  int retval;</b>
<b>  va_start_int (ap);</b>
<b>  file = va_arg_ptr(ap, char*);</b>
<b>  while ((args[argno] = va_arg_ptr(ap, char*)) != (char *)0)</b>
<b>    argno++;</b>
<b>  retval = execv(file, args);</b>
<b>  va_return_int (ap, retval);</b>
<b>}</b>
<b>vacall_function = &amp;execl;</b>
</pre>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-stdarg/">stdarg</a></b>(3), <b><a href="/docs/linux/man/3-trampoline/">trampoline</a></b>(3), <b><a href="/docs/linux/man/3-callback/">callback</a></b>(3).</p>
 <h2>BUGS</h2>
<p>The current implementations have been tested on a selection of common cases but there are probably still many bugs.</p>
<p>There are typically built-in limits on the size of the argument-list, which may also include the size of any structure arguments.</p>
<p>The decision whether a struct is to be returned in registers or in memory considers only the struct's size and alignment. This is inaccurate: for example, gcc on m68k-next returns <b>struct { char a,b,c; }</b> in registers and <b>struct { char a[3]; }</b> in memory, although both types have the same size and the same alignment.</p>
<p>The argument list can only be walked once.</p>
<p>The use of the global variable <b>vacall_function</b> is not reentrant. This is fixed in the <b><a href="/docs/linux/man/3-callback/">callback</a></b>(3) package.</p>
 <h2>PORTING</h2>
<p>Knowledge about argument passing conventions can be found in the gcc source, file gcc-2.6.3/config/<i>cpu</i>/<i>cpu</i>.h, section &quot;Stack layout; function entry, exit and calling.&quot;</p>
<p>The implementation of varargs for gcc can be found in the gcc source, files gcc-2.6.3/ginclude/va*.h.</p>
<p>gcc's __builtin_saveregs() function is defined in the gcc source, file gcc-2.6.3/libgcc2.c.</p>
 <h2>AUTHOR</h2>
<p>Bruno Haible &lt;bruno@clisp.org&gt;</p>
 <h2>ACKNOWLEDGEMENTS</h2>
<p>Many ideas and a lot of code were cribbed from the gcc source.</p>
