---
title: "std::tr2::dynamic_bitset(3)"
name: "std-tr2-dynamic_bitset"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-tr2-dynamic_bitset/"
description: "std::tr2::dynamic_bitset< _WordT, _Alloc > – The dynamic_bitset class represents a sequence of bits."
---

<p>std::tr2::dynamic_bitset&lt; _WordT, _Alloc &gt; – The dynamic_bitset class represents a sequence of bits.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;dynamic_bitset&gt;</code></pre><p>Inherits std::tr2::__dynamic_bitset_base&lt; _WordT, _Alloc &gt;.</p><h3>Classes</h3><p>class reference</p><h3>Public Types</h3><pre><code>typedef __dynamic_bitset_base&lt; _WordT, _Alloc &gt; _Base
typedef _Alloc allocator_type
typedef _WordT block_type
typedef bool const_reference
typedef size_t size_type</code></pre><h3>Public Member Functions</h3><p>dynamic_bitset ()=default All bits set to zero. dynamic_bitset (const allocator_type &amp;__alloc) All bits set to zero. dynamic_bitset (const char *__str, const allocator_type &amp;__alloc=allocator_type()) Construct from a string. dynamic_bitset (const dynamic_bitset &amp;)=default Copy constructor. template&lt;typename _CharT, typename _Traits, typename _Alloc1&gt; dynamic_bitset (const std::basic_string&lt; _CharT, _Traits, _Alloc1 &gt; &amp;__str, typename basic_string&lt; _CharT, _Traits, _Alloc1 &gt;::size_type __pos=0, typename basic_string&lt; _CharT, _Traits, _Alloc1 &gt;::size_type __n=std::basic_string&lt; _CharT, _Traits, _Alloc1 &gt;::npos, _CharT __zero=_CharT('0'), _CharT __one=_CharT('1'), const allocator_type &amp;__alloc=allocator_type()) Use a subset of a string. dynamic_bitset (dynamic_bitset &amp;&amp;__b) noexcept Move constructor. dynamic_bitset (initializer_list&lt; block_type &gt; __il, const allocator_type &amp;__alloc=allocator_type()) dynamic_bitset (size_type __nbits, unsigned long long __val=0ULL, const allocator_type &amp;__alloc=allocator_type()) Initial bits bitwise-copied from a single word (others set to zero). template&lt;typename _Traits = std::char_traits&lt;char&gt;, typename _CharT = typename _Traits::char_type&gt; void _M_copy_from_ptr (const _CharT *, size_t, size_t, size_t, _CharT __zero=_CharT('0'), _CharT __one=_CharT('1')) template&lt;typename _CharT, typename _Traits, typename _Alloc1&gt; void _M_copy_from_string (const basic_string&lt; _CharT, _Traits, _Alloc1 &gt; &amp;__str, size_t __pos, size_t __n, _CharT __zero=_CharT('0'), _CharT __one=_CharT('1')) template&lt;typename _CharT, typename _Traits, typename _Alloc1&gt; void _M_copy_to_string (std::basic_string&lt; _CharT, _Traits, _Alloc1 &gt; &amp;__str, _CharT __zero=_CharT('0'), _CharT __one=_CharT('1')) const bool all () const Tests whether all the bits are on. bool any () const Tests whether any of the bits are on. template&lt;typename _BlockInputIterator&gt; void append (_BlockInputIterator __first, _BlockInputIterator __last) Append an iterator range of blocks. void append (block_type __block) Append a block. void append (initializer_list&lt; block_type &gt; __il) void clear () Clear the bitset. size_type count () const noexcept Returns the number of bits which are set. bool empty () const noexcept Returns true if the dynamic_bitset is empty. size_type find_first () const Finds the index of the first on"bit. size_type find_next (size_t __prev) const Finds the index of the next on"bitafterprev. dynamic_bitset &amp; flip () Toggles every bit to its opposite value. dynamic_bitset &amp; flip (size_type __pos) Toggles a given bit to its opposite value. allocator_type get_allocator () const noexcept Return the allocator for the bitset. bool is_proper_subset_of (const dynamic_bitset &amp;__b) const bool is_subset_of (const dynamic_bitset &amp;__b) const constexpr size_type max_size () noexcept Returns the maximum size of a dynamic_bitset object having the same type as *this. The real answer is max() * bits_per_block but is likely to overflow. bool none () const Tests whether any of the bits are on. size_type num_blocks () const noexcept Returns the total number of blocks. dynamic_bitset &amp; operator= (const dynamic_bitset &amp;)=default Copy assignment operator. dynamic_bitset &amp; operator= (dynamic_bitset &amp;&amp;__b) noexcept(std::is_nothrow_move_assignable&lt; _Base &gt;::value) Move assignment operator. dynamic_bitset operator~ () const See the no-argument flip(). void push_back (bool __bit) Push a bit onto the high end of the bitset. dynamic_bitset &amp; reset () Sets every bit to false. dynamic_bitset &amp; reset (size_type __pos) Sets a given bit to false. void resize (size_type __nbits, bool __value=false) Resize the bitset. dynamic_bitset &amp; set () Sets every bit to true. dynamic_bitset &amp; set (size_type __pos, bool __val=true) Sets a given bit to a particular value. size_type size () const noexcept Returns the total number of bits. void swap (dynamic_bitset &amp;__b) noexcept Swap with another bitset. bool test (size_type __pos) const Tests the value of a bit. template&lt;typename _CharT = char, typename _Traits = std::char_traits&lt;_CharT&gt;, typename _Alloc1 = std::allocator&lt;_CharT&gt;&gt; std::basic_string&lt; _CharT, _Traits, _Alloc1 &gt; to_string (_CharT __zero=_CharT('0'), _CharT __one=_CharT('1')) const Returns a character interpretation of the dynamic_bitset. unsigned long long to_ullong () const Returns a numerical interpretation of the dynamic_bitset. unsigned long to_ulong () const Returns a numerical interpretation of the dynamic_bitset.</p><p>dynamic_bitset &amp; operator&amp;= (const dynamic_bitset &amp;__rhs) Operations on dynamic_bitsets. dynamic_bitset &amp; operator&amp;= (dynamic_bitset &amp;&amp;__rhs) Operations on dynamic_bitsets. dynamic_bitset &amp; operator|= (const dynamic_bitset &amp;__rhs) Operations on dynamic_bitsets. dynamic_bitset &amp; operator^= (const dynamic_bitset &amp;__rhs) Operations on dynamic_bitsets. dynamic_bitset &amp; operator-= (const dynamic_bitset &amp;__rhs) Operations on dynamic_bitsets.</p><p>dynamic_bitset &amp; operator&lt;&lt;= (size_type __pos) Operations on dynamic_bitsets. dynamic_bitset &amp; operator&gt;&gt;= (size_type __pos) Operations on dynamic_bitsets.</p><p>reference operator[] (size_type __pos) Array-indexing support. const_reference operator[] (size_type __pos) const Array-indexing support.</p><p>dynamic_bitset operator&lt;&lt; (size_type __pos) const Self-explanatory. dynamic_bitset operator&gt;&gt; (size_type __pos) const Self-explanatory.</p><h3>Static Public Attributes</h3><p>static const size_type bits_per_block static const size_type npos</p><h3>Friends</h3><p>bool operator&lt; (const dynamic_bitset &amp;__lhs, const dynamic_bitset &amp;__rhs) noexcept bool operator== (const dynamic_bitset &amp;__lhs, const dynamic_bitset &amp;__rhs) noexcept class reference</p><h2>Detailed Description</h2> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt;</h3>
<p>class std::tr2::dynamic_bitset&lt; _WordT, _Alloc &gt;&quot;The dynamic_bitset class represents a sequence of bits.</p>
<p>See N2050, Proposal to Add a Dynamically Sizeable Bitset to the Standard Library. http://www.open-std.org/jtc1/sc22/wg21/docs/papers/2006/n2050.pdf</p>

