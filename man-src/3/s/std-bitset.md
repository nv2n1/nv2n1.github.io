---
title: "std::bitset(3)"
name: "std-bitset"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-bitset/"
description: "std::bitset< _Nb > – The bitset class represents a fixed-size sequence of bits."
---

<p>std::bitset&lt; _Nb &gt; – The bitset class represents a <i>fixed-size</i> sequence of bits.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bitset&gt;</code></pre><p>Inherits std::_Base_bitset&lt;((_Nb)/(__CHAR_BIT__ *__SIZEOF_LONG__)+((_Nb) %(__CHAR_BIT__ *__SIZEOF_LONG__)==0 ? 0 :1))&gt;.</p><h3>Classes</h3><p>class reference</p><h3>Public Member Functions</h3><p>constexpr bitset () noexcept All bits set to zero. template&lt;typename _CharT&gt; bitset (const _CharT *__str, typename std::basic_string&lt; _CharT &gt;::size_type __n=std::basic_string&lt; _CharT &gt;::npos, _CharT __zero=_CharT('0'), _CharT __one=_CharT('1')) template&lt;class _CharT, class _Traits, class _Alloc&gt; bitset (const std::basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp;__s, size_t __position, size_t __n) template&lt;class _CharT, class _Traits, class _Alloc&gt; bitset (const std::basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp;__s, size_t __position, size_t __n, _CharT __zero, _CharT __one=_CharT('1')) template&lt;class _CharT, class _Traits, class _Alloc&gt; bitset (const std::basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp;__s, size_t __position=0) constexpr bitset (unsigned long long __val) noexcept Initial bits bitwise-copied from a single word (others set to zero). size_t _Find_first () const noexcept Finds the index of the first on"bit. size_t _Find_next (size_t __prev) const noexcept Finds the index of the next on"bitafterprev. template&lt;class _CharT, class _Traits&gt; void _M_copy_from_ptr (const _CharT *, size_t, size_t, size_t, _CharT, _CharT) template&lt;class _CharT, class _Traits, class _Alloc&gt; void _M_copy_from_string (const std::basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp;__s, size_t __pos, size_t __n) template&lt;class _CharT, class _Traits, class _Alloc&gt; void _M_copy_from_string (const std::basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp;__s, size_t __pos, size_t __n, _CharT __zero, _CharT __one) template&lt;class _CharT, class _Traits, class _Alloc&gt; void _M_copy_to_string (std::basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp;, _CharT, _CharT) const template&lt;class _CharT, class _Traits, class _Alloc&gt; void _M_copy_to_string (std::basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp;__s) const bool all () const noexcept Tests whether all the bits are on. bool any () const noexcept Tests whether any of the bits are on. size_t count () const noexcept Returns the number of bits which are set. bitset&lt; _Nb &gt; &amp; flip () noexcept Toggles every bit to its opposite value. bitset&lt; _Nb &gt; &amp; flip (size_t __position) Toggles a given bit to its opposite value. bool none () const noexcept Tests whether any of the bits are on. bitset&lt; _Nb &gt; operator~ () const noexcept See the no-argument flip(). bitset&lt; _Nb &gt; &amp; reset () noexcept Sets every bit to false. bitset&lt; _Nb &gt; &amp; reset (size_t __position) Sets a given bit to false. bitset&lt; _Nb &gt; &amp; set () noexcept Sets every bit to true. bitset&lt; _Nb &gt; &amp; set (size_t __position, bool __val=true) Sets a given bit to a particular value. constexpr size_t size () const noexcept Returns the total number of bits. bool test (size_t __position) const Tests the value of a bit. std::basic_string&lt; char, std::char_traits&lt; char &gt;, std::allocator&lt; char &gt; &gt; to_string () const template&lt;class _CharT&gt; std::basic_string&lt; _CharT, std::char_traits&lt; _CharT &gt;, std::allocator&lt; _CharT &gt; &gt; to_string () const template&lt;class _CharT, class _Traits&gt; std::basic_string&lt; _CharT, _Traits, std::allocator&lt; _CharT &gt; &gt; to_string () const template&lt;class _CharT, class _Traits, class _Alloc&gt; std::basic_string&lt; _CharT, _Traits, _Alloc &gt; to_string () const Returns a character interpretation of the bitset. template&lt;class _CharT&gt; std::basic_string&lt; _CharT, std::char_traits&lt; _CharT &gt;, std::allocator&lt; _CharT &gt; &gt; to_string (_CharT __zero, _CharT __one=_CharT('1')) const template&lt;class _CharT, class _Traits&gt; std::basic_string&lt; _CharT, _Traits, std::allocator&lt; _CharT &gt; &gt; to_string (_CharT __zero, _CharT __one=_CharT('1')) const template&lt;class _CharT, class _Traits, class _Alloc&gt; std::basic_string&lt; _CharT, _Traits, _Alloc &gt; to_string (_CharT __zero, _CharT __one=_CharT('1')) const std::basic_string&lt; char, std::char_traits&lt; char &gt;, std::allocator&lt; char &gt; &gt; to_string (char __zero, char __one='1') const unsigned long long to_ullong () const unsigned long to_ulong () const Returns a numerical interpretation of the bitset.</p><p>bitset&lt; _Nb &gt; &amp; operator&amp;= (const bitset&lt; _Nb &gt; &amp;__rhs) noexcept bitset&lt; _Nb &gt; &amp; operator|= (const bitset&lt; _Nb &gt; &amp;__rhs) noexcept bitset&lt; _Nb &gt; &amp; operator^= (const bitset&lt; _Nb &gt; &amp;__rhs) noexcept</p><p>bitset&lt; _Nb &gt; &amp; operator&lt;&lt;= (size_t __position) noexcept bitset&lt; _Nb &gt; &amp; operator&gt;&gt;= (size_t __position) noexcept</p><p>bitset&lt; _Nb &gt; &amp; _Unchecked_set (size_t __pos) noexcept bitset&lt; _Nb &gt; &amp; _Unchecked_set (size_t __pos, int __val) noexcept bitset&lt; _Nb &gt; &amp; _Unchecked_reset (size_t __pos) noexcept bitset&lt; _Nb &gt; &amp; _Unchecked_flip (size_t __pos) noexcept constexpr bool _Unchecked_test (size_t __pos) const noexcept</p><p>reference operator[] (size_t __position) Array-indexing support. constexpr bool operator[] (size_t __position) const Array-indexing support.</p><p>bool operator== (const bitset&lt; _Nb &gt; &amp;__rhs) const noexcept These comparisons for equality/inequality are, well, bitwise. bool operator!= (const bitset&lt; _Nb &gt; &amp;__rhs) const noexcept These comparisons for equality/inequality are, well, bitwise.</p><p>bitset&lt; _Nb &gt; operator&lt;&lt; (size_t __position) const noexcept Self-explanatory. bitset&lt; _Nb &gt; operator&gt;&gt; (size_t __position) const noexcept Self-explanatory.</p><h3>Friends</h3><p>class reference struct std::hash&lt; bitset &gt;</p><h2>Detailed Description</h2> <h3>template&lt;size_t _Nb&gt;</h3>
<p>class std::bitset&lt; _Nb &gt;&quot;The bitset class represents a <i>fixed-size</i> sequence of bits.</p>
<p>(Note that bitset does <i>not</i> meet the formal requirements of a container. Mainly, it lacks iterators.)</p>

