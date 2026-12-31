---

title: "avcall(3)"
name: "avcall"
section: "3"
letter: "a"
url: "/docs/linux/man/3-avcall/"
description: "avcall – build a C argument list incrementally and call a C function on it."
---

<p>avcall – build a C argument list incrementally and call a C function on it.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;avcall.h&gt;
av_alist alist;
av_start_type(alist, &amp;func [[, return_type], &amp;return_value ]);
av_type(alist, [arg_type,] value);
av_call(alist);</code></pre><h2>DESCRIPTION</h2>
<p>This set of macros builds an argument list for a C function and calls the function on it. It significantly reduces the amount of `glue' code required for parsers, debuggers, imbedded interpreters, C extensions to application programs and other situations where collections of functions need to be called on lists of externally-supplied arguments.</p>
<p>Function calling conventions differ considerably on different machines and <i>avcall</i> attempts to provide some degree of isolation from such architecture dependencies.</p>
<p>The interface is like <b><a href="/docs/linux/man/3-stdarg/">stdarg</a></b>(3) in reverse. All of the macros return 0 for success, &lt; 0 for failure (e.g., argument list overflow or type-not-supported).</p> <dl> 
<dt>(1)</dt> 
<dd><b>#include &lt;avcall.h&gt;</b> <pre>and declare the argument list structure
<b>av_alist </b><i>alist</i><b>;</b></pre> </dd> 
<dt>(2)</dt> 
<dd>Set any special flags. This is architecture and compiler dependent. Compiler options that affect passing conventions may need to be flagged by <b>#define</b>s before the <b>#include &lt;avcall.h&gt;</b> statement. However, the <i>configure</i> script should have determined which <b>#define</b>s are needed and put them at the top of <b>avcall.h</b>.</dd> 
<dt>(3)</dt> 
<dd>Initialize the alist with the function address and return value pointer (if any). There is a separate macro for each simple return type ([u]char, [u]short, [u]int, [u]long, [u]longlong, float, double, where `u' indicates `unsigned'). The macros for functions returning structures or pointers require an explicit type argument.</dd>
</dl>
<p>E.g.,</p>
<p><b>av_start_int (</b><i>alist</i><b>, </b><i>&amp;func</i><b>, </b><i>&amp;int_return</i><b>);</b></p>
<p><b>av_start_double (</b><i>alist</i><b>, </b><i>&amp;func</i><b>, </b><i>&amp;double_return</i><b>);</b></p>
<p><b>av_start_void (</b><i>alist</i><b>, </b><i>&amp;func</i><b>);</b></p>

<pre><b>av_start_struct (</b><i>alist</i><b>, </b><i>&amp;func</i><b>, </b><i>struct_type</i><b>, </b><i>splittable</i><b>, </b>
<b>                 </b><i>&amp;struct_return</i><b>);</b></pre>

