---
title: "std::filesystem_filesystem_error(3)"
name: "std-filesystem_filesystem_error"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-filesystem_filesystem_error/"
description: "std::filesystem::filesystem_error – Exception type thrown by the Filesystem library."
---

<p>std::filesystem::filesystem_error – Exception type thrown by the Filesystem library.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fs_path.h&gt;</code></pre><p>Inherits std::system_error.</p><h3>Public Member Functions</h3><p>filesystem_error (const filesystem_error &amp;)=default filesystem_error (const string &amp;__what_arg, const path &amp;__p1, const path &amp;__p2, error_code __ec) filesystem_error (const string &amp;__what_arg, const path &amp;__p1, error_code __ec) filesystem_error (const string &amp;__what_arg, error_code __ec) const error_code &amp; code () const noexcept filesystem_error &amp; operator= (const filesystem_error &amp;)=default const path &amp; path1 () const noexcept const path &amp; path2 () const noexcept const char * what () const noexcept</p><h2>Detailed Description</h2>
<p>Exception type thrown by the Filesystem library.</p> <h2>Member Function Documentation</h2> <h3>const char * std::filesystem::filesystem_error::what () const [virtual], [noexcept]</h3>
<p>Returns a C-style character string describing the general cause of the current error (the same string passed to the ctor).</p>
<p>Reimplemented from <b>std::runtime_error</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
