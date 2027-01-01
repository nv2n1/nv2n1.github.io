---
title: "std::shared_ptr(3)"
name: "std-shared_ptr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-shared_ptr/"
description: "std::shared_ptr< _Tp > – A smart pointer with reference-counted copy semantics."
---

<p>std::shared_ptr&lt; _Tp &gt; – A smart pointer with reference-counted copy semantics.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shared_ptr.h&gt;</code></pre><h3>Public Types</h3><p>using element_type The type pointed to by the stored pointer, remove_extent_t&lt;_Tp&gt;. using weak_type The corresponding weak_ptr type for this shared_ptr.</p><h3>Public Member Functions</h3><p>constexpr shared_ptr () noexcept Construct an empty shared_ptr. template&lt;typename _Yp, typename = _Constructible&lt;_Yp*&gt;&gt; shared_ptr (_Yp *__p) Construct a shared_ptr that owns the pointer __p. template&lt;typename _Yp, typename _Deleter, typename = _Constructible&lt;_Yp*, _Deleter&gt;&gt; shared_ptr (_Yp *__p, _Deleter __d) Construct a shared_ptr that owns the pointer __p and the deleter __d. template&lt;typename _Yp, typename _Deleter, typename _Alloc, typename = _Constructible&lt;_Yp*, _Deleter, _Alloc&gt;&gt; shared_ptr (_Yp *__p, _Deleter __d, _Alloc __a) Construct a shared_ptr that owns the pointer __p and the deleter __d. shared_ptr (const shared_ptr &amp;) noexcept=default Copy constructor. template&lt;typename _Yp, typename = _Constructible&lt;const shared_ptr&lt;_Yp&gt;&amp;&gt;&gt; shared_ptr (const shared_ptr&lt; _Yp &gt; &amp;__r) noexcept If __r is empty, constructs an empty shared_ptr; otherwise construct a shared_ptr that shares ownership with __r. template&lt;typename _Yp&gt; shared_ptr (const shared_ptr&lt; _Yp &gt; &amp;__r, element_type *__p) noexcept Constructs a shared_ptr instance that stores __p and shares ownership with __r. template&lt;typename _Yp, typename = _Constructible&lt;const weak_ptr&lt;_Yp&gt;&amp;&gt;&gt; shared_ptr (const weak_ptr&lt; _Yp &gt; &amp;__r) Constructs a shared_ptr that shares ownership with __r and stores a copy of the pointer stored in __r. template&lt;typename _Deleter&gt; shared_ptr (nullptr_t __p, _Deleter __d) Construct a shared_ptr that owns a null pointer and the deleter __d. template&lt;typename _Deleter, typename _Alloc&gt; shared_ptr (nullptr_t __p, _Deleter __d, _Alloc __a) Construct a shared_ptr that owns a null pointer and the deleter __d. constexpr shared_ptr (nullptr_t) noexcept Construct an empty shared_ptr. shared_ptr (shared_ptr &amp;&amp;__r) noexcept Move-constructs a shared_ptr instance from __r. template&lt;typename _Yp, typename = _Constructible&lt;shared_ptr&lt;_Yp&gt;&gt;&gt; shared_ptr (shared_ptr&lt; _Yp &gt; &amp;&amp;__r) noexcept Move-constructs a shared_ptr instance from __r. template&lt;typename _Tp1, typename&gt; shared_ptr (std::auto_ptr&lt; _Tp1 &gt; &amp;&amp;__r) template&lt;typename _Yp, typename _Del, typename = _Constructible&lt;unique_ptr&lt;_Yp, _Del&gt;&gt;&gt; shared_ptr (unique_ptr&lt; _Yp, _Del &gt; &amp;&amp;__r) element_type * get () const noexcept Return the stored pointer. operator bool () const noexcept Return true if the stored pointer is not null. element_type &amp; operator* () const noexcept element_type * operator-&gt; () const noexcept shared_ptr &amp; operator= (const shared_ptr &amp;) noexcept=default template&lt;typename _Yp&gt; _Assignable&lt; const shared_ptr&lt; _Yp &gt; &amp; &gt; operator= (const shared_ptr&lt; _Yp &gt; &amp;__r) noexcept shared_ptr &amp; operator= (shared_ptr &amp;&amp;__r) noexcept template&lt;class _Yp&gt; _Assignable&lt; shared_ptr&lt; _Yp &gt; &gt; operator= (shared_ptr&lt; _Yp &gt; &amp;&amp;__r) noexcept template&lt;typename _Yp, typename _Del&gt; _Assignable&lt; unique_ptr&lt; _Yp, _Del &gt; &gt; operator= (unique_ptr&lt; _Yp, _Del &gt; &amp;&amp;__r) void reset () noexcept template&lt;typename _Yp&gt; _SafeConv&lt; _Yp &gt; reset (_Yp *__p) template&lt;typename _Yp, typename _Deleter&gt; _SafeConv&lt; _Yp &gt; reset (_Yp *__p, _Deleter __d) template&lt;typename _Yp, typename _Deleter, typename _Alloc&gt; _SafeConv&lt; _Yp &gt; reset (_Yp *__p, _Deleter __d, _Alloc __a) void swap (__shared_ptr&lt; _Tp, _Lp &gt; &amp;__other) noexcept Exchange both the owned pointer and the stored pointer. bool unique () const noexcept Return true if use_count() == 1. long use_count () const noexcept If *this owns a pointer, return the number of owners, otherwise zero.</p><p>template&lt;typename _Tp1&gt; bool owner_before (__shared_ptr&lt; _Tp1, _Lp &gt; const &amp;__rhs) const noexcept Define an ordering based on ownership. template&lt;typename _Tp1&gt; bool owner_before (__weak_ptr&lt; _Tp1, _Lp &gt; const &amp;__rhs) const noexcept Define an ordering based on ownership.</p><h3>Friends</h3><p>template&lt;typename _Yp, typename _Alloc, typename... _Args&gt; shared_ptr&lt; _Yp &gt; allocate_shared (const _Alloc &amp;__a, _Args &amp;&amp;... __args) class weak_ptr&lt; _Tp &gt;</p><h3>Related Symbols</h3><p>(Note that these are not member symbols.) template&lt;typename _Del, typename _Tp&gt; _Del * get_deleter (const shared_ptr&lt; _Tp &gt; &amp;__p) noexcept 20.7.2.2.10 shared_ptr get_deleter template&lt;typename _Ch, typename _Tr, typename _Tp, _Lock_policy _Lp&gt; std::basic_ostream&lt; _Ch, _Tr &gt; &amp; operator&lt;&lt; (std::basic_ostream&lt; _Ch, _Tr &gt; &amp;__os, const __shared_ptr&lt; _Tp, _Lp &gt; &amp;__p) Write the stored pointer to an ostream.</p><p>template&lt;typename _Tp, typename _Up&gt; bool operator== (const shared_ptr&lt; _Tp &gt; &amp;__a, const shared_ptr&lt; _Up &gt; &amp;__b) noexcept Equality operator for shared_ptr objects, compares the stored pointers. template&lt;typename _Tp&gt; bool operator== (const shared_ptr&lt; _Tp &gt; &amp;__a, nullptr_t) noexcept shared_ptr comparison with nullptr template&lt;typename _Tp&gt; bool operator== (nullptr_t, const shared_ptr&lt; _Tp &gt; &amp;__a) noexcept shared_ptr comparison with nullptr template&lt;typename _Tp, typename _Up&gt; bool operator!= (const shared_ptr&lt; _Tp &gt; &amp;__a, const shared_ptr&lt; _Up &gt; &amp;__b) noexcept Inequality operator for shared_ptr objects, compares the stored pointers. template&lt;typename _Tp&gt; bool operator!= (const shared_ptr&lt; _Tp &gt; &amp;__a, nullptr_t) noexcept shared_ptr comparison with nullptr template&lt;typename _Tp&gt; bool operator!= (nullptr_t, const shared_ptr&lt; _Tp &gt; &amp;__a) noexcept shared_ptr comparison with nullptr template&lt;typename _Tp, typename _Up&gt; bool operator&lt; (const shared_ptr&lt; _Tp &gt; &amp;__a, const shared_ptr&lt; _Up &gt; &amp;__b) noexcept Relational operator for shared_ptr objects, compares the stored pointers. template&lt;typename _Tp&gt; bool operator&lt; (const shared_ptr&lt; _Tp &gt; &amp;__a, nullptr_t) noexcept shared_ptr comparison with nullptr template&lt;typename _Tp&gt; bool operator&lt; (nullptr_t, const shared_ptr&lt; _Tp &gt; &amp;__a) noexcept shared_ptr comparison with nullptr template&lt;typename _Tp, typename _Up&gt; bool operator&lt;= (const shared_ptr&lt; _Tp &gt; &amp;__a, const shared_ptr&lt; _Up &gt; &amp;__b) noexcept Relational operator for shared_ptr objects, compares the stored pointers. template&lt;typename _Tp&gt; bool operator&lt;= (const shared_ptr&lt; _Tp &gt; &amp;__a, nullptr_t) noexcept shared_ptr comparison with nullptr template&lt;typename _Tp&gt; bool operator&lt;= (nullptr_t, const shared_ptr&lt; _Tp &gt; &amp;__a) noexcept shared_ptr comparison with nullptr template&lt;typename _Tp, typename _Up&gt; bool operator&gt; (const shared_ptr&lt; _Tp &gt; &amp;__a, const shared_ptr&lt; _Up &gt; &amp;__b) noexcept Relational operator for shared_ptr objects, compares the stored pointers. template&lt;typename _Tp&gt; bool operator&gt; (const shared_ptr&lt; _Tp &gt; &amp;__a, nullptr_t) noexcept shared_ptr comparison with nullptr template&lt;typename _Tp&gt; bool operator&gt; (nullptr_t, const shared_ptr&lt; _Tp &gt; &amp;__a) noexcept shared_ptr comparison with nullptr template&lt;typename _Tp, typename _Up&gt; bool operator&gt;= (const shared_ptr&lt; _Tp &gt; &amp;__a, const shared_ptr&lt; _Up &gt; &amp;__b) noexcept Relational operator for shared_ptr objects, compares the stored pointers. template&lt;typename _Tp&gt; bool operator&gt;= (const shared_ptr&lt; _Tp &gt; &amp;__a, nullptr_t) noexcept shared_ptr comparison with nullptr template&lt;typename _Tp&gt; bool operator&gt;= (nullptr_t, const shared_ptr&lt; _Tp &gt; &amp;__a) noexcept shared_ptr comparison with nullptr template&lt;typename _Tp&gt; void swap (shared_ptr&lt; _Tp &gt; &amp;__a, shared_ptr&lt; _Tp &gt; &amp;__b) noexcept Swap overload for shared_ptr. template&lt;typename _Tp, typename _Up&gt; shared_ptr&lt; _Tp &gt; static_pointer_cast (const shared_ptr&lt; _Up &gt; &amp;__r) noexcept Convert type of shared_ptr, via static_cast. template&lt;typename _Tp, typename _Up&gt; shared_ptr&lt; _Tp &gt; const_pointer_cast (const shared_ptr&lt; _Up &gt; &amp;__r) noexcept Convert type of shared_ptr, via const_cast. template&lt;typename _Tp, typename _Up&gt; shared_ptr&lt; _Tp &gt; dynamic_pointer_cast (const shared_ptr&lt; _Up &gt; &amp;__r) noexcept Convert type of shared_ptr, via dynamic_cast. template&lt;typename _Tp, typename _Up&gt; shared_ptr&lt; _Tp &gt; reinterpret_pointer_cast (const shared_ptr&lt; _Up &gt; &amp;__r) noexcept Convert type of shared_ptr, via reinterpret_cast.</p><p>template&lt;typename _Tp, typename _Alloc, typename... _Args&gt; shared_ptr&lt; _Tp &gt; allocate_shared (const _Alloc &amp;__a, _Args &amp;&amp;... __args) Create an object that is owned by a shared_ptr. template&lt;typename _Tp, typename... _Args&gt; shared_ptr&lt; _Tp &gt; make_shared (_Args &amp;&amp;... __args) Create an object that is owned by a shared_ptr.</p><p>template&lt;typename _Tp, _Lock_policy _Lp&gt; bool atomic_is_lock_free (const __shared_ptr&lt; _Tp, _Lp &gt; *__p) Report whether shared_ptr atomic operations are lock-free.</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class std::shared_ptr&lt; _Tp &gt;&quot;A smart pointer with reference-counted copy semantics.</p>
<p>A shared_ptr object is either empty or <i>owns</i> a pointer passed to the constructor. Copies of a shared_ptr share ownership of the same pointer. When the last shared_ptr that owns the pointer is destroyed or reset, the owned pointer is freed (either by delete or by invoking a custom deleter that was passed to the constructor).</p>

