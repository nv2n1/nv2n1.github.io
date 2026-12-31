---
title: "trampoline(3)"
name: "trampoline"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trampoline/"
description: "trampoline – closures as first-class C functions"
---

<p>trampoline – closures as first-class C functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trampoline.h&gt;
function = alloc_trampoline(address, variable, data);
free_trampoline(function);
is_trampoline(function)
trampoline_address(function)
trampoline_variable(function)
trampoline_data(function)</code></pre><h2>DESCRIPTION</h2>
<p>These functions implement <i>closures</i> as first-class C functions. A closure consists of a regular C function and a piece of data which gets passed to the C function when the closure is called.</p>
<p>Closures as <i>first-class C functions</i> means that they fit into a function pointer and can be called exactly like any other C function. <i>function</i><b> = alloc_trampoline(</b><i>address</i><b>, </b><i>variable</i><b>, </b><i>data</i><b>)</b> allocates a closure. When <i>function</i> gets called, it stores <i>data</i> in the variable <i>variable</i> and calls the C function at <i>address</i>. The function at <i>address</i> is responsible for fetching <i>data</i> out of <i>variable</i> immediately, before execution of any other function call.</p>
<p>This is much like <b>gcc</b>'s local functions, except that the GNU C local functions have dynamic extent (i.e. are deallocated when the creating function returns), while <i>trampoline</i> provides functions with indefinite extent: <i>function</i> is only deallocated when <b>free_trampoline(</b><i>function</i><b>)</b> is called.</p>
<p><b>is_trampoline(</b><i>function</i><b>)</b> checks whether the C function <i>function</i> was produced by a call to <i>alloc_trampoline</i>. If this returns true, the arguments given to <i>alloc_trampoline</i> can be retrieved:</p> <p><b>trampoline_address(</b><i>function</i><b>)</b> returns <i>address</i>,</p>
<p><b>trampoline_variable(</b><i>function</i><b>)</b> returns <i>variable</i>,</p>
<p><b>trampoline_data(</b><i>function</i><b>)</b> returns <i>data</i>.</p>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1), <b><a href="/docs/linux/man/3-stdarg/">stdarg</a></b>(3), <b><a href="/docs/linux/man/3-callback/">callback</a></b>(3)</p>
 <h2>BUGS</h2>
<p>Passing the data through a global variable is not reentrant. Don't call trampoline functions from within signal handlers. This is fixed in the <b><a href="/docs/linux/man/3-callback/">callback</a></b>(3) package.</p>
 <h2>PORTING</h2>
<p>The way <b>gcc</b> builds local functions is described in the gcc source, file gcc-2.6.3/config/<i>cpu</i>/<i>cpu</i>.h.</p>
 <h2>AUTHOR</h2>
<p>Bruno Haible &lt;bruno@clisp.org&gt;</p>
 <h2>ACKNOWLEDGEMENTS</h2>
<p>Many ideas were cribbed from the gcc source.</p>
