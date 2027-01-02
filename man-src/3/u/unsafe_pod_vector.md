---
title: "unsafe_pod_vector(3)"
name: "unsafe_pod_vector"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unsafe_pod_vector/"
description: "unsafe_pod_vector< T >"
---

<p>unsafe_pod_vector&lt; T &gt;</p> <h2>SYNOPSIS</h2>
<h3>Public Types</h3><pre><code>typedef T * iterator
typedef const T * const_iterator
typedef T value_type
typedef size_t size_type
typedef T &amp; reference
typedef const T &amp; const_reference</code></pre><h3>Public Member Functions</h3><pre><code>void init ()
void init (size_t initial_size)
unsafe_pod_vector (const pod_vector&lt; T &gt; &amp;other)=delete
unsafe_pod_vector &amp; operator= (const pod_vector&lt; T &gt; &amp;other)=delete
void fast_reserve (size_t n)
void reserve (size_t n)
void resize (size_t new_size)
void resize_and_wipe (size_t new_size)
ISOSPEC_FORCE_INLINE void nocheck_push_back (const T &amp;val) noexcept
ISOSPEC_FORCE_INLINE void push_back (const T &amp;val)
ISOSPEC_FORCE_INLINE T &amp; operator[] (size_t n) noexcept
ISOSPEC_FORCE_INLINE const T &amp; operator[] (size_t n) const noexcept
ISOSPEC_FORCE_INLINE size_t size () const noexcept
ISOSPEC_FORCE_INLINE size_t capacity () const noexcept
ISOSPEC_FORCE_INLINE T * data () noexcept
ISOSPEC_FORCE_INLINE const T * data () const noexcept
ISOSPEC_FORCE_INLINE bool empty () const noexcept
ISOSPEC_FORCE_INLINE const T &amp; back () const noexcept
ISOSPEC_FORCE_INLINE void pop_back () noexcept
void swap (pod_vector&lt; T &gt; &amp;other) noexcept
iterator begin () noexcept
const_iterator begin () const noexcept
const_iterator cbegin () const noexcept
iterator end () noexcept
const_iterator end () const noexcept
const_iterator cend () const noexcept
ISOSPEC_FORCE_INLINE const T &amp; front () const noexcept
void clear ()</code></pre><h3>Friends</h3><p>class pod_vector&lt; T &gt;</p><h2>Detailed Description</h2> <h3>template&lt;typename T&gt;</h3>
<p>class unsafe_pod_vector&lt; T &gt;&quot;Copyright (C) 2015-2020 Mateusz Łącki and Michał Startek.</p>

<p>This file is part of <b>IsoSpec</b>.</p>

<p><b>IsoSpec</b> is free software: you can redistribute it and/or modify it under the terms of the Simplified (&quot;2-clause&quot;) BSD licence.</p>

<p><b>IsoSpec</b> is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

