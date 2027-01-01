---
title: "std::auto_ptr(3)"
name: "std-auto_ptr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-auto_ptr/"
description: "std::auto_ptr< _Tp > – A simple smart pointer providing strict ownership semantics."
---

<p>std::auto_ptr&lt; _Tp &gt; – A simple smart pointer providing strict ownership semantics.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;auto_ptr.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Tp element_type
The pointed-to type.</code></pre><h3>Public Member Functions</h3><p>auto_ptr (auto_ptr &amp;__a) throw () An auto_ptr can be constructed from another auto_ptr. template&lt;typename _Tp1&gt; auto_ptr (auto_ptr&lt; _Tp1 &gt; &amp;__a) throw () An auto_ptr can be constructed from another auto_ptr. auto_ptr (auto_ptr_ref&lt; element_type &gt; __ref) throw () Automatic conversions. auto_ptr (element_type *__p=0) throw () An auto_ptr is usually constructed from a raw pointer. ~auto_ptr () element_type * get () const throw () Bypassing the smart pointer. template&lt;typename _Tp1&gt; operator auto_ptr&lt; _Tp1 &gt; () throw () template&lt;typename _Tp1&gt; operator auto_ptr_ref&lt; _Tp1 &gt; () throw () element_type &amp; operator* () const throw () Smart pointer dereferencing. element_type * operator-&gt; () const throw () Smart pointer dereferencing. auto_ptr &amp; operator= (auto_ptr &amp;__a) throw () auto_ptr assignment operator. template&lt;typename _Tp1&gt; auto_ptr &amp; operator= (auto_ptr&lt; _Tp1 &gt; &amp;__a) throw () auto_ptr assignment operator. auto_ptr &amp; operator= (auto_ptr_ref&lt; element_type &gt; __ref) throw () element_type * release () throw () Bypassing the smart pointer. void reset (element_type *__p=0) throw () Forcibly deletes the managed object.</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class std::auto_ptr&lt; _Tp &gt;&quot;A simple smart pointer providing strict ownership semantics.</p>
<p>The Standard says:</p>

<pre>An auto_ptr owns the object it holds a pointer to.  Copying
an auto_ptr copies the pointer and transfers ownership to the
destination.  If more than one auto_ptr owns the same object
at the same time the behavior of the program is undefined.
The uses of auto_ptr include providing temporary
exception-safety for dynamically allocated memory, passing
ownership of dynamically allocated memory to a function, and
returning dynamically allocated memory from a function.  auto_ptr does not meet the CopyConstructible and Assignable
requirements for Standard Library container elements and thus
instantiating a Standard Library container with an auto_ptr results in undefined behavior.</pre>
<p> <br/> Quoted from [20.4.5]/3.</p>

<p>Good examples of what can and cannot be done with auto_ptr can be found in the libstdc++ testsuite.</p>

<p>_GLIBCXX_RESOLVE_LIB_DEFECTS</p>
<dl> 
<dt>127.</dt> 
<dd>auto_ptr&lt;&gt; conversion issues These resolutions have all been incorporated.</dd>
</dl> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _Tp&gt; typedef _Tp <b>std::auto_ptr</b>&lt; _Tp &gt;::element_type</h3>
<p>The pointed-to type.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Tp&gt; <b>std::auto_ptr</b>&lt; _Tp &gt;::auto_ptr (<b>element_type</b> * __p = 0) [inline], [explicit]</h3>
<p>An auto_ptr is usually constructed from a raw pointer.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> A pointer (defaults to NULL).</p>
<p>This object now <i>owns</i> the object pointed to by <i>__p</i>.</p>
<p>Referenced by <b>auto_ptr()</b>, <b>auto_ptr()</b>, <b>operator=()</b>, and <b>operator=()</b>.</p> <h3>template&lt;typename _Tp&gt; <b>std::auto_ptr</b>&lt; _Tp &gt;::auto_ptr (auto_ptr&lt; _Tp &gt; &amp; __a) [inline]</h3>
<p>An auto_ptr can be constructed from another auto_ptr.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> Another auto_ptr of the same type.</p>
<p>This object now <i>owns</i> the object previously owned by <i>__a</i>, which has given up ownership.</p>
<p>References <b>auto_ptr()</b>.</p> <h3>template&lt;typename _Tp&gt; template&lt;typename _Tp1&gt; <b>std::auto_ptr</b>&lt; _Tp &gt;::auto_ptr (auto_ptr&lt; _Tp1 &gt; &amp; __a) [inline]</h3>
<p>An auto_ptr can be constructed from another auto_ptr.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> Another auto_ptr of a different but related type.</p>
<p>A pointer-to-Tp1 must be convertible to a pointer-to-Tp/element_type.</p>