<p>The template argument, <i>Nb</i>, may be any non-negative number, specifying the number of bits (e.g., &quot;0&quot;, &quot;12&quot;, &quot;1024*1024&quot;).</p>

<p>In the general unoptimized case, storage is allocated in word-sized blocks. Let B be the number of bits in a word, then (Nb+(B-1))/B words will be used for storage. B - NbB bits are unused. (They are the high-order bits in the highest word.) It is a class invariant that those unused bits are always zero.</p>

<p>If you think of bitset as <i>a simple array of bits</i>, be aware that your mental picture is reversed: a bitset behaves the same way as bits in integers do, with the bit at index 0 in the <i>least significant / right-hand</i> position, and the bit at index Nb-1 in the <i>most significant / left-hand</i> position. Thus, unlike other containers, a bitset's index <i>counts from right to left</i>, to put it very loosely.</p>

<p>This behavior is preserved when translating to and from strings. For example, the first line of the following program probably prints <i>b('a') is 0001100001</i> on a modern ASCII system.</p>

<pre>#include &lt;bitset&gt;
#include &lt;iostream&gt;
#include &lt;sstream&gt;
using namespace std;
int main()
{
    long         a = 'a';
    bitset&lt;10&gt;   b(a);
    cout &lt;&lt; &quot;b('a') is &quot; &lt;&lt; b &lt;&lt; endl;
    ostringstream s;
    s &lt;&lt; b;
    string  str = s.str();
    cout &lt;&lt; &quot;index 3 in the string is &quot; &lt;&lt; str[3] &lt;&lt; &quot; but\n&quot;
         &lt;&lt; &quot;index 3 in the bitset is &quot; &lt;&lt; b[3] &lt;&lt; endl;
}</pre>
<p>Also see: https://gcc.gnu.org/onlinedocs/libstdc++/manual/ext_containers.html for a description of extensions.</p>