<pre><b>av_start_ptr (</b><i>alist</i><b>, </b><i>&amp;func</i><b>, </b><i>pointer_type</i><b>, </b>
<b>              </b><i>&amp;pointer_return</i><b>);</b></pre>
<p>The <i>splittable</i> flag specifies whether the <i>struct_type</i> can be returned in registers such that every struct field fits entirely in a single register. This needs to be specified for structs of size 2*sizeof(long). For structs of size &lt;= sizeof(long), <i>splittable</i> is ignored and assumed to be 1. For structs of size &gt; 2*sizeof(long), <i>splittable</i> is ignored and assumed to be 0. There are some handy macros for this:</p>
<pre><b>av_word_splittable_1 (</b><i>type1</i><b>)</b>
<b>av_word_splittable_2 (</b><i>type1</i><b>, </b><i>type2</i><b>)</b>
<b>av_word_splittable_3 (</b><i>type1</i><b>, </b><i>type2</i><b>, </b><i>type3</i><b>)</b>
<b>av_word_splittable_4 (</b><i>type1</i><b>, </b><i>type2</i><b>, </b><i>type3</i><b>, </b><i>type4</i><b>)</b></pre><p>For a struct with three slots</p><pre><b>struct { </b><i>type1 id1</i><b>; </b><i>type2 id2</i><b>; </b><i>type3 id3</i><b>; }</b></pre><p>you can specify <i>splittable</i> as <b>av_word_splittable_3 (</b><i>type1</i><b>, </b><i>type2</i><b>, </b><i>type3</i><b>)</b> .</p><dl> 
<dt>(4)</dt> 
<dd>Push the arguments on to the list in order. Again there is a macro for each simple built-in type, and the macros for structure and pointer arguments require an extra type argument:</dd>
</dl>
<p><b>av_int (</b><i>alist</i><b>, </b><i>int_value</i><b>);</b></p>
<p><b>av_double (</b><i>alist</i><b>, </b><i>double_value</i><b>);</b></p>
<p><b>av_struct (</b><i>alist</i><b>, </b><i>struct_or_union_type</i><b>, </b><i>struct_value</i><b>);</b></p>
<p><b>av_ptr (</b><i>alist</i><b>, </b><i>pointer_type</i><b>, </b><i>pointer_value</i><b>);</b></p>
<dl> 
<dt>(5)</dt> 
<dd>Call the function, set the return value, and tidy up:</dd>
</dl>
<p><b>av_call (</b><i>alist</i><b>);</b></p>  <h2>NOTES</h2>
<p>(1) Functions whose first declaration is in Kernighan &amp; Ritchie style (i.e., without a typed argument list) MUST use default K&amp;R C expression promotions (char and short to int, float to double) whether they are compiled by a K&amp;R or an ANSI compiler, because the true argument types may not be known at the call point. Such functions typically back-convert their arguments to the declared types on function entry. (In fact, the only way to pass a true char, short or float in K&amp;R C is by an explicit cast: <b>func((char)c,(float)f)</b> ). Similarly, some K&amp;R compilers (such as Sun cc on the sparc) actually return a float as a double.</p>
<p>Hence, for arguments of functions declared in K&amp;R style you should use <b>av_int()</b> and <b>av_double()</b> rather than <b>av_char(),</b> <b>av_short()</b> or <b>av_float().</b> If you use a K&amp;R compiler, the avcall header files may be able to detect this and define <b>av_float(),</b> etc, appropriately, but with an ANSI compiler there is no way <i>avcall</i> can know how a function was declared, so you have to correct the argument types yourself.</p>
<p>(2) The explicit type arguments of the <b>av_struct()</b> and <b>av_ptr()</b> macros are typically used to calculate size, alignment, and passing conventions. This may not be sufficient for some machines with unusual structure and pointer handling: in this case additional <b>av_start_</b><i>type</i><b>()</b> and <b>av_</b><i>type</i><b>()</b> macros may be defined.</p>
<p>(3) The macros <b>av_start_longlong()</b>, <b>av_start_ulonglong()</b>, <b>av_longlong()</b> and <b>av_ulonglong()</b> work only if the C compiler has a working <b>long long</b> 64-bit integer type.</p>
<p>(4) The struct types used in <b>av_start_struct()</b> and <b>av_struct()</b> must only contain (signed or unsigned) int, long, long long or pointer fields. Struct types containing (signed or unsigned) char, short, float, double or other structs are not supported.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-stdarg/">stdarg</a></b>(3), <b>varargs</b>(3).</p>
 <h2>BUGS</h2>
<p>The current implementations have been tested on a selection of common cases but there are probably still many bugs.</p>
<p>There are typically built-in limits on the size of the argument-list, which may also include the size of any structure arguments.</p>
<p>The decision whether a struct is to be returned in registers or in memory considers only the struct's size and alignment. This is inaccurate: for example, gcc on m68k-next returns <b>struct { char a,b,c; }</b> in registers and <b>struct { char a[3]; }</b> in memory, although both types have the same size and the same alignment.</p>
 <h2>NON-BUGS</h2>
<p>All information is passed in CPU registers and the stack. The <b>avcall</b> package is therefore multithread-safe.</p>
 <h2>PORTING AVCALL</h2>
<p>Ports, bug-fixes, and suggestions are most welcome. The macros required for argument pushing are pretty grungy, but it does seem to be possible to port avcall to a range of machines. Ports to non-standard or non-32-bit machines are especially welcome so we can sort the interface out before it's too late.</p>
<p>Knowledge about argument passing conventions can be found in the gcc source, file gcc-2.6.3/config/<i>cpu</i>/<i>cpu</i>.h, section &quot;Stack layout; function entry, exit and calling.&quot;</p>
<p>Some of the grunge is usually handled by a C or assembly level glue routine that actually pushes the arguments, calls the function and unpacks any return value. This is called avcall_call(). A precompiled assembler version for people without gcc is also made available. The routine should ideally have flags for the passing conventions of other compilers.</p>
<p>Many of the current routines waste a lot of stack space and generally do hairy things to stack frames - a bit more assembly code would probably help things along quite a bit here.</p>
 <h2>AUTHOR</h2>
<p>Bill Triggs &lt;Bill.Triggs@inrialpes.fr&gt;.</p>
 <h2>ACKNOWLEDGEMENTS</h2>
<p>Some initial ideas were stolen from the C interface to the Zelk extensions to Oliver Laumann's Elk scheme interpreter by J.P.Lewis, NEC C&amp;C Research, &lt;zilla@ccrl.nj.nec.com&gt; (for Sun4 &amp; SGI), and Roy Featherstone's &lt;roy@robots.oxford.ac.uk&gt; personal C interface library for Sun[34] &amp; SGI. I also looked at the machine-dependent parts of the GCC and GDB distributions, and put the gcc asm() extensions to good use. Thanks guys!</p>
<p>This work was partly supported by EC-ESPRIT Basic Research Action SECOND.</p>
