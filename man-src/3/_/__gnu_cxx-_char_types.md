---
title: "__gnu_cxx::_Char_types(3)"
name: "__gnu_cxx-_char_types"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-_char_types/"
description: "__gnu_cxx::_Char_types< _CharT > – Mapping from character type to associated types."
---

<p>__gnu_cxx::_Char_types&lt; _CharT &gt; – Mapping from character type to associated types.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;char_traits.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef unsigned long int_type
typedef std::streamoff off_type
typedef std::streampos pos_type
typedef std::mbstate_t state_type</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _CharT&gt;</h3>
<p>struct __gnu_cxx::_Char_types&lt; _CharT &gt;&quot;Mapping from character type to associated types.</p>

<p><b>Note</b></p>
<p>This is an implementation class for the generic version of char_traits. It defines int_type, off_type, pos_type, and state_type. By default these are unsigned long, streamoff, streampos, and mbstate_t. Users who need a different set of types, but who don't need to change the definitions of any function defined in char_traits, can specialize __gnu_cxx::_Char_types while leaving __gnu_cxx::char_traits alone.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
