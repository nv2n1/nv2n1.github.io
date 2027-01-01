---
title: "std::codecvt_byname(3)"
name: "std-codecvt_byname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-codecvt_byname/"
description: "std::codecvt_byname< _InternT, _ExternT, _StateT > – class codecvt_byname [22.2.1.6]."
---

<p>std::codecvt_byname&lt; _InternT, _ExternT, _StateT &gt; – class codecvt_byname [22.2.1.6].</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;codecvt.h&gt;</code></pre><p>Inherits std::codecvt&lt; _InternT, _ExternT, _StateT &gt;.</p><h3>Public Types</h3><pre><code>typedef _ExternT extern_type
typedef _InternT intern_type
typedef codecvt_base::result result
typedef _StateT state_type</code></pre><h3>Public Member Functions</h3><p>codecvt_byname (const char *__s, size_t __refs=0) codecvt_byname (const string &amp;__s, size_t __refs=0) bool always_noconv () const throw () int encoding () const throw () result in (state_type &amp;__state, const extern_type *__from, const extern_type *__from_end, const extern_type *&amp;__from_next, intern_type *__to, intern_type *__to_end, intern_type *&amp;__to_next) const Convert from external to internal character set. int length (state_type &amp;__state, const extern_type *__from, const extern_type *__end, size_t __max) const int max_length () const throw () result out (state_type &amp;__state, const intern_type *__from, const intern_type *__from_end, const intern_type *&amp;__from_next, extern_type *__to, extern_type *__to_end, extern_type *&amp;__to_next) const Convert from internal to external character set. result unshift (state_type &amp;__state, extern_type *__to, extern_type *__to_end, extern_type *&amp;__to_next) const Reset conversion state.</p><h3>Static Public Attributes</h3><p>static locale::id id</p><h3>Protected Member Functions</h3><p>virtual bool do_always_noconv () const throw () virtual int do_encoding () const throw () virtual result do_in (state_type &amp;__state, const extern_type *__from, const extern_type *__from_end, const extern_type *&amp;__from_next, intern_type *__to, intern_type *__to_end, intern_type *&amp;__to_next) const virtual int do_length (state_type &amp;, const extern_type *__from, const extern_type *__end, size_t __max) const virtual int do_max_length () const throw () virtual result do_out (state_type &amp;__state, const intern_type *__from, const intern_type *__from_end, const intern_type *&amp;__from_next, extern_type *__to, extern_type *__to_end, extern_type *&amp;__to_next) const Convert from internal to external character set. virtual result do_unshift (state_type &amp;__state, extern_type *__to, extern_type *__to_end, extern_type *&amp;__to_next) const</p><h3>Static Protected Member Functions</h3><pre><code>static __c_locale _S_clone_c_locale (__c_locale &amp;__cloc) throw ()
static void _S_create_c_locale (__c_locale &amp;__cloc, const char *__s, __c_locale __old=0)
static void _S_destroy_c_locale (__c_locale &amp;__cloc)
static __c_locale _S_get_c_locale ()
static const char * _S_get_c_name () throw ()
static __c_locale _S_lc_ctype_c_locale (__c_locale __cloc, const char *__s)</code></pre><h3>Protected Attributes</h3><p>__c_locale _M_c_locale_codecvt</p><h2>Detailed Description</h2> <h3>template&lt;typename _InternT, typename _ExternT, typename _StateT&gt;</h3>
<p>class std::codecvt_byname&lt; _InternT, _ExternT, _StateT &gt;&quot;class codecvt_byname [22.2.1.6].</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _InternT, typename _ExternT, typename _StateT&gt; virtual bool <b>std::codecvt</b>&lt; _InternT, _ExternT, _StateT &gt;::do_always_noconv () const [protected], [virtual], [inherited]</h3>
<p>Implements <b>std::__codecvt_abstract_base&lt; _InternT, _ExternT, _StateT &gt;</b>.</p> <h3>template&lt;typename _InternT, typename _ExternT, typename _StateT&gt; virtual int <b>std::codecvt</b>&lt; _InternT, _ExternT, _StateT &gt;::do_encoding () const [protected], [virtual], [inherited]</h3>
<p>Implements <b>std::__codecvt_abstract_base&lt; _InternT, _ExternT, _StateT &gt;</b>.</p> <h3>template&lt;typename _InternT, typename _ExternT, typename _StateT&gt; virtual result <b>std::codecvt</b>&lt; _InternT, _ExternT, _StateT &gt;::do_in (state_type &amp; __state, const extern_type * __from, const extern_type * __from_end, const extern_type *&amp; __from_next, intern_type * __to, intern_type * __to_end, intern_type *&amp; __to_next) const [protected], [virtual], [inherited]</h3>
<p>Implements <b>std::__codecvt_abstract_base&lt; _InternT, _ExternT, _StateT &gt;</b>.</p> <h3>template&lt;typename _InternT, typename _ExternT, typename _StateT&gt; virtual int <b>std::codecvt</b>&lt; _InternT, _ExternT, _StateT &gt;::do_length (state_type &amp; , const extern_type * __from, const extern_type * __end, size_t __max) const [protected], [virtual], [inherited]</h3>
<p>Implements <b>std::__codecvt_abstract_base&lt; _InternT, _ExternT, _StateT &gt;</b>.</p> <h3>template&lt;typename _InternT, typename _ExternT, typename _StateT&gt; virtual int <b>std::codecvt</b>&lt; _InternT, _ExternT, _StateT &gt;::do_max_length () const [protected], [virtual], [inherited]</h3>
<p>Implements <b>std::__codecvt_abstract_base&lt; _InternT, _ExternT, _StateT &gt;</b>.</p> <h3>template&lt;typename _InternT, typename _ExternT, typename _StateT&gt; virtual result <b>std::codecvt</b>&lt; _InternT, _ExternT, _StateT &gt;::do_out (state_type &amp; __state, const intern_type * __from, const intern_type * __from_end, const intern_type *&amp; __from_next, extern_type * __to, extern_type * __to_end, extern_type *&amp; __to_next) const [protected], [virtual], [inherited]</h3>
<p>Convert from internal to external character set. Converts input string of intern_type to output string of extern_type. This function is a hook for derived classes to change the value returned.</p>
<p><b>See also</b></p>
<p>out for more information.</p>
<p>Implements <b>std::__codecvt_abstract_base&lt; _InternT, _ExternT, _StateT &gt;</b>.</p> <h3>template&lt;typename _InternT, typename _ExternT, typename _StateT&gt; virtual result <b>std::codecvt</b>&lt; _InternT, _ExternT, _StateT &gt;::do_unshift (state_type &amp; __state, extern_type * __to, extern_type * __to_end, extern_type *&amp; __to_next) const [protected], [virtual], [inherited]</h3>
<p>Implements <b>std::__codecvt_abstract_base&lt; _InternT, _ExternT, _StateT &gt;</b>.</p> <h3>template&lt;typename _InternT, typename _ExternT, typename _StateT&gt; result <b>std::__codecvt_abstract_base</b>&lt; _InternT, _ExternT, _StateT &gt;::in (state_type &amp; __state, const extern_type * __from, const extern_type * __from_end, const extern_type *&amp; __from_next, intern_type * __to, intern_type * __to_end, intern_type *&amp; __to_next) const [inline], [inherited]</h3>
<p>Convert from external to internal character set. Converts input string of extern_type to output string of intern_type. This is analogous to mbsrtowcs. It does this by calling codecvt::do_in.</p>

