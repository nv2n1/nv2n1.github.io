---
title: "std::filesystem_directory_iterator(3)"
name: "std-filesystem_directory_iterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-filesystem_directory_iterator/"
description: "std::filesystem::directory_iterator – Iterator type for traversing the entries in a single directory."
---

<p>std::filesystem::directory_iterator – Iterator type for traversing the entries in a single directory.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fs_dir.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef ptrdiff_t difference_type
typedef input_iterator_tag iterator_category
typedef const directory_entry * pointer
typedef const directory_entry &amp; reference
typedef directory_entry value_type</code></pre><h3>Public Member Functions</h3><p>directory_iterator (const directory_iterator &amp;__rhs)=default directory_iterator (const path &amp;__p) directory_iterator (const path &amp;__p, directory_options __options) directory_iterator (const path &amp;__p, directory_options __options, error_code &amp;__ec) directory_iterator (const path &amp;__p, error_code &amp;__ec) directory_iterator (directory_iterator &amp;&amp;__rhs) noexcept=default directory_iterator &amp; increment (error_code &amp;__ec) const directory_entry &amp; operator* () const noexcept directory_iterator &amp; operator++ () __directory_iterator_proxy operator++ (int) const directory_entry * operator-&gt; () const noexcept directory_iterator &amp; operator= (const directory_iterator &amp;__rhs)=default directory_iterator &amp; operator= (directory_iterator &amp;&amp;__rhs) noexcept=default</p><h3>Friends</h3><p>bool operator!= (const directory_iterator &amp;__lhs, const directory_iterator &amp;__rhs) noexcept bool operator== (const directory_iterator &amp;__lhs, const directory_iterator &amp;__rhs) noexcept class recursive_directory_iterator</p><h3>Related Symbols</h3><pre><code>(Note that these are not member symbols.)</code></pre><p>directory_iterator begin (directory_iterator __iter) noexcept Enable range-based for using directory_iterator. directory_iterator end (directory_iterator) noexcept Return a past-the-end directory_iterator.</p><h2>Detailed Description</h2>
<p>Iterator type for traversing the entries in a single directory.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