<p>A shared_ptr also stores another pointer, which is usually (but not always) the same pointer as it owns. The stored pointer can be retrieved by calling the get() member function.</p>

<p>The equality and relational operators for shared_ptr only compare the stored pointer returned by get(), not the owned pointer. To test whether two shared_ptr objects share ownership of the same pointer see std::shared_ptr::owner_before and std::owner_less.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _Tp&gt; using <b>std::shared_ptr</b>&lt; _Tp &gt;::element_type</h3>
<p>The type pointed to by the stored pointer, remove_extent_t&lt;_Tp&gt;.</p> <h3>template&lt;typename _Tp&gt; using <b>std::shared_ptr</b>&lt; _Tp &gt;::weak_type</h3>
<p>The corresponding weak_ptr type for this shared_ptr.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Tp&gt; <b>std::shared_ptr</b>&lt; _Tp &gt;::shared_ptr () [inline], [constexpr], [noexcept]</h3>
<p>Construct an empty shared_ptr.</p>
<p><b>Postcondition</b></p>
<p>use_count()==0 &amp;&amp; get()==0</p> <h3>template&lt;typename _Tp&gt; <b>std::shared_ptr</b>&lt; _Tp &gt;::shared_ptr (const shared_ptr&lt; _Tp &gt; &amp; ) [default], [noexcept]</h3>
<p>Copy constructor.</p> <h3>template&lt;typename _Tp&gt; template&lt;typename _Yp, typename = _Constructible&lt;_Yp*&gt;&gt; <b>std::shared_ptr</b>&lt; _Tp &gt;::shared_ptr (_Yp * __p) [inline], [explicit]</h3>
<p>Construct a shared_ptr that owns the pointer <i>__p</i>.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> A pointer that is convertible to element_type*.</p>
<p><b>Postcondition</b></p>
<p>use_count() == 1 &amp;&amp; get() == __p</p>
<p><b>Exceptions</b></p>
<p><i>std::bad_alloc,in</i> which case delete <i>__p</i> is called.</p> <h3>template&lt;typename _Tp&gt; template&lt;typename _Yp, typename _Deleter, typename = _Constructible&lt;_Yp*, _Deleter&gt;&gt; <b>std::shared_ptr</b>&lt; _Tp &gt;::shared_ptr (_Yp * __p, _Deleter __d) [inline]</h3>
<p>Construct a shared_ptr that owns the pointer <i>__p</i> and the deleter <i>__d</i>.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> A pointer.
<br/>
<i>__d</i> A deleter.</p>
<p><b>Postcondition</b></p>
<p>use_count() == 1 &amp;&amp; get() == __p</p>
<p><b>Exceptions</b></p>
<p><i>std::bad_alloc,in</i> which case <i>__d(__p)</i> is called.</p>
<p>Requirements: _Deleter's copy constructor and destructor must not throw</p>

