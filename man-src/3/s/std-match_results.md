---
title: "std::match_results(3)"
name: "std-match_results"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-match_results/"
description: "std::match_results< _Bi_iter, _Alloc > – The results of a match or search operation."
---

<p>std::match_results&lt; _Bi_iter, _Alloc &gt; – The results of a match or search operation.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;regex.h&gt;</code></pre><p>Inherits std::vector&lt; _Tp, _Alloc &gt;.</p><h3>Public Types</h3><p>28.10 Public Types</p><pre><code>typedef sub_match&lt; _Bi_iter &gt; value_type
typedef const value_type &amp; const_reference
typedef value_type &amp; reference
typedef _Base_type::const_iterator const_iterator
typedef const_iterator iterator
typedef __iter_traits::difference_type difference_type
typedef allocator_traits&lt; _Alloc &gt;::size_type size_type
typedef _Alloc allocator_type
typedef __iter_traits::value_type char_type
typedef std::basic_string&lt; char_type &gt; string_type</code></pre><h3>Public Member Functions</h3><p>bool ready () const noexcept Indicates if the match_results is ready.</p><p>28.10.1 Construction, Copying, and Destruction</p><p>match_results () Constructs a default match_results container. match_results (const _Alloc &amp;__a) noexcept Constructs a default match_results container. match_results (const match_results &amp;)=default Copy constructs a match_results. match_results (match_results &amp;&amp;) noexcept=default Move constructs a match_results. match_results &amp; operator= (const match_results &amp;)=default Assigns rhs to *this. match_results &amp; operator= (match_results &amp;&amp;)=default Move-assigns rhs to *this. ~match_results ()=default Destroys a match_results object.</p><p>28.10.2 Size</p><p>size_type size () const noexcept Gets the number of matches and submatches. size_type max_size () const noexcept Gets the number of matches and submatches. bool empty () const noexcept Indicates if the match_results contains no results.</p><p>28.10.4 Element Access</p><p>difference_type length (size_type __sub=0) const Gets the length of the indicated submatch. difference_type position (size_type __sub=0) const Gets the offset of the beginning of the indicated submatch. string_type str (size_type __sub=0) const Gets the match or submatch converted to a string type. const_reference operator[] (size_type __sub) const Gets a sub_match reference for the match or submatch. const_reference prefix () const Gets a sub_match representing the match prefix. const_reference suffix () const Gets a sub_match representing the match suffix. const_iterator begin () const noexcept Gets an iterator to the start of the sub_match collection. const_iterator cbegin () const noexcept Gets an iterator to the start of the sub_match collection. const_iterator end () const noexcept Gets an iterator to one-past-the-end of the collection. const_iterator cend () const noexcept Gets an iterator to one-past-the-end of the collection.</p><p>28.10.5 Formatting These functions perform formatted substitution of the matched character sequences into their target. The format specifiers and escape sequences accepted by these functions are determined by their flags parameter as documented above.</p><p>template&lt;typename _Out_iter&gt; _Out_iter format (_Out_iter __out, const char_type *__fmt_first, const char_type *__fmt_last, match_flag_type __flags=regex_constants::format_default) const template&lt;typename _Out_iter, typename _St, typename _Sa&gt; _Out_iter format (_Out_iter __out, const basic_string&lt; char_type, _St, _Sa &gt; &amp;__fmt, match_flag_type __flags=regex_constants::format_default) const template&lt;typename _St, typename _Sa&gt; basic_string&lt; char_type, _St, _Sa &gt; format (const basic_string&lt; char_type, _St, _Sa &gt; &amp;__fmt, match_flag_type __flags=regex_constants::format_default) const string_type format (const char_type *__fmt, match_flag_type __flags=regex_constants::format_default) const</p><p>28.10.6 Allocator</p><p>allocator_type get_allocator () const noexcept Gets a copy of the allocator.</p><p>28.10.7 Swap</p><p>void swap (match_results &amp;__that) noexcept Swaps the contents of two match_results.</p><h3>Private Member Functions</h3><p>iterator begin () noexcept iterator end () noexcept const_reference operator[] (size_type __n) const noexcept Subscript access to the data contained in the vector. reference operator[] (size_type __n) noexcept Subscript access to the data contained in the vector. void swap (vector &amp;__x) noexcept Swaps data with another vector.</p><h3>Friends</h3><p>template&lt;typename, typename, typename&gt; class regex_iterator</p><h2>Detailed Description</h2> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt;</h3>
<p>class std::match_results&lt; _Bi_iter, _Alloc &gt;&quot;The results of a match or search operation.</p>
<p>A collection of character sequences representing the result of a regular expression match. Storage for the collection is allocated and freed as necessary by the member functions of class template match_results.</p>