<p>Most of the actual code isn't contained in bitset&lt;&gt; itself, but in the base class _Base_bitset. The base class works with whole words, not with individual bits. This allows us to specialize _Base_bitset for the important special case where the bitset is only a single word.</p>

<p>Extra confusion can result due to the fact that the storage for _Base_bitset <i>is</i> a regular array, and is indexed as such. This is carefully encapsulated.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;size_t _Nb&gt; <b>std::bitset</b>&lt; _Nb &gt;::bitset () [inline], [constexpr], [noexcept]</h3>
<p>All bits set to zero.</p>
<p>Referenced by <b>operator!=()</b>, <b>operator&amp;=()</b>, <b>operator&lt;&lt;=()</b>, <b>operator==()</b>, <b>operator&gt;&gt;()</b>, <b>operator|=()</b>, and <b>operator~()</b>.</p> <h3>template&lt;size_t _Nb&gt; <b>std::bitset</b>&lt; _Nb &gt;::bitset (unsigned long long __val) [inline], [constexpr], [noexcept]</h3>
<p>Initial bits bitwise-copied from a single word (others set to zero).</p> <h3>template&lt;size_t _Nb&gt; template&lt;class _CharT, class _Traits, class _Alloc&gt; <b>std::bitset</b>&lt; _Nb &gt;::bitset (const <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt; &amp; __s, size_t __position = 0) [inline], [explicit]</h3>
<p>Use a subset of a string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A string of <i>0</i> and <i>1</i> characters.
<br/>
<i>__position</i> Index of the first character in <i>__s</i> to use; defaults to zero.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>pos</i> is bigger the size of <i>__s</i>.
<br/>
<i>std::invalid_argument</i> If a character appears in the string which is neither <i>0</i> nor <i>1</i>.</p>
<p>References <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::npos</b>.</p> <h3>template&lt;size_t _Nb&gt; template&lt;class _CharT, class _Traits, class _Alloc&gt; <b>std::bitset</b>&lt; _Nb &gt;::bitset (const <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt; &amp; __s, size_t __position, size_t __n) [inline]</h3>
<p>Use a subset of a string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A string of <i>0</i> and <i>1</i> characters.
<br/>
<i>__position</i> Index of the first character in <i>__s</i> to use.
<br/>
<i>__n</i> The number of characters to copy.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>__position</i> is bigger the size of <i>__s</i>.
<br/>
<i>std::invalid_argument</i> If a character appears in the string which is neither <i>0</i> nor <i>1</i>.</p> <h3>template&lt;size_t _Nb&gt; template&lt;typename _CharT&gt; <b>std::bitset</b>&lt; _Nb &gt;::bitset (const _CharT * __str, typename <b>std::basic_string</b>&lt; _CharT &gt;<b>::size_type</b> __n = <b>std::basic_string</b>&lt;_CharT&gt;::npos<b>, _CharT __zero = </b>_CharT('0')<b>, _CharT __one = </b>_CharT('1')<b>)</b> [inline]<b>, </b> [explicit]<b></b></h3>
<p>Construct from a character array.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> An array of characters <i>zero</i> and <i>one</i>.
<br/>
<i>__n</i> The number of characters to use.
<br/>
<i>__zero</i> The character corresponding to the value 0.
<br/>
<i>__one</i> The character corresponding to the value 1.</p>
<p><b>Exceptions</b></p>
<p><i>std::invalid_argument</i> If a character appears in the string which is neither <i>__zero</i> nor <i>__one</i>.</p>
<p>References <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::npos</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;size_t _Nb&gt; bool <b>std::bitset</b>&lt; _Nb &gt;::all () const [inline], [noexcept]</h3>
<p>Tests whether all the bits are on.</p>
<p><b>Returns</b></p>
<p>True if all the bits are set.</p> <h3>template&lt;size_t _Nb&gt; bool <b>std::bitset</b>&lt; _Nb &gt;::any () const [inline], [noexcept]</h3>
<p>Tests whether any of the bits are on.</p>
<p><b>Returns</b></p>
<p>True if at least one bit is set.</p> <h3>template&lt;size_t _Nb&gt; size_t <b>std::bitset</b>&lt; _Nb &gt;::count () const [inline], [noexcept]</h3>
<p>Returns the number of bits which are set.</p> <h3>template&lt;size_t _Nb&gt; <b>bitset</b>&lt; _Nb &gt; &amp; <b>std::bitset</b>&lt; _Nb &gt;::flip () [inline], [noexcept]</h3>
<p>Toggles every bit to its opposite value.</p> <h3>template&lt;size_t _Nb&gt; <b>bitset</b>&lt; _Nb &gt; &amp; <b>std::bitset</b>&lt; _Nb &gt;::flip (size_t __position) [inline]</h3>
<p>Toggles a given bit to its opposite value.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> The index of the bit.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>pos</i> is bigger the size of the set.</p>
<p>References <b>_Unchecked_flip()</b>.</p> <h3>template&lt;size_t _Nb&gt; bool <b>std::bitset</b>&lt; _Nb &gt;::none () const [inline], [noexcept]</h3>
<p>Tests whether any of the bits are on.</p>
<p><b>Returns</b></p>
<p>True if none of the bits are set.</p> <h3>template&lt;size_t _Nb&gt; bool <b>std::bitset</b>&lt; _Nb &gt;::operator!= (const <b>bitset</b>&lt; _Nb &gt; &amp; __rhs) const [inline], [noexcept]</h3>
<p>These comparisons for equality/inequality are, well, <i>bitwise</i>.</p>
<p>References <b>bitset()</b>.</p> <h3>template&lt;size_t _Nb&gt; <b>bitset</b>&lt; _Nb &gt; &amp; <b>std::bitset</b>&lt; _Nb &gt;::operator&amp;= (const <b>bitset</b>&lt; _Nb &gt; &amp; __rhs) [inline], [noexcept]</h3>
<p>Operations on bitsets.</p>
<p><b>Parameters</b></p>
<p><i>__rhs</i> A same-sized bitset.</p>
<p>These should be self-explanatory.</p>
<p>References <b>bitset()</b>.</p> <h3>template&lt;size_t _Nb&gt; <b>bitset</b>&lt; _Nb &gt; <b>std::bitset</b>&lt; _Nb &gt;::operator&lt;&lt; (size_t __position) const [inline], [noexcept]</h3>
<p>Self-explanatory.</p> <h3>template&lt;size_t _Nb&gt; <b>bitset</b>&lt; _Nb &gt; &amp; <b>std::bitset</b>&lt; _Nb &gt;::operator&lt;&lt;= (size_t __position) [inline], [noexcept]</h3>
<p>Operations on bitsets.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> The number of places to shift.</p>
<p>These should be self-explanatory.</p>
<p>References <b>bitset()</b>, and <b>operator^=()</b>.</p> <h3>template&lt;size_t _Nb&gt; bool <b>std::bitset</b>&lt; _Nb &gt;::operator== (const <b>bitset</b>&lt; _Nb &gt; &amp; __rhs) const [inline], [noexcept]</h3>
<p>These comparisons for equality/inequality are, well, <i>bitwise</i>.</p>
<p>References <b>bitset()</b>.</p> <h3>template&lt;size_t _Nb&gt; <b>bitset</b>&lt; _Nb &gt; <b>std::bitset</b>&lt; _Nb &gt;::operator&gt;&gt; (size_t __position) const [inline], [noexcept]</h3>
<p>Self-explanatory.</p>
<p>References <b>bitset()</b>.</p> <h3>template&lt;size_t _Nb&gt; <b>bitset</b>&lt; _Nb &gt; &amp; <b>std::bitset</b>&lt; _Nb &gt;::operator&gt;&gt;= (size_t __position) [inline], [noexcept]</h3>
<p>Operations on bitsets.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> The number of places to shift.</p>
<p>These should be self-explanatory.</p> <h3>template&lt;size_t _Nb&gt; <b>reference</b> <b>std::bitset</b>&lt; _Nb &gt;::operator[] (size_t __position) [inline]</h3>
<p>Array-indexing support.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> Index into the bitset.</p>
<p><b>Returns</b></p>
<p>A bool for a <i>const bitset</i>. For non-const bitsets, an instance of the reference proxy class.</p>
<p><b>Note</b></p>
<p>These operators do no range checking and throw no exceptions, as required by DR 11 to the standard.</p>
<p>_GLIBCXX_RESOLVE_LIB_DEFECTS Note that this implementation already resolves DR 11 (items 1 and 2), but does not do the range-checking required by that DR's resolution. -pme The DR has since been changed: range-checking is a precondition (users' responsibility), and these functions must not throw. -pme</p> <h3>template&lt;size_t _Nb&gt; bool <b>std::bitset</b>&lt; _Nb &gt;::operator[] (size_t __position) const [inline], [constexpr]</h3>
<p>Array-indexing support.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> Index into the bitset.</p>
<p><b>Returns</b></p>
<p>A bool for a <i>const bitset</i>. For non-const bitsets, an instance of the reference proxy class.</p>
<p><b>Note</b></p>
<p>These operators do no range checking and throw no exceptions, as required by DR 11 to the standard.</p>
<p>_GLIBCXX_RESOLVE_LIB_DEFECTS Note that this implementation already resolves DR 11 (items 1 and 2), but does not do the range-checking required by that DR's resolution. -pme The DR has since been changed: range-checking is a precondition (users' responsibility), and these functions must not throw. -pme</p>
<p>References <b>_Unchecked_test()</b>.</p> <h3>template&lt;size_t _Nb&gt; <b>bitset</b>&lt; _Nb &gt; &amp; <b>std::bitset</b>&lt; _Nb &gt;::operator^= (const <b>bitset</b>&lt; _Nb &gt; &amp; __rhs) [inline], [noexcept]</h3>
<p>Operations on bitsets.</p>
<p><b>Parameters</b></p>
<p><i>__rhs</i> A same-sized bitset.</p>
<p>These should be self-explanatory.</p>
<p>Referenced by <b>operator&lt;&lt;=()</b>.</p> <h3>template&lt;size_t _Nb&gt; <b>bitset</b>&lt; _Nb &gt; &amp; <b>std::bitset</b>&lt; _Nb &gt;::operator|= (const <b>bitset</b>&lt; _Nb &gt; &amp; __rhs) [inline], [noexcept]</h3>
<p>Operations on bitsets.</p>
<p><b>Parameters</b></p>
<p><i>__rhs</i> A same-sized bitset.</p>
<p>These should be self-explanatory.</p>
<p>References <b>bitset()</b>.</p> <h3>template&lt;size_t _Nb&gt; <b>bitset</b>&lt; _Nb &gt; <b>std::bitset</b>&lt; _Nb &gt;::operator~ () const [inline], [noexcept]</h3>
<p>See the no-argument flip().</p>
<p>References <b>bitset()</b>.</p> <h3>template&lt;size_t _Nb&gt; <b>bitset</b>&lt; _Nb &gt; &amp; <b>std::bitset</b>&lt; _Nb &gt;::reset () [inline], [noexcept]</h3>
<p>Sets every bit to false.</p> <h3>template&lt;size_t _Nb&gt; <b>bitset</b>&lt; _Nb &gt; &amp; <b>std::bitset</b>&lt; _Nb &gt;::reset (size_t __position) [inline]</h3>
<p>Sets a given bit to false.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> The index of the bit.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>pos</i> is bigger the size of the set.</p>
<p>Same as writing set(pos,false).</p>
<p>References <b>_Unchecked_reset()</b>.</p> <h3>template&lt;size_t _Nb&gt; <b>bitset</b>&lt; _Nb &gt; &amp; <b>std::bitset</b>&lt; _Nb &gt;::set () [inline], [noexcept]</h3>
<p>Sets every bit to true.</p> <h3>template&lt;size_t _Nb&gt; <b>bitset</b>&lt; _Nb &gt; &amp; <b>std::bitset</b>&lt; _Nb &gt;::set (size_t __position, bool __val = true) [inline]</h3>
<p>Sets a given bit to a particular value.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> The index of the bit.
<br/>
<i>__val</i> Either true or false, defaults to true.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>pos</i> is bigger the size of the set.</p>
<p>References <b>_Unchecked_set()</b>.</p> <h3>template&lt;size_t _Nb&gt; size_t <b>std::bitset</b>&lt; _Nb &gt;::size () const [inline], [constexpr], [noexcept]</h3>
<p>Returns the total number of bits.</p> <h3>template&lt;size_t _Nb&gt; bool <b>std::bitset</b>&lt; _Nb &gt;::test (size_t __position) const [inline]</h3>
<p>Tests the value of a bit.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> The index of a bit.</p>
<p><b>Returns</b></p>
<p>The value at <i>pos</i>.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>pos</i> is bigger the size of the set.</p>
<p>References <b>_Unchecked_test()</b>.</p> <h3>template&lt;size_t _Nb&gt; template&lt;class _CharT, class _Traits, class _Alloc&gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt; <b>std::bitset</b>&lt; _Nb &gt;::to_string () const [inline]</h3>
<p>Returns a character interpretation of the bitset.</p>
<p><b>Returns</b></p>
<p>The string equivalent of the bits.</p>
<p>Note the ordering of the bits: decreasing character positions correspond to increasing bit positions (see the main class notes for an example).</p> <h3>template&lt;size_t _Nb&gt; unsigned long <b>std::bitset</b>&lt; _Nb &gt;::to_ulong () const [inline]</h3>
<p>Returns a numerical interpretation of the bitset.</p>
<p><b>Returns</b></p>
<p>The integral equivalent of the bits.</p>
<p><b>Exceptions</b></p>
<p><i>std::overflow_error</i> If there are too many bits to be represented in an unsigned long.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
