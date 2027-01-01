---
title: "std::__atomic_flag_base(3)"
name: "std-__atomic_flag_base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__atomic_flag_base/"
description: "std::__atomic_flag_base – Base type for atomic_flag."
---

<p>std::__atomic_flag_base – Base type for atomic_flag.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atomic_base.h&gt;</code></pre><p>Inherited by std::atomic_flag.</p><h3>Public Attributes</h3><p>__atomic_flag_data_type _M_i</p><h2>Detailed Description</h2>
<p>Base type for atomic_flag.</p>
<p>Base type is POD with data, allowing atomic_flag to derive from it and meet the standard layout type requirement. In addition to compatibility with a C interface, this allows different implementations of atomic_flag to use the same atomic operation functions, via a standard conversion to the __atomic_flag_base argument.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
