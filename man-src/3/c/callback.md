---

title: "callback(3)"
name: "callback"
section: "3"
letter: "c"
url: "/docs/linux/man/3-callback/"
description: "callback – closures with variable arguments as first-class C functions"
---

<p>callback – closures with variable arguments as first-class C functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;callback.h&gt;
void function (void* data, va_alist alist)
{
  va_start_type(alist[, return_type]);
  arg = va_arg_type(alist[, arg_type]);
  va_return_type(alist[[, return_type], return_value]);
}
callback = alloc_callback(&amp;function, data);
free_callback(callback);
is_callback(callback)
callback_address(callback)
callback_data(callback)</code></pre><h2>DESCRIPTION</h2>
<p>These functions implement <i>closures</i> with variable arguments as first-class C functions.</p>
<p>Closures as <i>first-class C functions</i> means that they fit into a function pointer and can be called exactly like any other C function. Moreover, they can be called with variable arguments and can return variable return values.</p>
<p><i>callback</i><b> = alloc_callback(</b><i>&amp;function</i><b>, </b><i>data</i><b>)</b> allocates a callback. When <i>callback</i> gets called, it arranges to call <i>function</i>, passing <i>data</i> as first argument and, as second argument, the entire sequence of arguments passed to <i>callback</i>.</p>
<p>Function calling conventions differ considerably on different machines, therefore the arguments are accessed and the result value is stored through the same macros as used by the <i>vacall</i> package, see below.</p>
<p>The callbacks are functions with indefinite extent: <i>callback</i> is only deallocated when <b>free_callback(</b><i>callback</i><b>)</b> is called.</p>
<p><b>is_callback(</b><i>callback</i><b>)</b> checks whether the C function <i>callback</i> was produced by a call to <i>alloc_callback</i>. If this returns true, the arguments given to <i>alloc_callback</i> can be retrieved:</p> <p><b>callback_address(</b><i>callback</i><b>)</b> returns <i>&amp;function</i>,</p>
<p><b>callback_data(</b><i>callback</i><b>)</b> returns <i>data</i>.</p>  <h2>VACALL MACROS</h2>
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
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-vacall/">vacall</a></b>(3), <b><a href="/docs/linux/man/3-trampoline/">trampoline</a></b>(3).</p>
 <h2>BUGS</h2>
<p>The current implementations have been tested on a selection of common cases but there are probably still many bugs.</p>
<p>There are typically built-in limits on the size of the argument-list, which may also include the size of any structure arguments.</p>
<p>The decision whether a struct is to be returned in registers or in memory considers only the struct's size and alignment. This is inaccurate: for example, gcc on m68k-next returns <b>struct { char a,b,c; }</b> in registers and <b>struct { char a[3]; }</b> in memory, although both types have the same size and the same alignment.</p>
<p>The argument list can only be walked once.</p>
 <h2>NON-BUGS</h2>
<p>All information is passed in CPU registers and the stack. The <b>callback</b> package is therefore multithread-safe.</p>
 <h2>PORTING</h2>
<p>Porting <b>callback</b> consists in first porting the <b>vacall</b> and <b>trampoline</b> packages, then choosing a CPU register for passing the closure from <b>trampoline</b> to <b>vacall</b>. This register is normally the register designated by STATIC_CHAIN_REGNUM in the gcc source, file gcc-2.7.2/config/<i>cpu</i>/<i>cpu</i>.h.</p>
 <h2>AUTHOR</h2>
<p>Bruno Haible &lt;bruno@clisp.org&gt;</p>
 <h2>ACKNOWLEDGEMENTS</h2>
<p>Many ideas were cribbed from the gcc source.</p>
