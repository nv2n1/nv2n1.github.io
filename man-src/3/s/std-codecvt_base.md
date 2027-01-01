---
title: "std::codecvt_base(3)"
name: "std-codecvt_base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-codecvt_base/"
description: "std::codecvt_base – Empty base class for codecvt facet [22.2.1.5]."
---

<p>std::codecvt_base – Empty base class for codecvt facet [22.2.1.5].</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;codecvt.h&gt;</code></pre><p>Inherited by std::__codecvt_abstract_base&lt; _InternT, _ExternT, encoding_state &gt;, std::__codecvt_abstract_base&lt; char, char, mbstate_t &gt;, std::__codecvt_abstract_base&lt; char16_t, char, mbstate_t &gt;, std::__codecvt_abstract_base&lt; char32_t, char, mbstate_t &gt;, std::__codecvt_abstract_base&lt; wchar_t, char, mbstate_t &gt;, std::__codecvt_abstract_base&lt; _Elem, char, mbstate_t &gt;, and std::__codecvt_abstract_base&lt; _InternT, _ExternT, _StateT &gt;.</p><h3>Public Types</h3><p>enum result { ok, partial, error, noconv }</p><h2>Detailed Description</h2>
<p>Empty base class for codecvt facet [22.2.1.5].</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
