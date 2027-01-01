---
title: "std::filesystem_recursive_directory_iterator(3)"
name: "std-filesystem_recursive_directory_iterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-filesystem_recursive_directory_iterator/"
description: "std::filesystem::recursive_directory_iterator – Iterator type for recursively traversing a directory hierarchy."
---

<p>std::filesystem::recursive_directory_iterator – Iterator type for recursively traversing a directory hierarchy.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fs_dir.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef ptrdiff_t difference_type
typedef input_iterator_tag iterator_category
typedef const directory_entry * pointer
typedef const directory_entry &amp; reference
typedef directory_entry value_type</code></pre><h3>Public Member Functions</h3><p>recursive_directory_iterator (const path &amp;__p) recursive_directory_iterator (const path &amp;__p, directory_options __options) recursive_directory_iterator (const path &amp;__p, directory_options __options, error_code &amp;__ec) recursive_directory_iterator (const path &amp;__p, error_code &amp;__ec) recursive_directory_iterator (const recursive_directory_iterator &amp;)=default recursive_directory_iterator (recursive_directory_iterator &amp;&amp;)=default int depth () const noexcept void disable_recursion_pending () noexcept recursive_directory_iterator &amp; increment (error_code &amp;__ec) const directory_entry &amp; operator* () const noexcept recursive_directory_iterator &amp; operator++ () __directory_iterator_proxy operator++ (int) const directory_entry * operator-&gt; () const noexcept recursive_directory_iterator &amp; operator= (const recursive_directory_iterator &amp;__rhs) noexcept recursive_directory_iterator &amp; operator= (recursive_directory_iterator &amp;&amp;__rhs) noexcept directory_options options () const noexcept void pop () void pop (error_code &amp;) bool recursion_pending () const noexcept</p><h3>Friends</h3><p>uintmax_t filesystem::remove_all (const path &amp;) uintmax_t filesystem::remove_all (const path &amp;, error_code &amp;) bool operator!= (const recursive_directory_iterator &amp;__lhs, const recursive_directory_iterator &amp;__rhs) noexcept bool operator== (const recursive_directory_iterator &amp;__lhs, const recursive_directory_iterator &amp;__rhs) noexcept</p><h3>Related Symbols</h3><pre><code>(Note that these are not member symbols.)</code></pre><p>recursive_directory_iterator begin (recursive_directory_iterator __iter) noexcept Enable range-based for using recursive_directory_iterator. recursive_directory_iterator end (recursive_directory_iterator) noexcept Return a past-the-end recursive_directory_iterator.</p><h2>Detailed Description</h2>
<p>Iterator type for recursively traversing a directory hierarchy.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