<p>In the general unoptimized case, storage is allocated in word-sized blocks. Let B be the number of bits in a word, then (Nb+(B-1))/B words will be used for storage. B - NbB bits are unused. (They are the high-order bits in the highest word.) It is a class invariant that those unused bits are always zero.</p>

<p>If you think of dynamic_bitset as &quot;a simple array of bits,&quot; be aware that your mental picture is reversed: a dynamic_bitset behaves the same way as bits in integers do, with the bit at index 0 in the &quot;least significant / right-hand&quot; position, and the bit at index Nb-1 in the &quot;most significant / left-hand&quot; position. Thus, unlike other containers, a dynamic_bitset's index &quot;counts from right to left,&quot; to put it very loosely.</p>

<p>This behavior is preserved when translating to and from strings. For example, the first line of the following program probably prints &quot;b('a') is 0001100001&quot; on a modern ASCII system.</p>

<pre>#include &lt;dynamic_bitset&gt;
#include &lt;iostream&gt;
#include &lt;sstream&gt;
using namespace std;
int main()
{
    long         a = 'a';
    dynamic_bitset&lt;&gt; b(a);
    cout &lt;&lt; &quot;b('a') is &quot; &lt;&lt; b &lt;&lt; endl;
    ostringstream s;
    s &lt;&lt; b;
    string  str = s.str();
    cout &lt;&lt; &quot;index 3 in the string is &quot; &lt;&lt; str[3] &lt;&lt; &quot; but\n&quot;
         &lt;&lt; &quot;index 3 in the bitset is &quot; &lt;&lt; b[3] &lt;&lt; endl;
}</pre>
<p>Most of the actual code isn't contained in dynamic_bitset&lt;&gt; itself, but in the base class __dynamic_bitset_base. The base class works with whole words, not with individual bits. This allows us to specialize __dynamic_bitset_base for the important special case where the dynamic_bitset is only a single word.</p>

