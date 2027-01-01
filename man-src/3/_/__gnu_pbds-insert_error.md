---
title: "__gnu_pbds::insert_error(3)"
name: "__gnu_pbds-insert_error"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-insert_error/"
description: "__gnu_pbds::insert_error – An entry cannot be inserted into a container object for logical reasons (not, e.g., if memory is unabvailable, in which case the allocator_type's exception will be thrown)."
---

<p>__gnu_pbds::insert_error – An entry cannot be inserted into a container object for logical reasons (not, e.g., if memory is unabvailable, in which case the allocator_type's exception will be thrown).</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;exception.hpp&gt;</code></pre><p>Inherits __gnu_pbds::container_error.</p><h3>Public Member Functions</h3><p>virtual const char * what () const noexcept</p><h2>Detailed Description</h2>
<p>An entry cannot be inserted into a container object for logical reasons (not, e.g., if memory is unabvailable, in which case the allocator_type's exception will be thrown).</p> <h2>Member Function Documentation</h2> <h3>virtual const char * std::logic_error::what () const [virtual], [noexcept], [inherited]</h3>
<p>Returns a C-style character string describing the general cause of the current error (the same string passed to the ctor).</p>
<p>Reimplemented from <b>std::exception</b>.</p>
<p>Reimplemented in <b>std::future_error</b>.</p>
<p>References <b>what()</b>.</p>
<p>Referenced by <b>what()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
