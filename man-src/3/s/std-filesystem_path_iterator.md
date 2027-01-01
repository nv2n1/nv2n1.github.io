---
title: "std::filesystem_path_iterator(3)"
name: "std-filesystem_path_iterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-filesystem_path_iterator/"
description: "std::filesystem::path::iterator – An iterator for the components of a path."
---

<p>std::filesystem::path::iterator – An iterator for the components of a path.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fs_path.h&gt;</code></pre><h3>Public Types</h3><p>using difference_type using iterator_category using pointer using reference using value_type</p><h3>Public Member Functions</h3><p>iterator (const iterator &amp;)=default reference operator* () const iterator &amp; operator++ () iterator operator++ (int) iterator &amp; operator-- () iterator operator-- (int) pointer operator-&gt; () const iterator &amp; operator= (const iterator &amp;)=default</p><h3>Friends</h3><p>void __path_iter_advance (iterator &amp;__i, difference_type __n) difference_type __path_iter_distance (const iterator &amp;__first, const iterator &amp;__last) bool operator!= (const iterator &amp;__lhs, const iterator &amp;__rhs) bool operator== (const iterator &amp;__lhs, const iterator &amp;__rhs) class path</p><h2>Detailed Description</h2>
<p>An iterator for the components of a path.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