<p>This class satisfies the Sequence requirements, with the exception that only the operations defined for a const-qualified Sequence are supported.</p>

<p>The sub_match object stored at index 0 represents sub-expression 0, i.e. the whole match. In this case the sub_match member matched is always true. The sub_match object stored at index n denotes what matched the marked sub-expression n within the matched expression. If the sub-expression n participated in a regular expression match then the sub_match member matched evaluates to true, and members first and second denote the range of characters [first, second) which formed that match. Otherwise matched is false, and members first and second point to the end of the sequence that was searched.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::match_results () [inline]</h3>
<p>Constructs a default match_results container.</p>
<p><b>Postcondition</b></p>
<p>size() returns 0 and str() returns an empty string.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::match_results (const _Alloc &amp; __a) [inline], [explicit], [noexcept]</h3>
<p>Constructs a default match_results container.</p>
<p><b>Postcondition</b></p>
<p>size() returns 0 and str() returns an empty string.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::match_results (const match_results&lt; _Bi_iter, _Alloc &gt; &amp; ) [default]</h3>
<p>Copy constructs a match_results.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::match_results (match_results&lt; _Bi_iter, _Alloc &gt; &amp;&amp; ) [default], [noexcept]</h3>
<p>Move constructs a match_results.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::~<b>match_results</b> () [default]</h3>
<p>Destroys a match_results object.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; const_iterator <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::begin () const [inline], [noexcept]</h3>
<p>Gets an iterator to the start of the sub_match collection.</p>
<p>Referenced by <b>std::match_results&lt; const char * &gt;::cbegin()</b>, and <b>std::operator==()</b>.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; const_iterator <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::cbegin () const [inline], [noexcept]</h3>
<p>Gets an iterator to the start of the sub_match collection.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; const_iterator <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::cend () const [inline], [noexcept]</h3>
<p>Gets an iterator to one-past-the-end of the collection.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; bool <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::empty () const [inline], [nodiscard], [noexcept]</h3>
<p>Indicates if the match_results contains no results.</p>
<p><b>Return values</b></p>
<p><i>true</i> The match_results object is empty.
<br/>
<i>false</i> The match_results object is not empty.</p>
<p>Referenced by <b>std::operator==()</b>, <b>std::match_results&lt; const char * &gt;::prefix()</b>, and <b>std::match_results&lt; const char * &gt;::suffix()</b>.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; const_iterator <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::end () const [inline], [noexcept]</h3>
<p>Gets an iterator to one-past-the-end of the collection.</p>
<p>Referenced by <b>std::match_results&lt; const char * &gt;::cend()</b>, and <b>std::operator==()</b>.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; template&lt;typename _Out_iter, typename _St, typename _Sa&gt; _Out_iter <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::format (_Out_iter __out, const <b>basic_string</b>&lt; char_type, _St, _Sa &gt; &amp; __fmt, <b>match_flag_type</b> __flags = regex_constants::format_default) const [inline]</h3>
<p><b>Precondition</b></p>
<p>ready() == true</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; template&lt;typename _Out_iter&gt; _Out_iter <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::format (_Out_iter __out, const char_type * __fmt_first, const char_type * __fmt_last, <b>match_flag_type</b> __flags = regex_constants::format_default) const</h3>
<p><b>Precondition</b></p>
<p>ready() == true</p>
<p>Referenced by <b>std::match_results&lt; const char * &gt;::format()</b>, <b>std::match_results&lt; const char * &gt;::format()</b>, and <b>std::match_results&lt; const char * &gt;::format()</b>.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; template&lt;typename _St, typename _Sa&gt; <b>basic_string</b>&lt; char_type, _St, _Sa &gt; <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::format (const <b>basic_string</b>&lt; char_type, _St, _Sa &gt; &amp; __fmt, <b>match_flag_type</b> __flags = regex_constants::format_default) const [inline]</h3>
<p><b>Precondition</b></p>
<p>ready() == true</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; string_type <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::format (const char_type * __fmt, <b>match_flag_type</b> __flags = regex_constants::format_default) const [inline]</h3>
<p><b>Precondition</b></p>
<p>ready() == true</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; allocator_type <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::get_allocator () const [inline], [noexcept]</h3>
<p>Gets a copy of the allocator.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; difference_type <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::length (size_type __sub = 0) const [inline]</h3>
<p>Gets the length of the indicated submatch.</p>
<p><b>Parameters</b></p>
<p><i>__sub</i> indicates the submatch.</p>
<p><b>Precondition</b></p>
<p>ready() == true</p>
<p>This function returns the length of the indicated submatch, or the length of the entire match if __sub is zero (the default).</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; size_type <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::max_size () const [inline], [noexcept]</h3>
<p>Gets the number of matches and submatches. The number of matches for a given regular expression will be either 0 if there was no match or mark_count() + 1 if a match was successful. Some matches may be empty.</p>