<p>The source and destination character sets are determined by the facet's locale, internal and external types.</p>

<p>The characters in [from,from_end) are converted and written to [to,to_end). from_next and to_next are set to point to the character following the last successfully converted character, respectively. If the result needed no conversion, from_next and to_next are not affected.</p>

<p>The <i>state</i> argument should be initialized if the input is at the beginning and carried from a previous call if continuing conversion. There are no guarantees about how <i>state</i> is used.</p>

<p>The result returned is a member of codecvt_base::result. If all the input is converted, returns codecvt_base::ok. If no conversion is necessary, returns codecvt_base::noconv. If the input ends early or there is insufficient space in the output, returns codecvt_base::partial. Otherwise the conversion failed and codecvt_base::error is returned.</p>

<p><b>Parameters</b></p>
<p><i>__state</i> Persistent conversion state data.
<br/>
<i>__from</i> Start of input.
<br/>
<i>__from_end</i> End of input.
<br/>
<i>__from_next</i> Returns start of unconverted data.
<br/>
<i>__to</i> Start of output buffer.
<br/>
<i>__to_end</i> End of output buffer.
<br/>
<i>__to_next</i> Returns start of unused output area.</p>
<p><b>Returns</b></p>
<p>codecvt_base::result.</p> <h3>template&lt;typename _InternT, typename _ExternT, typename _StateT&gt; result <b>std::__codecvt_abstract_base</b>&lt; _InternT, _ExternT, _StateT &gt;::out (state_type &amp; __state, const intern_type * __from, const intern_type * __from_end, const intern_type *&amp; __from_next, extern_type * __to, extern_type * __to_end, extern_type *&amp; __to_next) const [inline], [inherited]</h3>
<p>Convert from internal to external character set. Converts input string of intern_type to output string of extern_type. This is analogous to wcsrtombs. It does this by calling codecvt::do_out.</p>