<p>This object now <i>owns</i> the object previously owned by <i>__a</i>, which has given up ownership.</p>
<p>References <b>auto_ptr()</b>.</p> <h3>template&lt;typename _Tp&gt; <b>std::auto_ptr</b>&lt; _Tp &gt;::~<b>auto_ptr</b> () [inline]</h3>
<p>When the auto_ptr goes out of scope, the object it owns is deleted. If it no longer owns anything (i.e., get() is NULL), then this has no effect.</p>

<p>The C++ standard says there is supposed to be an empty throw specification here, but omitting it is standard conforming. Its presence can be detected only if _Tp::~_Tp() throws, but this is prohibited. [17.4.3.6]/2</p> <h3>template&lt;typename _Tp&gt; <b>std::auto_ptr</b>&lt; _Tp &gt;::auto_ptr (<b>auto_ptr_ref</b>&lt; <b>element_type</b> &gt; __ref) [inline]</h3>
<p>Automatic conversions. These operations are supposed to convert an auto_ptr into and from an auto_ptr_ref automatically as needed. This would allow constructs such as</p>

<pre>auto_ptr&lt;Derived&gt;  func_returning_auto_ptr(.....);
...
auto_ptr&lt;Base&gt; ptr = func_returning_auto_ptr(.....);
</pre>
<p>But it doesn't work, and won't be fixed. For further details see http://cplusplus.github.io/LWG/lwg-closed.html#463</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Tp&gt; <b>element_type</b> * <b>std::auto_ptr</b>&lt; _Tp &gt;::get () const [inline]</h3>
<p>Bypassing the smart pointer.</p>
<p><b>Returns</b></p>
<p>The raw pointer being managed.</p>
<p>You can get a copy of the pointer that this object owns, for situations such as passing to a function which only accepts a raw pointer.</p>

<p><b>Note</b></p>
<p>This auto_ptr still owns the memory.</p> <h3>template&lt;typename _Tp&gt; <b>element_type</b> &amp; <b>std::auto_ptr</b>&lt; _Tp &gt;::operator* () const [inline]</h3>
<p>Smart pointer dereferencing. If this auto_ptr no longer owns anything, then this operation will crash. (For a smart pointer, <i>no longer owns anything</i> is the same as being a null pointer, and you know what happens when you dereference one of those...)</p> <h3>template&lt;typename _Tp&gt; <b>element_type</b> * <b>std::auto_ptr</b>&lt; _Tp &gt;::operator-&gt; () const [inline]</h3>
<p>Smart pointer dereferencing. This returns the pointer itself, which the language then will automatically cause to be dereferenced.</p> <h3>template&lt;typename _Tp&gt; <b>auto_ptr</b> &amp; <b>std::auto_ptr</b>&lt; _Tp &gt;::operator= (<b>auto_ptr</b>&lt; _Tp &gt; &amp; __a) [inline]</h3>
<p>auto_ptr assignment operator.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> Another auto_ptr of the same type.</p>
<p>This object now <i>owns</i> the object previously owned by <i>__a</i>, which has given up ownership. The object that this one <i>used</i> to own and track has been deleted.</p>
<p>References <b>auto_ptr()</b>, and <b>reset()</b>.</p> <h3>template&lt;typename _Tp&gt; template&lt;typename _Tp1&gt; <b>auto_ptr</b> &amp; <b>std::auto_ptr</b>&lt; _Tp &gt;::operator= (<b>auto_ptr</b>&lt; _Tp1 &gt; &amp; __a) [inline]</h3>
<p>auto_ptr assignment operator.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> Another auto_ptr of a different but related type.</p>
<p>A pointer-to-Tp1 must be convertible to a pointer-to-Tp/element_type.</p>

<p>This object now <i>owns</i> the object previously owned by <i>__a</i>, which has given up ownership. The object that this one <i>used</i> to own and track has been deleted.</p>
<p>References <b>auto_ptr()</b>, and <b>reset()</b>.</p> <h3>template&lt;typename _Tp&gt; <b>element_type</b> * <b>std::auto_ptr</b>&lt; _Tp &gt;::release () [inline]</h3>
<p>Bypassing the smart pointer.</p>
<p><b>Returns</b></p>
<p>The raw pointer being managed.</p>
<p>You can get a copy of the pointer that this object owns, for situations such as passing to a function which only accepts a raw pointer.</p>

<p><b>Note</b></p>
<p>This auto_ptr no longer owns the memory. When this object goes out of scope, nothing will happen.</p> <h3>template&lt;typename _Tp&gt; void <b>std::auto_ptr</b>&lt; _Tp &gt;::reset (<b>element_type</b> * __p = 0) [inline]</h3>
<p>Forcibly deletes the managed object.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> A pointer (defaults to NULL).</p>
<p>This object now <i>owns</i> the object pointed to by <i>__p</i>. The previous object has been deleted.</p>
<p>Referenced by <b>operator=()</b>, and <b>operator=()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