<p>__shared_ptr will release __p by calling __d(__p)</p> <h3>template&lt;typename _Tp&gt; template&lt;typename _Deleter&gt; <b>std::shared_ptr</b>&lt; _Tp &gt;::shared_ptr (nullptr_t __p, _Deleter __d) [inline]</h3>
<p>Construct a shared_ptr that owns a null pointer and the deleter <i>__d</i>.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> A null pointer constant.
<br/>
<i>__d</i> A deleter.</p>
<p><b>Postcondition</b></p>
<p>use_count() == 1 &amp;&amp; get() == __p</p>
<p><b>Exceptions</b></p>
<p><i>std::bad_alloc,in</i> which case <i>__d(__p)</i> is called.</p>
<p>Requirements: _Deleter's copy constructor and destructor must not throw</p>

<p>The last owner will call __d(__p)</p> <h3>template&lt;typename _Tp&gt; template&lt;typename _Yp, typename _Deleter, typename _Alloc, typename = _Constructible&lt;_Yp*, _Deleter, _Alloc&gt;&gt; <b>std::shared_ptr</b>&lt; _Tp &gt;::shared_ptr (_Yp * __p, _Deleter __d, _Alloc __a) [inline]</h3>
<p>Construct a shared_ptr that owns the pointer <i>__p</i> and the deleter <i>__d</i>.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> A pointer.
<br/>
<i>__d</i> A deleter.
<br/>
<i>__a</i> An allocator.</p>
<p><b>Postcondition</b></p>
<p>use_count() == 1 &amp;&amp; get() == __p</p>
<p><b>Exceptions</b></p>
<p><i>std::bad_alloc,in</i> which case <i>__d(__p)</i> is called.</p>
<p>Requirements: _Deleter's copy constructor and destructor must not throw _Alloc's copy constructor and destructor must not throw.</p>

