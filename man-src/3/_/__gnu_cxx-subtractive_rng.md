---
title: "__gnu_cxx::subtractive_rng(3)"
name: "__gnu_cxx-subtractive_rng"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-subtractive_rng/"
description: "__gnu_cxx::subtractive_rng"
---

<p>__gnu_cxx::subtractive_rng</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;functional&gt;</code></pre><p>Inherits std::unary_function&lt; unsigned int, unsigned int &gt;.</p><h3>Public Types</h3><pre><code>typedef unsigned int argument_type
argument_type is the type of the argument typedef unsigned int result_type
result_type is the return type</code></pre><h3>Public Member Functions</h3><p>subtractive_rng () Default ctor; initializes its state with some number you don't see. subtractive_rng (unsigned int __seed) Ctor allowing you to initialize the seed. void _M_initialize (unsigned int __seed) unsigned int operator() (unsigned int __limit) Returns a number less than the argument.</p><h2>Detailed Description</h2>
<p>The subtractive_rng class is documented on SGI's site. Note that this code assumes that int is 32 bits.</p> <h2>Member Typedef Documentation</h2> <h3>typedef unsigned int <b>std::unary_function</b>&lt; unsigned int, unsigned int &gt;::argument_type [inherited]</h3>
<p>argument_type is the type of the argument</p> <h3>typedef unsigned int <b>std::unary_function</b>&lt; unsigned int, unsigned int &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>__gnu_cxx::subtractive_rng::subtractive_rng (unsigned int __seed) [inline]</h3>
<p>Ctor allowing you to initialize the seed.</p> <h3>__gnu_cxx::subtractive_rng::subtractive_rng () [inline]</h3>
<p>Default ctor; initializes its state with some number you don't see.</p> <h2>Member Function Documentation</h2> <h3>unsigned int __gnu_cxx::subtractive_rng::operator() (unsigned int __limit) [inline]</h3>
<p>Returns a number less than the argument.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