<p>You should have received a copy of the Simplified BSD Licence along with <b>IsoSpec</b>. If not, see https://opensource.org/licenses/BSD-2-Clause.</p>
<p>Definition at line <b>224</b> of file <b>pod_vector.h</b>.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename T&gt; typedef const T* <b>unsafe_pod_vector</b>&lt; T &gt;::const_iterator</h3>
<p>Definition at line <b>373</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; typedef const T&amp; <b>unsafe_pod_vector</b>&lt; T &gt;::const_reference</h3>
<p>Definition at line <b>377</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; typedef T* <b>unsafe_pod_vector</b>&lt; T &gt;::iterator</h3>
<p>Definition at line <b>372</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; typedef T&amp; <b>unsafe_pod_vector</b>&lt; T &gt;::reference</h3>
<p>Definition at line <b>376</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; typedef size_t <b>unsafe_pod_vector</b>&lt; T &gt;::size_type</h3>
<p>Definition at line <b>375</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; typedef T <b>unsafe_pod_vector</b>&lt; T &gt;::value_type</h3>
<p>Definition at line <b>374</b> of file <b>pod_vector.h</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE const T &amp; <b>unsafe_pod_vector</b>&lt; T &gt;::back () const [inline], [noexcept]</h3>
<p>Definition at line <b>352</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; const_iterator <b>unsafe_pod_vector</b>&lt; T &gt;::begin () const [inline], [noexcept]</h3>
<p>Definition at line <b>380</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; iterator <b>unsafe_pod_vector</b>&lt; T &gt;::begin () [inline], [noexcept]</h3>
<p>Definition at line <b>379</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE size_t <b>unsafe_pod_vector</b>&lt; T &gt;::capacity () const [inline], [noexcept]</h3>
<p>Definition at line <b>332</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; const_iterator <b>unsafe_pod_vector</b>&lt; T &gt;::cbegin () const [inline], [noexcept]</h3>
<p>Definition at line <b>381</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; const_iterator <b>unsafe_pod_vector</b>&lt; T &gt;::cend () const [inline], [noexcept]</h3>
<p>Definition at line <b>384</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; void <b>unsafe_pod_vector</b>&lt; T &gt;::clear () [inline]</h3>
<p>Definition at line <b>392</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE const T * <b>unsafe_pod_vector</b>&lt; T &gt;::data () const [inline], [noexcept]</h3>
<p>Definition at line <b>342</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE T * <b>unsafe_pod_vector</b>&lt; T &gt;::data () [inline], [noexcept]</h3>
<p>Definition at line <b>337</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE bool <b>unsafe_pod_vector</b>&lt; T &gt;::empty () const [inline], [noexcept]</h3>
<p>Definition at line <b>347</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; const_iterator <b>unsafe_pod_vector</b>&lt; T &gt;::end () const [inline], [noexcept]</h3>
<p>Definition at line <b>383</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; iterator <b>unsafe_pod_vector</b>&lt; T &gt;::end () [inline], [noexcept]</h3>
<p>Definition at line <b>382</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; void <b>unsafe_pod_vector</b>&lt; T &gt;::fast_reserve (size_t n) [inline]</h3>
<p>Definition at line <b>261</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE const T &amp; <b>unsafe_pod_vector</b>&lt; T &gt;::front () const [inline], [noexcept]</h3>
<p>Definition at line <b>386</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; void <b>unsafe_pod_vector</b>&lt; T &gt;::init () [inline]</h3>
<p>Definition at line <b>234</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; void <b>unsafe_pod_vector</b>&lt; T &gt;::init (size_t initial_size) [inline]</h3>
<p>Definition at line <b>242</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE void <b>unsafe_pod_vector</b>&lt; T &gt;::nocheck_push_back (const T &amp; val) [inline], [noexcept]</h3>
<p>Definition at line <b>300</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE const T &amp; <b>unsafe_pod_vector</b>&lt; T &gt;::operator[] (size_t n) const [inline], [noexcept]</h3>
<p>Definition at line <b>321</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE T &amp; <b>unsafe_pod_vector</b>&lt; T &gt;::operator[] (size_t n) [inline], [noexcept]</h3>
<p>Definition at line <b>315</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE void <b>unsafe_pod_vector</b>&lt; T &gt;::pop_back () [inline], [noexcept]</h3>
<p>Definition at line <b>358</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE void <b>unsafe_pod_vector</b>&lt; T &gt;::push_back (const T &amp; val) [inline]</h3>
<p>Definition at line <b>307</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; void <b>unsafe_pod_vector</b>&lt; T &gt;::reserve (size_t n) [inline]</h3>
<p>Definition at line <b>272</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; void <b>unsafe_pod_vector</b>&lt; T &gt;::resize (size_t new_size) [inline]</h3>
<p>Definition at line <b>278</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; void <b>unsafe_pod_vector</b>&lt; T &gt;::resize_and_wipe (size_t new_size) [inline]</h3>
<p>Definition at line <b>292</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE size_t <b>unsafe_pod_vector</b>&lt; T &gt;::size () const [inline], [noexcept]</h3>
<p>Definition at line <b>327</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; void <b>unsafe_pod_vector</b>&lt; T &gt;::swap (<b>pod_vector</b>&lt; T &gt; &amp; other) [inline], [noexcept]</h3>
<p>Definition at line <b>365</b> of file <b>pod_vector.h</b>.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename T&gt; friend class <b>pod_vector</b>&lt; T &gt; [friend]</h3>
<p>Definition at line <b>392</b> of file <b>pod_vector.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for IsoSpec from the source code.</p>
