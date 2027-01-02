---
title: "pod_vector(3)"
name: "pod_vector"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod_vector/"
description: "pod_vector< T >"
---

<p>pod_vector&lt; T &gt;</p> <h2>SYNOPSIS</h2>
<h3>Public Types</h3><pre><code>typedef T * iterator
typedef const T * const_iterator
typedef T value_type
typedef size_t size_type
typedef T &amp; reference
typedef const T &amp; const_reference</code></pre><h3>Public Member Functions</h3><pre><code>pod_vector (size_t initial_size=16)
pod_vector (const pod_vector&lt; T &gt; &amp;other)=delete
pod_vector &amp; operator= (const pod_vector&lt; T &gt; &amp;other)=delete
pod_vector &amp; operator= (pod_vector&lt; T &gt; &amp;&amp;other)
pod_vector (pod_vector&lt; T &gt; &amp;&amp;other)
pod_vector (unsafe_pod_vector&lt; T &gt; &amp;&amp;other)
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
void clear ()</code></pre><h3>Friends</h3><p>class unsafe_pod_vector&lt; T &gt;</p><h2>Detailed Description</h2> <h3>template&lt;typename T&gt;</h3>
<p>class pod_vector&lt; T &gt;&quot;</p>
<p>Definition at line <b>32</b> of file <b>pod_vector.h</b>.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename T&gt; typedef const T* <b>pod_vector</b>&lt; T &gt;::const_iterator</h3>
<p>Definition at line <b>195</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; typedef const T&amp; <b>pod_vector</b>&lt; T &gt;::const_reference</h3>
<p>Definition at line <b>199</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; typedef T* <b>pod_vector</b>&lt; T &gt;::iterator</h3>
<p>Definition at line <b>194</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; typedef T&amp; <b>pod_vector</b>&lt; T &gt;::reference</h3>
<p>Definition at line <b>198</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; typedef size_t <b>pod_vector</b>&lt; T &gt;::size_type</h3>
<p>Definition at line <b>197</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; typedef T <b>pod_vector</b>&lt; T &gt;::value_type</h3>
<p>Definition at line <b>196</b> of file <b>pod_vector.h</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename T&gt; <b>pod_vector</b>&lt; T &gt;::pod_vector (size_t initial_size = 16) [inline], [explicit]</h3>
<p>Definition at line <b>39</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; <b>pod_vector</b>&lt; T &gt;::pod_vector (<b>pod_vector</b>&lt; T &gt; &amp;&amp; other) [inline]</h3>
<p>Definition at line <b>64</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; <b>pod_vector</b>&lt; T &gt;::~<b>pod_vector</b> () [inline]</h3>
<p>Definition at line <b>72</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; <b>pod_vector</b>&lt; T &gt;::pod_vector (<b>unsafe_pod_vector</b>&lt; T &gt; &amp;&amp; other) [inline], [explicit]</h3>
<p>Definition at line <b>74</b> of file <b>pod_vector.h</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE const T &amp; <b>pod_vector</b>&lt; T &gt;::back () const [inline], [noexcept]</h3>
<p>Definition at line <b>174</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; const_iterator <b>pod_vector</b>&lt; T &gt;::begin () const [inline], [noexcept]</h3>
<p>Definition at line <b>202</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; iterator <b>pod_vector</b>&lt; T &gt;::begin () [inline], [noexcept]</h3>
<p>Definition at line <b>201</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE size_t <b>pod_vector</b>&lt; T &gt;::capacity () const [inline], [noexcept]</h3>
<p>Definition at line <b>154</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; const_iterator <b>pod_vector</b>&lt; T &gt;::cbegin () const [inline], [noexcept]</h3>
<p>Definition at line <b>203</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; const_iterator <b>pod_vector</b>&lt; T &gt;::cend () const [inline], [noexcept]</h3>
<p>Definition at line <b>206</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; void <b>pod_vector</b>&lt; T &gt;::clear () [inline]</h3>
<p>Definition at line <b>214</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE const T * <b>pod_vector</b>&lt; T &gt;::data () const [inline], [noexcept]</h3>
<p>Definition at line <b>164</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE T * <b>pod_vector</b>&lt; T &gt;::data () [inline], [noexcept]</h3>
<p>Definition at line <b>159</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE bool <b>pod_vector</b>&lt; T &gt;::empty () const [inline], [noexcept]</h3>
<p>Definition at line <b>169</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; const_iterator <b>pod_vector</b>&lt; T &gt;::end () const [inline], [noexcept]</h3>
<p>Definition at line <b>205</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; iterator <b>pod_vector</b>&lt; T &gt;::end () [inline], [noexcept]</h3>
<p>Definition at line <b>204</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; void <b>pod_vector</b>&lt; T &gt;::fast_reserve (size_t n) [inline]</h3>
<p>Definition at line <b>82</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE const T &amp; <b>pod_vector</b>&lt; T &gt;::front () const [inline], [noexcept]</h3>
<p>Definition at line <b>208</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE void <b>pod_vector</b>&lt; T &gt;::nocheck_push_back (const T &amp; val) [inline], [noexcept]</h3>
<p>Definition at line <b>122</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; <b>pod_vector</b> &amp; <b>pod_vector</b>&lt; T &gt;::operator= (<b>pod_vector</b>&lt; T &gt; &amp;&amp; other) [inline]</h3>
<p>Definition at line <b>54</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE const T &amp; <b>pod_vector</b>&lt; T &gt;::operator[] (size_t n) const [inline], [noexcept]</h3>
<p>Definition at line <b>143</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE T &amp; <b>pod_vector</b>&lt; T &gt;::operator[] (size_t n) [inline], [noexcept]</h3>
<p>Definition at line <b>137</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE void <b>pod_vector</b>&lt; T &gt;::pop_back () [inline], [noexcept]</h3>
<p>Definition at line <b>180</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE void <b>pod_vector</b>&lt; T &gt;::push_back (const T &amp; val) [inline]</h3>
<p>Definition at line <b>129</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; void <b>pod_vector</b>&lt; T &gt;::reserve (size_t n) [inline]</h3>
<p>Definition at line <b>94</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; void <b>pod_vector</b>&lt; T &gt;::resize (size_t new_size) [inline]</h3>
<p>Definition at line <b>100</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; void <b>pod_vector</b>&lt; T &gt;::resize_and_wipe (size_t new_size) [inline]</h3>
<p>Definition at line <b>114</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; ISOSPEC_FORCE_INLINE size_t <b>pod_vector</b>&lt; T &gt;::size () const [inline], [noexcept]</h3>
<p>Definition at line <b>149</b> of file <b>pod_vector.h</b>.</p> <h3>template&lt;typename T&gt; void <b>pod_vector</b>&lt; T &gt;::swap (<b>pod_vector</b>&lt; T &gt; &amp; other) [inline], [noexcept]</h3>
<p>Definition at line <b>187</b> of file <b>pod_vector.h</b>.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename T&gt; friend class <b>unsafe_pod_vector</b>&lt; T &gt; [friend]</h3>
<p>Definition at line <b>214</b> of file <b>pod_vector.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for IsoSpec from the source code.</p>