<p>__shared_ptr will release __p by calling __d(__p)</p> <h3>template&lt;typename _Tp&gt; template&lt;typename _Deleter, typename _Alloc&gt; <b>std::shared_ptr</b>&lt; _Tp &gt;::shared_ptr (nullptr_t __p, _Deleter __d, _Alloc __a) [inline]</h3>
<p>Construct a shared_ptr that owns a null pointer and the deleter <i>__d</i>.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> A null pointer constant.
<br/>
<i>__d</i> A deleter.
<br/>
<i>__a</i> An allocator.</p>
<p><b>Postcondition</b></p>
<p>use_count() == 1 &amp;&amp; get() == __p</p>
<p><b>Exceptions</b></p>
<p><i>std::bad_alloc,in</i> which case <i>__d(__p)</i> is called.</p>
<p>Requirements: _Deleter's copy constructor and destructor must not throw _Alloc's copy constructor and destructor must not throw.</p>

<p>The last owner will call __d(__p)</p> <h3>template&lt;typename _Tp&gt; template&lt;typename _Yp&gt; <b>std::shared_ptr</b>&lt; _Tp &gt;::shared_ptr (const shared_ptr&lt; _Yp &gt; &amp; __r, <b>element_type</b> * __p) [inline], [noexcept]</h3>
<p>Constructs a shared_ptr instance that stores __p and shares ownership with __r.</p>
<p><b>Parameters</b></p>
<p><i>__r</i> A shared_ptr.
<br/>
<i>__p</i> A pointer that will remain valid while *__r is valid.</p>
<p><b>Postcondition</b></p>
<p>get() == __p &amp;&amp; use_count() == __r.use_count()</p>
<p>This can be used to construct a shared_ptr to a sub-object of an object managed by an existing shared_ptr. The complete object will remain valid while any shared_ptr owns it, even if they don't store a pointer to the complete object.</p>