<p><b>Returns</b></p>
<p>the number of matches found.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; <b>match_results</b> &amp; <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::operator= (const <b>match_results</b>&lt; _Bi_iter, _Alloc &gt; &amp; ) [default]</h3>
<p>Assigns rhs to *this.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; <b>match_results</b> &amp; <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::operator= (<b>match_results</b>&lt; _Bi_iter, _Alloc &gt; &amp;&amp; ) [default]</h3>
<p>Move-assigns rhs to *this.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; const_reference <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::operator[] (size_type __sub) const [inline]</h3>
<p>Gets a sub_match reference for the match or submatch.</p>
<p><b>Parameters</b></p>
<p><i>__sub</i> indicates the submatch.</p>
<p><b>Precondition</b></p>
<p>ready() == true</p>
<p>This function gets a reference to the indicated submatch, or the entire match if __sub is zero.</p>

<p>If __sub &gt;= size() then this function returns a sub_match with a special value indicating no submatch.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; difference_type <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::position (size_type __sub = 0) const [inline]</h3>
<p>Gets the offset of the beginning of the indicated submatch.</p>
<p><b>Parameters</b></p>
<p><i>__sub</i> indicates the submatch.</p>
<p><b>Precondition</b></p>
<p>ready() == true</p>
<p>This function returns the offset from the beginning of the target sequence to the beginning of the submatch, unless the value of __sub is zero (the default), in which case this function returns the offset from the beginning of the target sequence to the beginning of the match.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; const_reference <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::prefix () const [inline]</h3>
<p>Gets a sub_match representing the match prefix.</p>
<p><b>Precondition</b></p>
<p>ready() == true</p>
<p>This function gets a reference to a sub_match object representing the part of the target range between the start of the target range and the start of the match.</p>
<p>Referenced by <b>std::operator==()</b>.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; bool <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::ready () const [inline], [noexcept]</h3>
<p>Indicates if the match_results is ready.</p>
<p><b>Return values</b></p>
<p><i>true</i> The object has a fully-established result state.
<br/>
<i>false</i> The object is not ready.</p>
<p>Referenced by <b>std::operator==()</b>, <b>std::match_results&lt; const char * &gt;::operator[]()</b>, <b>std::match_results&lt; const char * &gt;::prefix()</b>, and <b>std::match_results&lt; const char * &gt;::suffix()</b>.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; size_type <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::size () const [inline], [noexcept]</h3>
<p>Gets the number of matches and submatches. The number of matches for a given regular expression will be either 0 if there was no match or mark_count() + 1 if a match was successful. Some matches may be empty.</p>

<p><b>Returns</b></p>
<p>the number of matches found.</p>
<p>Referenced by <b>std::operator==()</b>, and <b>std::match_results&lt; const char * &gt;::operator[]()</b>.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; string_type <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::str (size_type __sub = 0) const [inline]</h3>
<p>Gets the match or submatch converted to a string type.</p>
<p><b>Parameters</b></p>
<p><i>__sub</i> indicates the submatch.</p>
<p><b>Precondition</b></p>
<p>ready() == true</p>
<p>This function gets the submatch (or match, if __sub is zero) extracted from the target range and converted to the associated string type.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; const_reference <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::suffix () const [inline]</h3>
<p>Gets a sub_match representing the match suffix.</p>
<p><b>Precondition</b></p>
<p>ready() == true</p>
<p>This function gets a reference to a sub_match object representing the part of the target range between the end of the match and the end of the target range.</p>
<p>Referenced by <b>std::operator==()</b>.</p> <h3>template&lt;typename _Bi_iter, typename _Alloc = allocator&lt;sub_match&lt;_Bi_iter&gt; &gt;&gt; void <b>std::match_results</b>&lt; _Bi_iter, _Alloc &gt;::swap (<b>match_results</b>&lt; _Bi_iter, _Alloc &gt; &amp; __that) [inline], [noexcept]</h3>
<p>Swaps the contents of two match_results.</p>
<p>Referenced by <b>std::match_results&lt; const char * &gt;::swap()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
