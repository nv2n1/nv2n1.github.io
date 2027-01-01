---
title: "std::locale_id(3)"
name: "std-locale_id"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-locale_id/"
description: "std::locale::id – Facet ID class."
---

<p>std::locale::id – Facet ID class.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale_classes.h&gt;</code></pre><h3>Public Member Functions</h3><pre><code>id ()
Constructor. size_t _M_id () const throw ()</code></pre><h3>Friends</h3><p>template&lt;typename _Facet&gt; bool has_facet (const locale &amp;__loc) throw () Test for the presence of a facet. class locale class locale::_Impl template&lt;typename _Facet&gt; const _Facet &amp; use_facet (const locale &amp;__loc) Return a facet.</p><h2>Detailed Description</h2>
<p>Facet ID class.</p>
<p>The ID class provides facets with an index used to identify them. Every facet class must define a public static member locale::id, or be derived from a facet that provides this member, otherwise the facet cannot be used in a locale. The locale::id ensures that each class type gets a unique identifier.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>std::locale::id::id () [inline]</h3>
<p>Constructor.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _Facet&gt; bool has_facet (const locale &amp; __loc) [friend]</h3>
<p>Test for the presence of a facet. has_facet tests the locale argument for the presence of the facet type provided as the template parameter. Facets derived from the facet parameter will also return true.</p>

<p><b>Template Parameters</b></p>
<p><i>_Facet</i> The facet type to test the presence of.</p>
<p><b>Parameters</b></p>
<p><i>__loc</i> The locale to test.</p>
<p><b>Returns</b></p>
<p>true if __loc contains a facet of type _Facet, else false.</p> <h3>template&lt;typename _Facet&gt; const _Facet &amp; use_facet (const locale &amp; __loc) [friend]</h3>
<p>Return a facet. use_facet looks for and returns a reference to a facet of type Facet where Facet is the template parameter. If has_facet(locale) is true, there is a suitable facet to return. It throws std::bad_cast if the locale doesn't contain a facet of type Facet.</p>

<p><b>Template Parameters</b></p>
<p><i>_Facet</i> The facet type to access.</p>
<p><b>Parameters</b></p>
<p><i>__loc</i> The locale to use.</p>
<p><b>Returns</b></p>
<p>Reference to facet of type Facet.</p>
<p><b>Exceptions</b></p>
<p><i>std::bad_cast</i> if __loc doesn't contain a facet of type _Facet.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