<pre>shared_ptr&lt;pair&lt;int,int&gt;&gt; pii(new pair&lt;int,int&gt;());
shared_ptr&lt;int&gt; pi(pii, &amp;pii-&gt;first);
assert(pii.use_count() == 2);</pre> <h3>template&lt;typename _Tp&gt; template&lt;typename _Yp, typename = _Constructible&lt;const shared_ptr&lt;_Yp&gt;&amp;&gt;&gt; <b>std::shared_ptr</b>&lt; _Tp &gt;::shared_ptr (const shared_ptr&lt; _Yp &gt; &amp; __r) [inline], [noexcept]</h3>
<p>If <i>__r</i> is empty, constructs an empty shared_ptr; otherwise construct a shared_ptr that shares ownership with <i>__r</i>.</p>
<p><b>Parameters</b></p>
<p><i>__r</i> A shared_ptr.</p>
<p><b>Postcondition</b></p>
<p>get() == __r.get() &amp;&amp; use_count() == __r.use_count()</p> <h3>template&lt;typename _Tp&gt; <b>std::shared_ptr</b>&lt; _Tp &gt;::shared_ptr (shared_ptr&lt; _Tp &gt; &amp;&amp; __r) [inline], [noexcept]</h3>
<p>Move-constructs a shared_ptr instance from <i>__r</i>.</p>
<p><b>Parameters</b></p>
<p><i>__r</i> A shared_ptr rvalue.</p>
<p><b>Postcondition</b></p>
<p>*this contains the old value of <i>__r</i>, <i>__r</i> is empty.</p> <h3>template&lt;typename _Tp&gt; template&lt;typename _Yp, typename = _Constructible&lt;shared_ptr&lt;_Yp&gt;&gt;&gt; <b>std::shared_ptr</b>&lt; _Tp &gt;::shared_ptr (shared_ptr&lt; _Yp &gt; &amp;&amp; __r) [inline], [noexcept]</h3>
<p>Move-constructs a shared_ptr instance from <i>__r</i>.</p>
<p><b>Parameters</b></p>
<p><i>__r</i> A shared_ptr rvalue.</p>
<p><b>Postcondition</b></p>
<p>*this contains the old value of <i>__r</i>, <i>__r</i> is empty.</p> <h3>template&lt;typename _Tp&gt; template&lt;typename _Yp, typename = _Constructible&lt;const weak_ptr&lt;_Yp&gt;&amp;&gt;&gt; <b>std::shared_ptr</b>&lt; _Tp &gt;::shared_ptr (const <b>weak_ptr</b>&lt; _Yp &gt; &amp; __r) [inline], [explicit]</h3>
<p>Constructs a shared_ptr that shares ownership with <i>__r</i> and stores a copy of the pointer stored in <i>__r</i>.</p>
<p><b>Parameters</b></p>
<p><i>__r</i> A weak_ptr.</p>
<p><b>Postcondition</b></p>
<p>use_count() == __r.use_count()</p>
<p><b>Exceptions</b></p>
<p><i>bad_weak_ptr</i> when __r.expired(), in which case the constructor has no effect.</p> <h3>template&lt;typename _Tp&gt; <b>std::shared_ptr</b>&lt; _Tp &gt;::shared_ptr (nullptr_t ) [inline], [constexpr], [noexcept]</h3>
<p>Construct an empty shared_ptr.</p>
<p><b>Postcondition</b></p>
<p>use_count() == 0 &amp;&amp; get() == nullptr</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Tp, _Lock_policy _Lp&gt; <b>element_type</b> * std::__shared_ptr&lt; _Tp, _Lp &gt;::get () const [inline], [noexcept], [inherited]</h3>
<p>Return the stored pointer.</p> <h3>template&lt;typename _Tp, _Lock_policy _Lp&gt; std::__shared_ptr&lt; _Tp, _Lp &gt;::operator bool () const [inline], [explicit], [noexcept], [inherited]</h3>
<p>Return true if the stored pointer is not null.</p> <h3>template&lt;typename _Tp, _Lock_policy _Lp&gt; template&lt;typename _Tp1&gt; bool std::__shared_ptr&lt; _Tp, _Lp &gt;::owner_before (__shared_ptr&lt; _Tp1, _Lp &gt; const &amp; __rhs) const [inline], [noexcept], [inherited]</h3>
<p>Define an ordering based on ownership. This function defines a strict weak ordering between two shared_ptr or weak_ptr objects, such that one object is less than the other unless they share ownership of the same pointer, or are both empty.</p> <h3>template&lt;typename _Tp, _Lock_policy _Lp&gt; template&lt;typename _Tp1&gt; bool std::__shared_ptr&lt; _Tp, _Lp &gt;::owner_before (__weak_ptr&lt; _Tp1, _Lp &gt; const &amp; __rhs) const [inline], [noexcept], [inherited]</h3>
<p>Define an ordering based on ownership. This function defines a strict weak ordering between two shared_ptr or weak_ptr objects, such that one object is less than the other unless they share ownership of the same pointer, or are both empty.</p> <h3>template&lt;typename _Tp, _Lock_policy _Lp&gt; void std::__shared_ptr&lt; _Tp, _Lp &gt;<b>::swap</b> (__shared_ptr&lt; _Tp, _Lp &gt; &amp; __other) [inline], [noexcept], [inherited]</h3>
<p>Exchange both the owned pointer and the stored pointer.</p> <h3>template&lt;typename _Tp, _Lock_policy _Lp&gt; bool std::__shared_ptr&lt; _Tp, _Lp &gt;::unique () const [inline], [noexcept], [inherited]</h3>
<p>Return true if use_count() == 1.</p> <h3>template&lt;typename _Tp, _Lock_policy _Lp&gt; long std::__shared_ptr&lt; _Tp, _Lp &gt;::use_count () const [inline], [noexcept], [inherited]</h3>
<p>If *this owns a pointer, return the number of owners, otherwise zero.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
