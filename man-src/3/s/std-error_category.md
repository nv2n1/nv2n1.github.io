---
title: "std::::error_category(3)"
name: "std-error_category"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-error_category/"
description: "std::error_category"
---

<p>std::error_category</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;system_error&gt;</code></pre><h3>Public Member Functions</h3><p>error_category (const error_category &amp;)=delete virtual error_condition default_error_condition (int __i) const noexcept virtual bool equivalent (const error_code &amp;__code, int __i) const noexcept virtual bool equivalent (int __i, const error_condition &amp;__cond) const noexcept virtual string message (int) const =0 virtual const char * name () const noexcept=0 bool operator!= (const error_category &amp;__other) const noexcept bool operator&lt; (const error_category &amp;__other) const noexcept error_category &amp; operator= (const error_category &amp;)=delete bool operator== (const error_category &amp;__other) const noexcept</p><h2>Detailed Description</h2>
<p>Abstract base class for types defining a category of error codes.</p>

<p>An error category defines a context that give meaning to the integer stored in an error_code or error_condition object. For example, the standard errno constants such a EINVAL and ENOMEM are associated with the &quot;generic&quot; category and other OS-specific error numbers are associated with the &quot;system&quot; category, but a user-defined category might give different meanings to the same numerical values.</p>

<p><b>Since</b></p>
<p>C++11</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