<p>Extra confusion can result due to the fact that the storage for __dynamic_bitset_base <i>is</i> a vector, and is indexed as such. This is carefully encapsulated.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::dynamic_bitset () [default]</h3>
<p>All bits set to zero.</p>
<p>Referenced by <b>dynamic_bitset()</b>, <b>dynamic_bitset()</b>, <b>operator&amp;=()</b>, <b>operator&amp;=()</b>, <b>operator-=()</b>, <b>operator&lt;&lt;()</b>, <b>operator&lt;&lt;=()</b>, <b>operator=()</b>, <b>operator=()</b>, <b>operator&gt;&gt;()</b>, <b>operator^=()</b>, <b>operator|=()</b>, <b>operator~()</b>, and <b>swap()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::dynamic_bitset (const allocator_type &amp; __alloc) [inline], [explicit]</h3>
<p>All bits set to zero.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::dynamic_bitset (size_type __nbits, unsigned long long __val = 0ULL, const allocator_type &amp; __alloc = allocator_type()) [inline], [explicit]</h3>
<p>Initial bits bitwise-copied from a single word (others set to zero).</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; template&lt;typename _CharT, typename _Traits, typename _Alloc1&gt; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::dynamic_bitset (const <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc1 &gt; &amp; __str, typename <b>basic_string</b>&lt; _CharT, _Traits, _Alloc1 &gt;::size_type __pos = 0, typename <b>basic_string</b>&lt; _CharT, _Traits, _Alloc1 &gt;::size_type __n = <b>std::basic_string</b>&lt;_CharT, _Traits, _Alloc1&gt;::npos<b>, _CharT __zero = </b>_CharT('0')<b>, _CharT __one = </b>_CharT('1')<b>, const allocator_type &amp; __alloc = </b>allocator_type()<b>)</b> [inline]<b>, </b> [explicit]<b></b></h3>
<p>Use a subset of a string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> A string of '0' and '1' characters.
<br/>
<i>__pos</i> Index of the first character in __str to use.
<br/>
<i>__n</i> The number of characters to copy.
<br/>
<i>__zero</i> The character to use for unset bits.
<br/>
<i>__one</i> The character to use for set bits.
<br/>
<i>__alloc</i> An allocator.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If __pos is bigger the size of __str.
<br/>
<i>std::invalid_argument</i> If a character appears in the string which is neither '0' nor '1'.</p>
<p>References <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::npos</b>, and <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::size()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::dynamic_bitset (const char * __str, const allocator_type &amp; __alloc = allocator_type()) [inline], [explicit]</h3>
<p>Construct from a string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> A string of '0' and '1' characters.
<br/>
<i>__alloc</i> An allocator.</p>
<p><b>Exceptions</b></p>
<p><i>std::invalid_argument</i> If a character appears in the string which is neither '0' nor '1'.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::dynamic_bitset (const dynamic_bitset&lt; _WordT, _Alloc &gt; &amp; ) [default]</h3>
<p>Copy constructor.</p>
<p>References <b>dynamic_bitset()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::dynamic_bitset (dynamic_bitset&lt; _WordT, _Alloc &gt; &amp;&amp; __b) [inline], [noexcept]</h3>
<p>Move constructor.</p>
<p>References <b>dynamic_bitset()</b>, and <b>std::move()</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; bool <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::all () const [inline]</h3>
<p>Tests whether all the bits are on.</p>
<p><b>Returns</b></p>
<p>True if all the bits are set.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; bool <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::any () const [inline]</h3>
<p>Tests whether any of the bits are on.</p>
<p><b>Returns</b></p>
<p>True if at least one bit is set.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; template&lt;typename _BlockInputIterator&gt; void <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::append (_BlockInputIterator __first, _BlockInputIterator __last) [inline]</h3>
<p>Append an iterator range of blocks.</p>
<p>References <b>append()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; void <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::append (block_type __block) [inline]</h3>
<p>Append a block.</p>
<p>Referenced by <b>append()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; void <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::clear () [inline]</h3>
<p>Clear the bitset.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; size_type <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::count () const [inline], [noexcept]</h3>
<p>Returns the number of bits which are set.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; bool <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::empty () const [inline], [nodiscard], [noexcept]</h3>
<p>Returns true if the dynamic_bitset is empty.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; size_type <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::find_first () const [inline]</h3>
<p>Finds the index of the first &quot;on&quot; bit.</p>
<p><b>Returns</b></p>
<p>The index of the first bit set, or size() if not found.</p>
<p><b>See also</b></p>
<p>find_next</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; size_type <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::find_next (size_t __prev) const [inline]</h3>
<p>Finds the index of the next &quot;on&quot; bit after prev.</p>
<p><b>Returns</b></p>
<p>The index of the next bit set, or size() if not found.</p>
<p><b>Parameters</b></p>
<p><i>__prev</i> Where to start searching.</p>
<p><b>See also</b></p>
<p>find_first</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>dynamic_bitset</b> &amp; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::flip () [inline]</h3>
<p>Toggles every bit to its opposite value.</p>
<p>Referenced by <b>operator~()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>dynamic_bitset</b> &amp; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::flip (size_type __pos) [inline]</h3>
<p>Toggles a given bit to its opposite value.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> The index of the bit.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>__pos</i> is bigger the size of the set.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; allocator_type <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::get_allocator () const [inline], [noexcept]</h3>
<p>Return the allocator for the bitset.</p>
<p>Referenced by <b>operator=()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; size_type <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::max_size () [inline], [constexpr], [noexcept]</h3>
<p>Returns the maximum size of a dynamic_bitset object having the same type as *this. The real answer is max() * bits_per_block but is likely to overflow.</p>
<p>References <b>std::numeric_limits&lt; _Tp &gt;::max()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; bool <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::none () const [inline]</h3>
<p>Tests whether any of the bits are on.</p>
<p><b>Returns</b></p>
<p>True if none of the bits are set.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; size_type <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::num_blocks () const [inline], [noexcept]</h3>
<p>Returns the total number of blocks.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>dynamic_bitset</b> &amp; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::operator&amp;= (const <b>dynamic_bitset</b>&lt; _WordT, _Alloc &gt; &amp; __rhs) [inline]</h3>
<p>Operations on dynamic_bitsets.</p>
<p><b>Parameters</b></p>
<p><i>__rhs</i> A same-sized dynamic_bitset.</p>
<p>These should be self-explanatory.</p>
<p>References <b>dynamic_bitset()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>dynamic_bitset</b> &amp; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::operator&amp;= (<b>dynamic_bitset</b>&lt; _WordT, _Alloc &gt; &amp;&amp; __rhs) [inline]</h3>
<p>Operations on dynamic_bitsets.</p>
<p><b>Parameters</b></p>
<p><i>__rhs</i> A same-sized dynamic_bitset.</p>
<p>These should be self-explanatory.</p>
<p>References <b>dynamic_bitset()</b>, and <b>std::move()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>dynamic_bitset</b> &amp; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::operator-= (const <b>dynamic_bitset</b>&lt; _WordT, _Alloc &gt; &amp; __rhs) [inline]</h3>
<p>Operations on dynamic_bitsets.</p>
<p><b>Parameters</b></p>
<p><i>__rhs</i> A same-sized dynamic_bitset.</p>
<p>These should be self-explanatory.</p>
<p>References <b>dynamic_bitset()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>dynamic_bitset</b> <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::operator&lt;&lt; (size_type __pos) const [inline]</h3>
<p>Self-explanatory.</p>
<p>References <b>dynamic_bitset()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>dynamic_bitset</b> &amp; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::operator&lt;&lt;= (size_type __pos) [inline]</h3>
<p>Operations on dynamic_bitsets.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> The number of places to shift.</p>
<p>These should be self-explanatory.</p>
<p>References <b>dynamic_bitset()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>dynamic_bitset</b> &amp; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::operator= (const <b>dynamic_bitset</b>&lt; _WordT, _Alloc &gt; &amp; ) [default]</h3>
<p>Copy assignment operator.</p>
<p>References <b>dynamic_bitset()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>dynamic_bitset</b> &amp; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::operator= (<b>dynamic_bitset</b>&lt; _WordT, _Alloc &gt; &amp;&amp; __b) [inline], [noexcept]</h3>
<p>Move assignment operator.</p>
<p>References <b>dynamic_bitset()</b>, and <b>get_allocator()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>dynamic_bitset</b> <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::operator&gt;&gt; (size_type __pos) const [inline]</h3>
<p>Self-explanatory.</p>
<p>References <b>dynamic_bitset()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>dynamic_bitset</b> &amp; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::operator&gt;&gt;= (size_type __pos) [inline]</h3>
<p>Operations on dynamic_bitsets.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> The number of places to shift.</p>
<p>These should be self-explanatory.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>reference</b> <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::operator[] (size_type __pos) [inline]</h3>
<p>Array-indexing support.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index into the dynamic_bitset.</p>
<p><b>Returns</b></p>
<p>A bool for a 'const dynamic_bitset'. For non-const bitsets, an instance of the reference proxy class.</p>
<p><b>Note</b></p>
<p>These operators do no range checking and throw no exceptions, as required by DR 11 to the standard.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; const_reference <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::operator[] (size_type __pos) const [inline]</h3>
<p>Array-indexing support.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index into the dynamic_bitset.</p>
<p><b>Returns</b></p>
<p>A bool for a 'const dynamic_bitset'. For non-const bitsets, an instance of the reference proxy class.</p>
<p><b>Note</b></p>
<p>These operators do no range checking and throw no exceptions, as required by DR 11 to the standard.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>dynamic_bitset</b> &amp; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::operator^= (const <b>dynamic_bitset</b>&lt; _WordT, _Alloc &gt; &amp; __rhs) [inline]</h3>
<p>Operations on dynamic_bitsets.</p>
<p><b>Parameters</b></p>
<p><i>__rhs</i> A same-sized dynamic_bitset.</p>
<p>These should be self-explanatory.</p>
<p>References <b>dynamic_bitset()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>dynamic_bitset</b> &amp; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::operator|= (const <b>dynamic_bitset</b>&lt; _WordT, _Alloc &gt; &amp; __rhs) [inline]</h3>
<p>Operations on dynamic_bitsets.</p>
<p><b>Parameters</b></p>
<p><i>__rhs</i> A same-sized dynamic_bitset.</p>
<p>These should be self-explanatory.</p>
<p>References <b>dynamic_bitset()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>dynamic_bitset</b> <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::operator~ () const [inline]</h3>
<p>See the no-argument flip().</p>
<p>References <b>dynamic_bitset()</b>, and <b>flip()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; void <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::push_back (bool __bit) [inline]</h3>
<p>Push a bit onto the high end of the bitset.</p>
<p>References <b>size()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>dynamic_bitset</b> &amp; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::reset () [inline]</h3>
<p>Sets every bit to false.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>dynamic_bitset</b> &amp; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::reset (size_type __pos) [inline]</h3>
<p>Sets a given bit to false.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> The index of the bit.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>__pos</i> is bigger the size of the set.</p>
<p>Same as writing set(__pos, false).</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; void <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::resize (size_type __nbits, bool __value = false) [inline]</h3>
<p>Resize the bitset.</p>
<p>Referenced by <b>std::tr2::operator&gt;&gt;()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>dynamic_bitset</b> &amp; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::set () [inline]</h3>
<p>Sets every bit to true.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; <b>dynamic_bitset</b> &amp; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::set (size_type __pos, bool __val = true) [inline]</h3>
<p>Sets a given bit to a particular value.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> The index of the bit.
<br/>
<i>__val</i> Either true or false, defaults to true.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>__pos</i> is bigger the size of the set.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; size_type <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::size () const [inline], [noexcept]</h3>
<p>Returns the total number of bits.</p>
<p>Referenced by <b>std::tr2::operator&gt;&gt;()</b>, and <b>push_back()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; void <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::swap (<b>dynamic_bitset</b>&lt; _WordT, _Alloc &gt; &amp; __b) [inline], [noexcept]</h3>
<p>Swap with another bitset.</p>
<p>References <b>dynamic_bitset()</b>, and <b>std::swap()</b>.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; bool <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::test (size_type __pos) const [inline]</h3>
<p>Tests the value of a bit.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> The index of a bit.</p>
<p><b>Returns</b></p>
<p>The value at <i>__pos</i>.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>__pos</i> is bigger the size of the set.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; template&lt;typename _CharT = char, typename _Traits = std::char_traits&lt;_CharT&gt;, typename _Alloc1 = std::allocator&lt;_CharT&gt;&gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc1 &gt; <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::to_string (_CharT __zero = _CharT('0'), _CharT __one = _CharT('1')) const [inline]</h3>
<p>Returns a character interpretation of the dynamic_bitset.</p>
<p><b>Returns</b></p>
<p>The string equivalent of the bits.</p>
<p>Note the ordering of the bits: decreasing character positions correspond to increasing bit positions (see the main class notes for an example).</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; unsigned long long <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::to_ullong () const [inline]</h3>
<p>Returns a numerical interpretation of the dynamic_bitset.</p>
<p><b>Returns</b></p>
<p>The integral equivalent of the bits.</p>
<p><b>Exceptions</b></p>
<p><i>std::overflow_error</i> If there are too many bits to be represented in an unsigned long.</p> <h3>template&lt;typename _WordT = unsigned long long, typename _Alloc = std::allocator&lt;_WordT&gt;&gt; unsigned long <b>std::tr2::dynamic_bitset</b>&lt; _WordT, _Alloc &gt;::to_ulong () const [inline]</h3>
<p>Returns a numerical interpretation of the dynamic_bitset.</p>
<p><b>Returns</b></p>
<p>The integral equivalent of the bits.</p>
<p><b>Exceptions</b></p>
<p><i>std::overflow_error</i> If there are too many bits to be represented in an unsigned long.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
