---
title: "std::tr2::bool_set(3)"
name: "std-tr2-bool_set"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-tr2-bool_set/"
description: "std::tr2::bool_set"
---

<p>std::tr2::bool_set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bool_set&gt;</code></pre><h3>Public Member Functions</h3><p>constexpr bool_set () Default constructor. constexpr bool_set (bool __t) Constructor from bool. bool contains (bool_set __b) const bool equals (bool_set __b) const Return true if states are equal. bool is_emptyset () const Return true if this is empty. bool is_indeterminate () const Return true if this is indeterminate. bool is_singleton () const Return true if this is false or true (normal boolean). operator bool () const Conversion to bool.</p><h3>Static Public Member Functions</h3><pre><code>static bool_set emptyset ()
static bool_set indeterminate ()</code></pre><h3>Friends</h3><pre><code>bool_set operator! (bool_set __b)
bool_set operator&amp; (bool_set __s, bool_set __t)
template&lt;typename CharT, typename Traits&gt; std::basic_ostream&lt; CharT, Traits &gt; &amp; operator&lt;&lt; (std::basic_ostream&lt; CharT, Traits &gt; &amp;__out, bool_set __b)
bool_set operator== (bool_set __s, bool_set __t)
template&lt;typename CharT, typename Traits&gt; std::basic_istream&lt; CharT, Traits &gt; &amp; operator&gt;&gt; (std::basic_istream&lt; CharT, Traits &gt; &amp;__in, bool_set &amp;__b)
bool_set operator^ (bool_set __s, bool_set __t)
bool_set operator| (bool_set __s, bool_set __t)</code></pre><h2>Detailed Description</h2>
<p>bool_set</p>

<p>See N2136, Bool_set: multi-valued logic by Hervé Brönnimann, Guillaume Melquiond, Sylvain Pion.</p>

<p>The implicit conversion to bool is slippery! I may use the new explicit conversion. This has been specialized in the language so that in contexts requiring a bool the conversion happens implicitly. Thus most objections should be eliminated.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>std::tr2::bool_set::bool_set () [inline], [constexpr]</h3>
<p>Default constructor.</p>
<p>Referenced by <b>equals()</b>.</p> <h3>std::tr2::bool_set::bool_set (bool __t) [inline], [constexpr]</h3>
<p>Constructor from bool.</p> <h2>Member Function Documentation</h2> <h3>bool std::tr2::bool_set::equals (<b>bool_set</b> __b) const [inline]</h3>
<p>Return true if states are equal.</p>
<p>References <b>bool_set()</b>.</p> <h3>bool std::tr2::bool_set::is_emptyset () const [inline]</h3>
<p>Return true if this is empty.</p> <h3>bool std::tr2::bool_set::is_indeterminate () const [inline]</h3>
<p>Return true if this is indeterminate.</p> <h3>bool std::tr2::bool_set::is_singleton () const [inline]</h3>
<p>Return true if this is false or true (normal boolean).</p>
<p>Referenced by <b>operator bool()</b>.</p> <h3>std::tr2::bool_set::operator bool () const [inline]</h3>
<p>Conversion to bool.</p>
<p>References <b>is_singleton()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