<p>The source and destination character sets are determined by the facet's locale, internal and external types.</p>

<p>The characters in [from,from_end) are converted and written to [to,to_end). from_next and to_next are set to point to the character following the last successfully converted character, respectively. If the result needed no conversion, from_next and to_next are not affected.</p>

<p>The <i>state</i> argument should be initialized if the input is at the beginning and carried from a previous call if continuing conversion. There are no guarantees about how <i>state</i> is used.</p>

<p>The result returned is a member of codecvt_base::result. If all the input is converted, returns codecvt_base::ok. If no conversion is necessary, returns codecvt_base::noconv. If the input ends early or there is insufficient space in the output, returns codecvt_base::partial. Otherwise the conversion failed and codecvt_base::error is returned.</p>

<p><b>Parameters</b></p>
<p><i>__state</i> Persistent conversion state data.
<br/>
<i>__from</i> Start of input.
<br/>
<i>__from_end</i> End of input.
<br/>
<i>__from_next</i> Returns start of unconverted data.
<br/>
<i>__to</i> Start of output buffer.
<br/>
<i>__to_end</i> End of output buffer.
<br/>
<i>__to_next</i> Returns start of unused output area.</p>
<p><b>Returns</b></p>
<p>codecvt_base::result.</p>
<p>References <b>do_out()</b>.</p> <h3>template&lt;typename _InternT, typename _ExternT, typename _StateT&gt; result <b>std::__codecvt_abstract_base</b>&lt; _InternT, _ExternT, _StateT &gt;::unshift (state_type &amp; __state, extern_type * __to, extern_type * __to_end, extern_type *&amp; __to_next) const [inline], [inherited]</h3>
<p>Reset conversion state. Writes characters to output that would restore <i>state</i> to initial conditions. The idea is that if a partial conversion occurs, then the converting the characters written by this function would leave the state in initial conditions, rather than partial conversion state. It does this by calling codecvt::do_unshift().</p>

<p>For example, if 4 external characters always converted to 1 internal character, and input to in() had 6 external characters with state saved, this function would write two characters to the output and set the state to initialized conditions.</p>

<p>The source and destination character sets are determined by the facet's locale, internal and external types.</p>

<p>The result returned is a member of codecvt_base::result. If the state could be reset and data written, returns codecvt_base::ok. If no conversion is necessary, returns codecvt_base::noconv. If the output has insufficient space, returns codecvt_base::partial. Otherwise the reset failed and codecvt_base::error is returned.</p>

<p><b>Parameters</b></p>
<p><i>__state</i> Persistent conversion state data.
<br/>
<i>__to</i> Start of output buffer.
<br/>
<i>__to_end</i> End of output buffer.
<br/>
<i>__to_next</i> Returns start of unused output area.</p>
<p><b>Returns</b></p>
<p>codecvt_base::result.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
