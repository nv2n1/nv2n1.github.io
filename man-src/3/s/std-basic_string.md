---
title: "std::basic_string(3)"
name: "std-basic_string"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-basic_string/"
description: "std::basic_string< _CharT, _Traits, _Alloc > – Managing sequences of characters and character-like objects."
---

<p>std::basic_string&lt; _CharT, _Traits, _Alloc &gt; – Managing sequences of characters and character-like objects.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string&gt;</code></pre><p>Inherited by __gnu_debug::basic_string&lt; char &gt;, __gnu_debug::basic_string&lt; wchar_t &gt;, __gnu_debug::basic_string&lt; char16_t &gt;, __gnu_debug::basic_string&lt; char32_t &gt;, and __gnu_debug::basic_string&lt; _CharT, _Traits, _Allocator &gt;.</p><h3>Public Types</h3><pre><code>typedef _Alloc allocator_type
typedef __gnu_cxx::__normal_iterator&lt; const_pointer, basic_string &gt; const_iterator
typedef _CharT_alloc_traits::const_pointer const_pointer
typedef const value_type &amp; const_reference
typedef std::reverse_iterator&lt; const_iterator &gt; const_reverse_iterator
typedef _CharT_alloc_traits::difference_type difference_type
typedef __gnu_cxx::__normal_iterator&lt; pointer, basic_string &gt; iterator
typedef _CharT_alloc_traits::pointer pointer
typedef value_type &amp; reference
typedef std::reverse_iterator&lt; iterator &gt; reverse_iterator
typedef _CharT_alloc_traits::size_type size_type
typedef _Traits traits_type
typedef _Traits::char_type value_type</code></pre><h3>Public Member Functions</h3><p>basic_string () noexcept Default constructor creates an empty string. template&lt;class _InputIterator&gt; basic_string (_InputIterator __beg, _InputIterator __end, const _Alloc &amp;__a=_Alloc()) Construct string as copy of a range. basic_string (basic_string &amp;&amp;__str) noexcept Move construct string. basic_string (basic_string &amp;&amp;__str, const _Alloc &amp;__a) basic_string (const _Alloc &amp;__a) Construct an empty string using allocator a. basic_string (const _CharT *__s, const _Alloc &amp;__a=_Alloc()) Construct string as copy of a C string. basic_string (const _CharT *__s, size_type __n, const _Alloc &amp;__a=_Alloc()) Construct string initialized by a character array. template&lt;typename _Tp, typename = _If_sv&lt;_Tp, void&gt;&gt; basic_string (const _Tp &amp;__t, const _Alloc &amp;__a=_Alloc()) Construct string from a string_view. template&lt;typename _Tp, typename = enable_if_t&lt;is_convertible_v&lt;const _Tp&amp;, __sv_type&gt;&gt;&gt; basic_string (const _Tp &amp;__t, size_type __pos, size_type __n, const _Alloc &amp;__a=_Alloc()) Construct string from a substring of a string_view. basic_string (const basic_string &amp;__str) Construct string with copy of value of str. basic_string (const basic_string &amp;__str, const _Alloc &amp;__a) basic_string (const basic_string &amp;__str, size_type __pos, const _Alloc &amp;__a=_Alloc()) Construct string as copy of a substring. basic_string (const basic_string &amp;__str, size_type __pos, size_type __n) Construct string as copy of a substring. basic_string (const basic_string &amp;__str, size_type __pos, size_type __n, const _Alloc &amp;__a) Construct string as copy of a substring. basic_string (initializer_list&lt; _CharT &gt; __l, const _Alloc &amp;__a=_Alloc()) Construct string from an initializer list. basic_string (size_type __n, _CharT __c, const _Alloc &amp;__a=_Alloc()) Construct string as multiple characters. ~basic_string () noexcept Destroy the string instance. template&lt;typename _InputIterator&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; _M_replace_dispatch (iterator __i1, iterator __i2, _InputIterator __k1, _InputIterator __k2, __false_type) template&lt;typename _InIterator&gt; _CharT * _S_construct (_InIterator __beg, _InIterator __end, const _Alloc &amp;__a, forward_iterator_tag) template&lt;class _InputIterator&gt; basic_string &amp; append (_InputIterator __first, _InputIterator __last) Append a range of characters. basic_string &amp; append (const _CharT *__s) Append a C string. basic_string &amp; append (const _CharT *__s, size_type __n) Append a C substring. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; append (const _Tp &amp;__svt) Append a string_view. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; append (const _Tp &amp;__svt, size_type __pos, size_type __n=npos) Append a range of characters from a string_view. basic_string &amp; append (const basic_string &amp;__str) Append a string to this string. basic_string &amp; append (const basic_string &amp;__str, size_type __pos, size_type __n=npos) Append a substring. basic_string &amp; append (initializer_list&lt; _CharT &gt; __l) Append an initializer_list of characters. basic_string &amp; append (size_type __n, _CharT __c) Append multiple characters. template&lt;class _InputIterator&gt; basic_string &amp; assign (_InputIterator __first, _InputIterator __last) Set value to a range of characters. basic_string &amp; assign (basic_string &amp;&amp;__str) noexcept(allocator_traits&lt; _Alloc &gt;::is_always_equal::value) Set value to contents of another string. basic_string &amp; assign (const _CharT *__s) Set value to contents of a C string. basic_string &amp; assign (const _CharT *__s, size_type __n) Set value to a C substring. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; assign (const _Tp &amp;__svt) Set value from a string_view. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; assign (const _Tp &amp;__svt, size_type __pos, size_type __n=npos) Set value from a range of characters in a string_view. basic_string &amp; assign (const basic_string &amp;__str) Set value to contents of another string. basic_string &amp; assign (const basic_string &amp;__str, size_type __pos, size_type __n=npos) Set value to a substring of a string. basic_string &amp; assign (initializer_list&lt; _CharT &gt; __l) Set value to an initializer_list of characters. basic_string &amp; assign (size_type __n, _CharT __c) Set value to multiple characters. reference at (size_type __n) Provides access to the data contained in the string. const_reference at (size_type __n) const Provides access to the data contained in the string. reference back () const_reference back () const noexcept iterator begin () const_iterator begin () const noexcept const _CharT * c_str () const noexcept Return const pointer to null-terminated contents. size_type capacity () const noexcept const_iterator cbegin () const noexcept const_iterator cend () const noexcept void clear () noexcept int compare (const _CharT *__s) const noexcept Compare to a C string. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, int &gt; compare (const _Tp &amp;__svt) const noexcept(is_same&lt; _Tp, __sv_type &gt;::value) Compare to a string_view. int compare (const basic_string &amp;__str) const Compare to a string. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, int &gt; compare (size_type __pos, size_type __n, const _Tp &amp;__svt) const noexcept(is_same&lt; _Tp, __sv_type &gt;::value) Compare to a string_view. int compare (size_type __pos, size_type __n, const basic_string &amp;__str) const Compare substring to a string. int compare (size_type __pos, size_type __n1, const _CharT *__s) const Compare substring to a C string. int compare (size_type __pos, size_type __n1, const _CharT *__s, size_type __n2) const Compare substring against a character array. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, int &gt; compare (size_type __pos1, size_type __n1, const _Tp &amp;__svt, size_type __pos2, size_type __n2=npos) const noexcept(is_same&lt; _Tp, __sv_type &gt;::value) Compare to a string_view. int compare (size_type __pos1, size_type __n1, const basic_string &amp;__str, size_type __pos2, size_type __n2=npos) const Compare substring to a substring. size_type copy (_CharT *__s, size_type __n, size_type __pos=0) const Copy substring into C string. const_reverse_iterator crbegin () const noexcept const_reverse_iterator crend () const noexcept const _CharT * data () const noexcept Return const pointer to contents. _CharT * data () noexcept Return non-const pointer to contents. bool empty () const noexcept iterator end () const_iterator end () const noexcept iterator erase (iterator __first, iterator __last) Remove a range of characters. iterator erase (iterator __position) Remove one character. basic_string &amp; erase (size_type __pos=0, size_type __n=npos) Remove characters. size_type find (_CharT __c, size_type __pos=0) const noexcept Find position of a character. size_type find (const _CharT *__s, size_type __pos, size_type __n) const noexcept Find position of a C substring. size_type find (const _CharT *__s, size_type __pos=0) const noexcept Find position of a C string. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; find (const _Tp &amp;__svt, size_type __pos=0) const noexcept(is_same&lt; _Tp, __sv_type &gt;::value) Find position of a string_view. size_type find (const basic_string &amp;__str, size_type __pos=0) const noexcept Find position of a string. size_type find_first_not_of (_CharT __c, size_type __pos=0) const noexcept Find position of a different character. size_type find_first_not_of (const _CharT *__s, size_type __pos, size_type __n) const noexcept Find position of a character not in C substring. size_type find_first_not_of (const _CharT *__s, size_type __pos=0) const noexcept Find position of a character not in C string. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; find_first_not_of (const _Tp &amp;__svt, size_type __pos=0) const noexcept(is_same&lt; _Tp, __sv_type &gt;::value) Find position of a character not in a string_view. size_type find_first_not_of (const basic_string &amp;__str, size_type __pos=0) const noexcept Find position of a character not in string. size_type find_first_of (_CharT __c, size_type __pos=0) const noexcept Find position of a character. size_type find_first_of (const _CharT *__s, size_type __pos, size_type __n) const noexcept Find position of a character of C substring. size_type find_first_of (const _CharT *__s, size_type __pos=0) const noexcept Find position of a character of C string. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; find_first_of (const _Tp &amp;__svt, size_type __pos=0) const noexcept(is_same&lt; _Tp, __sv_type &gt;::value) Find position of a character of a string_view. size_type find_first_of (const basic_string &amp;__str, size_type __pos=0) const noexcept Find position of a character of string. size_type find_last_not_of (_CharT __c, size_type __pos=npos) const noexcept Find last position of a different character. size_type find_last_not_of (const _CharT *__s, size_type __pos, size_type __n) const noexcept Find last position of a character not in C substring. size_type find_last_not_of (const _CharT *__s, size_type __pos=npos) const noexcept Find last position of a character not in C string. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; find_last_not_of (const _Tp &amp;__svt, size_type __pos=npos) const noexcept(is_same&lt; _Tp, __sv_type &gt;::value) Find last position of a character not in a string_view. size_type find_last_not_of (const basic_string &amp;__str, size_type __pos=npos) const noexcept Find last position of a character not in string. size_type find_last_of (_CharT __c, size_type __pos=npos) const noexcept Find last position of a character. size_type find_last_of (const _CharT *__s, size_type __pos, size_type __n) const noexcept Find last position of a character of C substring. size_type find_last_of (const _CharT *__s, size_type __pos=npos) const noexcept Find last position of a character of C string. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; find_last_of (const _Tp &amp;__svt, size_type __pos=npos) const noexcept(is_same&lt; _Tp, __sv_type &gt;::value) Find last position of a character of string. size_type find_last_of (const basic_string &amp;__str, size_type __pos=npos) const noexcept Find last position of a character of string. reference front () const_reference front () const noexcept allocator_type get_allocator () const noexcept Return copy of allocator used to construct this string. iterator insert (iterator __p, _CharT __c) Insert one character. template&lt;class _InputIterator&gt; void insert (iterator __p, _InputIterator __beg, _InputIterator __end) Insert a range of characters. void insert (iterator __p, initializer_list&lt; _CharT &gt; __l) Insert an initializer_list of characters. void insert (iterator __p, size_type __n, _CharT __c) Insert multiple characters. basic_string &amp; insert (size_type __pos, const _CharT *__s) Insert a C string. basic_string &amp; insert (size_type __pos, const _CharT *__s, size_type __n) Insert a C substring. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; insert (size_type __pos, const _Tp &amp;__svt) Insert a string_view. basic_string &amp; insert (size_type __pos, size_type __n, _CharT __c) Insert multiple characters. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; insert (size_type __pos1, const _Tp &amp;__svt, size_type __pos2, size_type __n=npos) Insert a string_view. basic_string &amp; insert (size_type __pos1, const basic_string &amp;__str) Insert value of a string. basic_string &amp; insert (size_type __pos1, const basic_string &amp;__str, size_type __pos2, size_type __n=npos) Insert a substring. size_type length () const noexcept Returns the number of characters in the string, not including any null-termination. size_type max_size () const noexcept Returns the size() of the largest possible string. operator __sv_type () const noexcept Convert to a string_view. basic_string &amp; operator+= (_CharT __c) Append a character. basic_string &amp; operator+= (const _CharT *__s) Append a C string. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; operator+= (const _Tp &amp;__svt) Append a string_view. basic_string &amp; operator+= (const basic_string &amp;__str) Append a string to this string. basic_string &amp; operator+= (initializer_list&lt; _CharT &gt; __l) Append an initializer_list of characters. basic_string &amp; operator= (_CharT __c) Set value to string of length 1. basic_string &amp; operator= (basic_string &amp;&amp;__str) noexcept(/*conditional */) Move assign the value of str to this string. basic_string &amp; operator= (const _CharT *__s) Copy contents of s into this string. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; operator= (const _Tp &amp;__svt) Set value to string constructed from a string_view. basic_string &amp; operator= (const basic_string &amp;__str) Assign the value of str to this string. basic_string &amp; operator= (initializer_list&lt; _CharT &gt; __l) Set value to string constructed from initializer list. reference operator[] (size_type __pos) Subscript access to the data contained in the string. const_reference operator[] (size_type __pos) const noexcept Subscript access to the data contained in the string. void pop_back () Remove the last character. void push_back (_CharT __c) Append a single character. reverse_iterator rbegin () const_reverse_iterator rbegin () const noexcept reverse_iterator rend () const_reverse_iterator rend () const noexcept template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; replace (const_iterator __i1, const_iterator __i2, const _Tp &amp;__svt) Replace range of characters with string_view. basic_string &amp; replace (iterator __i1, iterator __i2, _CharT *__k1, _CharT *__k2) template&lt;class _InputIterator&gt; basic_string &amp; replace (iterator __i1, iterator __i2, _InputIterator __k1, _InputIterator __k2) Replace range of characters with range. basic_string &amp; replace (iterator __i1, iterator __i2, const _CharT *__k1, const _CharT *__k2) basic_string &amp; replace (iterator __i1, iterator __i2, const _CharT *__s) Replace range of characters with C string. basic_string &amp; replace (iterator __i1, iterator __i2, const _CharT *__s, size_type __n) Replace range of characters with C substring. basic_string &amp; replace (iterator __i1, iterator __i2, const basic_string &amp;__str) Replace range of characters with string. basic_string &amp; replace (iterator __i1, iterator __i2, const_iterator __k1, const_iterator __k2) basic_string &amp; replace (iterator __i1, iterator __i2, initializer_list&lt; _CharT &gt; __l) Replace range of characters with initializer_list. basic_string &amp; replace (iterator __i1, iterator __i2, iterator __k1, iterator __k2) basic_string &amp; replace (iterator __i1, iterator __i2, size_type __n, _CharT __c) Replace range of characters with multiple characters. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; replace (size_type __pos, size_type __n, const _Tp &amp;__svt) Replace range of characters with string_view. basic_string &amp; replace (size_type __pos, size_type __n, const basic_string &amp;__str) Replace characters with value from another string. basic_string &amp; replace (size_type __pos, size_type __n1, const _CharT *__s) Replace characters with value of a C string. basic_string &amp; replace (size_type __pos, size_type __n1, const _CharT *__s, size_type __n2) Replace characters with value of a C substring. basic_string &amp; replace (size_type __pos, size_type __n1, size_type __n2, _CharT __c) Replace characters with multiple characters. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; replace (size_type __pos1, size_type __n1, const _Tp &amp;__svt, size_type __pos2, size_type __n2=npos) Replace range of characters with string_view. basic_string &amp; replace (size_type __pos1, size_type __n1, const basic_string &amp;__str, size_type __pos2, size_type __n2=npos) Replace characters with value from another string. void reserve () Equivalent to shrink_to_fit(). void reserve (size_type __res_arg) Attempt to preallocate enough memory for specified number of characters. void resize (size_type __n) Resizes the string to the specified number of characters. void resize (size_type __n, _CharT __c) Resizes the string to the specified number of characters. size_type rfind (_CharT __c, size_type __pos=npos) const noexcept Find last position of a character. size_type rfind (const _CharT *__s, size_type __pos, size_type __n) const noexcept Find last position of a C substring. size_type rfind (const _CharT *__s, size_type __pos=npos) const noexcept Find last position of a C string. template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; rfind (const _Tp &amp;__svt, size_type __pos=npos) const noexcept(is_same&lt; _Tp, __sv_type &gt;::value) Find last position of a string_view. size_type rfind (const basic_string &amp;__str, size_type __pos=npos) const noexcept Find last position of a string. void shrink_to_fit () noexcept A non-binding request to reduce capacity() to size(). size_type size () const noexcept Returns the number of characters in the string, not including any null-termination. basic_string substr (size_type __pos=0, size_type __n=npos) const Get a substring. void swap (basic_string &amp;__s) noexcept(/*conditional */) Swap contents with another string.</p><h3>Static Public Attributes</h3><p>static const size_type npos Value returned by various member functions when they fail.</p><h3>Protected Types</h3><pre><code>typedef iterator __const_iterator</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt;</h3>
<p>class std::basic_string&lt; _CharT, _Traits, _Alloc &gt;&quot;Managing sequences of characters and character-like objects.</p>

<p><b>Template Parameters</b></p>
<p><i>_CharT</i> Type of character
<br/>
<i>_Traits</i> Traits for character type, defaults to char_traits&lt;_CharT&gt;.
<br/>
<i>_Alloc</i> Allocator type, defaults to allocator&lt;_CharT&gt;.</p>
<p>Meets the requirements of a container, a reversible container, and a sequence. Of the optional sequence requirements, only push_back, at, and array access are supported.</p>

<p><b>Todo</b></p>
<p>Needs documentation! See http://gcc.gnu.org/onlinedocs/libstdc++/manual/documentation_style.html</p>
<p>Documentation? What's that? Nathan Myers ncm@cantrip.org.</p>

<p>A string looks like this:</p>

<pre>                                     [_Rep]
                                     _M_length
[basic_string&lt;char_type&gt;]            _M_capacity
_M_dataplus                          _M_refcount
_M_p ----------------&gt;               unnamed array of char_type</pre>
<p>Where the _M_p points to the first character in the string, and you cast it to a pointer-to-_Rep and subtract 1 to get a pointer to the header.</p>

<p>This approach has the enormous advantage that a string object requires only one allocation. All the ugliness is confined within a single pair of inline functions, which each compile to a single <i>add</i> instruction: _Rep::_M_data(), and string::_M_rep(); and the allocation function which gets a block of raw bytes and with room enough and constructs a _Rep object at the front.</p>

<p>The reason you want _M_data pointing to the character array and not the _Rep is so that the debugger can see the string contents. (Probably we should add a non-inline member to get the _Rep for the debugger to use, so users can check the actual string length.)</p>

<p>Note that the _Rep object is a POD so that you can have a static <i>empty string</i> _Rep object already <i>constructed</i> before static constructors have run. The reference-count encoding is chosen so that a 0 indicates one reference, so you never try to destroy the empty-string _Rep object.</p>

<p>All but the last paragraph is considered pretty conventional for a C++ string implementation.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::basic_string () [inline], [noexcept]</h3>
<p>Default constructor creates an empty string.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::substr()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::basic_string (const _Alloc &amp; __a) [inline], [explicit]</h3>
<p>Construct an empty string using allocator <i>a</i>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::basic_string (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str) [inline]</h3>
<p>Construct string with copy of value of <i>str</i>.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> Source string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::basic_string (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos, const _Alloc &amp; __a = _Alloc())</h3>
<p>Construct string as copy of a substring.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> Source string.
<br/>
<i>__pos</i> Index of first character to copy from.
<br/>
<i>__a</i> Allocator to use.</p>
<p>References <b>npos</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::basic_string (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos, size_type __n)</h3>
<p>Construct string as copy of a substring.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> Source string.
<br/>
<i>__pos</i> Index of first character to copy from.
<br/>
<i>__n</i> Number of characters to copy.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::basic_string (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos, size_type __n, const _Alloc &amp; __a)</h3>
<p>Construct string as copy of a substring.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> Source string.
<br/>
<i>__pos</i> Index of first character to copy from.
<br/>
<i>__n</i> Number of characters to copy.
<br/>
<i>__a</i> Allocator to use.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::basic_string (const _CharT * __s, size_type __n, const _Alloc &amp; __a = _Alloc()) [inline]</h3>
<p>Construct string initialized by a character array.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> Source character array.
<br/>
<i>__n</i> Number of characters to copy.
<br/>
<i>__a</i> Allocator to use (default is default allocator).</p>
<p>NB: <i>__s</i> must have at least <i>__n</i> characters, '\0' has no special meaning.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::basic_string (const _CharT * __s, const _Alloc &amp; __a = _Alloc()) [inline]</h3>
<p>Construct string as copy of a C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> Source C string.
<br/>
<i>__a</i> Allocator to use (default is default allocator).</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::basic_string (size_type __n, _CharT __c, const _Alloc &amp; __a = _Alloc()) [inline]</h3>
<p>Construct string as multiple characters.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> Number of characters.
<br/>
<i>__c</i> Character to use.
<br/>
<i>__a</i> Allocator to use (default is default allocator).</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::basic_string (basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp;&amp; __str) [inline], [noexcept]</h3>
<p>Move construct string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> Source string.</p>
<p>The newly-created string contains the exact contents of <i>__str</i>. <i>__str</i> is a valid, but unspecified string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::basic_string (<b>initializer_list</b>&lt; _CharT &gt; __l, const _Alloc &amp; __a = _Alloc()) [inline]</h3>
<p>Construct string from an initializer list.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> std::initializer_list of characters.
<br/>
<i>__a</i> Allocator to use (default is default allocator).</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;class _InputIterator&gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::basic_string (_InputIterator __beg, _InputIterator __end, const _Alloc &amp; __a = _Alloc()) [inline]</h3>
<p>Construct string as copy of a range.</p>
<p><b>Parameters</b></p>
<p><i>__beg</i> Start of range.
<br/>
<i>__end</i> End of range.
<br/>
<i>__a</i> Allocator to use (default is default allocator).</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp, typename = enable_if_t&lt;is_convertible_v&lt;const _Tp&amp;, __sv_type&gt;&gt;&gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::basic_string (const _Tp &amp; __t, size_type __pos, size_type __n, const _Alloc &amp; __a = _Alloc()) [inline]</h3>
<p>Construct string from a substring of a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__t</i> Source object convertible to string view.
<br/>
<i>__pos</i> The index of the first character to copy from __t.
<br/>
<i>__n</i> The number of characters to copy from __t.
<br/>
<i>__a</i> Allocator to use.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp, typename = _If_sv&lt;_Tp, void&gt;&gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::basic_string (const _Tp &amp; __t, const _Alloc &amp; __a = _Alloc()) [inline], [explicit]</h3>
<p>Construct string from a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__t</i> Source object convertible to string view.
<br/>
<i>__a</i> Allocator to use (default is default allocator).</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::~basic_string () [inline], [noexcept]</h3>
<p>Destroy the string instance.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;class _InputIterator&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::append (_InputIterator __first, _InputIterator __last) [inline]</h3>
<p>Append a range of characters.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> Iterator referencing the first character to append.
<br/>
<i>__last</i> Iterator marking the end of the range.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>Appends characters in the range [__first,__last) to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::append (const _CharT * __s) [inline]</h3>
<p>Append a C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The C string to append.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::append (const _CharT * __s, size_type __n)</h3>
<p>Append a C substring.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The C string to append.
<br/>
<i>__n</i> The number of characters to append.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>References <b>capacity()</b>, <b>reserve()</b>, and <b>std::size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::append (const _Tp &amp; __svt) [inline]</h3>
<p>Append a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> The object convertible to string_view to be appended.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::append (const _Tp &amp; __svt, size_type __pos, size_type __n = <b>npos</b><b>)</b> [inline]<b></b></h3>
<p>Append a range of characters from a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> The object convertible to string_view to be appended from.
<br/>
<i>__pos</i> The position in the string_view to append from.
<br/>
<i>__n</i> The number of characters to append from the string_view.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::append (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str)</h3>
<p>Append a string to this string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> The string to append.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>References <b>capacity()</b>, <b>reserve()</b>, <b>size()</b>, and <b>std::size()</b>.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::append()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::append()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::append()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::append()</b>, <b>std::collate&lt; _CharT &gt;::do_transform()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator+=()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator+=()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator+=()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator+=()</b>, <b>std::operator&gt;&gt;()</b>, and <b>resize()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::append (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos, size_type __n = <b>npos</b><b>)</b></h3>
<p>Append a substring.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> The string to append.
<br/>
<i>__pos</i> Index of the first character of str to append.
<br/>
<i>__n</i> The number of characters to append.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> if <i>__pos</i> is not a valid index.</p>
<p>This function appends <i>__n</i> characters from <i>__str</i> starting at <i>__pos</i> to this string. If <i>__n</i> is is larger than the number of available characters in <i>__str</i>, the remainder of <i>__str</i> is appended.</p>
<p>References <b>capacity()</b>, <b>reserve()</b>, and <b>std::size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::append (<b>initializer_list</b>&lt; _CharT &gt; __l) [inline]</h3>
<p>Append an initializer_list of characters.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> The initializer_list of characters to append.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::append (size_type __n, _CharT __c)</h3>
<p>Append multiple characters.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The number of characters to append.
<br/>
<i>__c</i> The character to use.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>Appends __n copies of __c to this string.</p>
<p>References <b>capacity()</b>, <b>reserve()</b>, and <b>std::size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;class _InputIterator&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::assign (_InputIterator __first, _InputIterator __last) [inline]</h3>
<p>Set value to a range of characters.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> Iterator referencing the first character to append.
<br/>
<i>__last</i> Iterator marking the end of the range.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>Sets value of string to characters in the range [__first,__last).</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::assign (basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp;&amp; __str) [inline], [noexcept]</h3>
<p>Set value to contents of another string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> Source string to use.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>This function sets this string to the exact contents of <i>__str</i>. <i>__str</i> is a valid, but unspecified string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::assign (const _CharT * __s) [inline]</h3>
<p>Set value to contents of a C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The C string to use.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>This function sets the value of this string to the value of <i>__s</i>. The data is copied, so there is no dependence on <i>__s</i> once the function returns.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::assign (const _CharT * __s, size_type __n)</h3>
<p>Set value to a C substring.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The C string to use.
<br/>
<i>__n</i> Number of characters to use.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>This function sets the value of this string to the first <i>__n</i> characters of <i>__s</i>. If <i>__n</i> is is larger than the number of available characters in <i>__s</i>, the remainder of <i>__s</i> is used.</p>
<p>References <b>std::size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::assign (const _Tp &amp; __svt) [inline]</h3>
<p>Set value from a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> The source object convertible to string_view.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::assign (const _Tp &amp; __svt, size_type __pos, size_type __n = <b>npos</b><b>)</b> [inline]<b></b></h3>
<p>Set value from a range of characters in a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> The source object convertible to string_view.
<br/>
<i>__pos</i> The position in the string_view to assign from.
<br/>
<i>__n</i> The number of characters to assign.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::assign (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str)</h3>
<p>Set value to contents of another string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> Source string to use.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>References <b>get_allocator()</b>.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::assign()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::assign()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::assign()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::assign()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::assign()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator=()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator=()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator=()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator=()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator=()</b>, <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>, <b>std::basic_stringbuf&lt; char &gt;::str()</b>, and <b>std::basic_stringbuf&lt; char &gt;::str()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::assign (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos, size_type __n = <b>npos</b><b>)</b> [inline]<b></b></h3>
<p>Set value to a substring of a string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> The string to use.
<br/>
<i>__pos</i> Index of the first character of str.
<br/>
<i>__n</i> Number of characters to use.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> if <i>pos</i> is not a valid index.</p>
<p>This function sets this string to the substring of <i>__str</i> consisting of <i>__n</i> characters at <i>__pos</i>. If <i>__n</i> is is larger than the number of available characters in <i>__str</i>, the remainder of <i>__str</i> is used.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::assign (<b>initializer_list</b>&lt; _CharT &gt; __l) [inline]</h3>
<p>Set value to an initializer_list of characters.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> The initializer_list of characters to assign.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::assign (size_type __n, _CharT __c) [inline]</h3>
<p>Set value to multiple characters.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> Length of the resulting string.
<br/>
<i>__c</i> The character to use.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p>This function sets the value of this string to <i>__n</i> copies of character <i>__c</i>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; reference <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::at (size_type __n) [inline]</h3>
<p>Provides access to the data contained in the string.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The index of the character to access.</p>
<p><b>Returns</b></p>
<p>Read/write reference to the character.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>n</i> is an invalid index.</p>
<p>This function provides for safer data access. The parameter is first checked that it is in the range of the string. The function throws out_of_range if the check fails. Success results in unsharing the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; const_reference <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::at (size_type __n) const [inline]</h3>
<p>Provides access to the data contained in the string.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The index of the character to access.</p>
<p><b>Returns</b></p>
<p>Read-only (const) reference to the character.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>n</i> is an invalid index.</p>
<p>This function provides for safer data access. The parameter is first checked that it is in the range of the string. The function throws out_of_range if the check fails.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; reference <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::back () [inline]</h3>
<p>Returns a read/write reference to the data at the last element of the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; const_reference <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::back () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reference to the data at the last element of the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; iterator <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::begin () [inline]</h3>
<p>Returns a read/write iterator that points to the first character in the string. Unshares the string.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::crend()</b>, <b>std::regex_match()</b>, <b>std::regex_match()</b>, <b>std::regex_replace()</b>, <b>std::regex_replace()</b>, <b>std::regex_search()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::rend()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::rend()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; const_iterator <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::begin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the first character in the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; const _CharT * <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::c_str () const [inline], [noexcept]</h3>
<p>Return const pointer to null-terminated contents. This is a handle to internal data. Do not modify or dire things may happen.</p>
<p>Referenced by <b>std::collate&lt; _CharT &gt;::do_compare()</b>, <b>std::money_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::collate&lt; _CharT &gt;::do_transform()</b>, <b>std::basic_filebuf&lt; char_type, traits_type &gt;::open()</b>, and <b>std::regex_replace()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::capacity () const [inline], [noexcept]</h3>
<p>Returns the total number of characters that the string can hold before needing to allocate more memory.</p>
<p>Referenced by <b>append()</b>, <b>append()</b>, <b>append()</b>, <b>append()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::push_back()</b>, <b>reserve()</b>, and <b>reserve()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; const_iterator <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::cbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the first character in the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; const_iterator <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::cend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points one past the last character in the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; void <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::clear () [inline], [noexcept]</h3>
<p>Erases the string, making it empty.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; int <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::compare (const _CharT * __s) const [noexcept]</h3>
<p>Compare to a C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string to compare against.</p>
<p><b>Returns</b></p>
<p>Integer &lt; 0, 0, or &gt; 0.</p>
<p>Returns an integer &lt; 0 if this string is ordered before <i>__s</i>, 0 if their values are equivalent, or &gt; 0 if this string is ordered after <i>__s</i>. Determines the effective length rlen of the strings to compare as the smallest of size() and the length of a string constructed from <i>__s</i>. The function then compares the two strings by calling traits::compare(data(),s,rlen). If the result of the comparison is nonzero returns it, otherwise the shorter one is ordered first.</p>
<p>References <b>std::min()</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, int &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::compare (const _Tp &amp; __svt) const [inline], [noexcept]</h3>
<p>Compare to a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> An object convertible to string_view to compare against.</p>
<p><b>Returns</b></p>
<p>Integer &lt; 0, 0, or &gt; 0.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; int <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::compare (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str) const [inline]</h3>
<p>Compare to a string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String to compare against.</p>
<p><b>Returns</b></p>
<p>Integer &lt; 0, 0, or &gt; 0.</p>
<p>Returns an integer &lt; 0 if this string is ordered before <i>__str</i>, 0 if their values are equivalent, or &gt; 0 if this string is ordered after <i>__str</i>. Determines the effective length rlen of the strings to compare as the smallest of size() and str.size(). The function then compares the two strings by calling traits::compare(data(), str.data(),rlen). If the result of the comparison is nonzero returns it, otherwise the shorter one is ordered first.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, int &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::compare (size_type __pos, size_type __n, const _Tp &amp; __svt) const [inline], [noexcept]</h3>
<p>Compare to a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> A position in the string to start comparing from.
<br/>
<i>__n</i> The number of characters to compare.
<br/>
<i>__svt</i> An object convertible to string_view to compare against.</p>
<p><b>Returns</b></p>
<p>Integer &lt; 0, 0, or &gt; 0.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; int <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::compare (size_type __pos, size_type __n, const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str) const</h3>
<p>Compare substring to a string.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index of first character of substring.
<br/>
<i>__n</i> Number of characters in substring.
<br/>
<i>__str</i> String to compare against.</p>
<p><b>Returns</b></p>
<p>Integer &lt; 0, 0, or &gt; 0.</p>
<p>Form the substring of this string from the <i>__n</i> characters starting at <i>__pos</i>. Returns an integer &lt; 0 if the substring is ordered before <i>__str</i>, 0 if their values are equivalent, or &gt; 0 if the substring is ordered after <i>__str</i>. Determines the effective length rlen of the strings to compare as the smallest of the length of the substring and <i>__str.size()</i>. The function then compares the two strings by calling traits::compare(substring.data(),str.data(),rlen). If the result of the comparison is nonzero returns it, otherwise the shorter one is ordered first.</p>
<p>References <b>data()</b>, <b>std::min()</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; int <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::compare (size_type __pos, size_type __n1, const _CharT * __s) const</h3>
<p>Compare substring to a C string.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index of first character of substring.
<br/>
<i>__n1</i> Number of characters in substring.
<br/>
<i>__s</i> C string to compare against.</p>
<p><b>Returns</b></p>
<p>Integer &lt; 0, 0, or &gt; 0.</p>
<p>Form the substring of this string from the <i>__n1</i> characters starting at <i>pos</i>. Returns an integer &lt; 0 if the substring is ordered before <i>__s</i>, 0 if their values are equivalent, or &gt; 0 if the substring is ordered after <i>__s</i>. Determines the effective length rlen of the strings to compare as the smallest of the length of the substring and the length of a string constructed from <i>__s</i>. The function then compares the two string by calling traits::compare(substring.data(),__s,rlen). If the result of the comparison is nonzero returns it, otherwise the shorter one is ordered first.</p>
<p>References <b>std::min()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; int <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::compare (size_type __pos, size_type __n1, const _CharT * __s, size_type __n2) const</h3>
<p>Compare substring against a character array.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index of first character of substring.
<br/>
<i>__n1</i> Number of characters in substring.
<br/>
<i>__s</i> character array to compare against.
<br/>
<i>__n2</i> Number of characters of s.</p>
<p><b>Returns</b></p>
<p>Integer &lt; 0, 0, or &gt; 0.</p>
<p>Form the substring of this string from the <i>__n1</i> characters starting at <i>__pos</i>. Form a string from the first <i>__n2</i> characters of <i>__s</i>. Returns an integer &lt; 0 if this substring is ordered before the string from <i>__s</i>, 0 if their values are equivalent, or &gt; 0 if this substring is ordered after the string from <i>__s</i>. Determines the effective length rlen of the strings to compare as the smallest of the length of the substring and <i>__n2</i>. The function then compares the two strings by calling traits::compare(substring.data(),s,rlen). If the result of the comparison is nonzero returns it, otherwise the shorter one is ordered first.</p>

<p>NB: s must have at least n2 characters, '\0' has no special meaning.</p>
<p>References <b>std::min()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, int &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::compare (size_type __pos1, size_type __n1, const _Tp &amp; __svt, size_type __pos2, size_type __n2 = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b></b></h3>
<p>Compare to a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__pos1</i> A position in the string to start comparing from.
<br/>
<i>__n1</i> The number of characters to compare.
<br/>
<i>__svt</i> An object convertible to string_view to compare against.
<br/>
<i>__pos2</i> A position in the string_view to start comparing from.
<br/>
<i>__n2</i> The number of characters to compare.</p>
<p><b>Returns</b></p>
<p>Integer &lt; 0, 0, or &gt; 0.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; int <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::compare (size_type __pos1, size_type __n1, const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos2, size_type __n2 = <b>npos</b><b>) const</b></h3>
<p>Compare substring to a substring.</p>
<p><b>Parameters</b></p>
<p><i>__pos1</i> Index of first character of substring.
<br/>
<i>__n1</i> Number of characters in substring.
<br/>
<i>__str</i> String to compare against.
<br/>
<i>__pos2</i> Index of first character of substring of str.
<br/>
<i>__n2</i> Number of characters in substring of str.</p>
<p><b>Returns</b></p>
<p>Integer &lt; 0, 0, or &gt; 0.</p>
<p>Form the substring of this string from the <i>__n1</i> characters starting at <i>__pos1</i>. Form the substring of <i>__str</i> from the <i>__n2</i> characters starting at <i>__pos2</i>. Returns an integer &lt; 0 if this substring is ordered before the substring of <i>__str</i>, 0 if their values are equivalent, or &gt; 0 if this substring is ordered after the substring of <i>__str</i>. Determines the effective length rlen of the strings to compare as the smallest of the lengths of the substrings. The function then compares the two strings by calling traits::compare(substring.data(),str.substr(pos2,n2).data(),rlen). If the result of the comparison is nonzero returns it, otherwise the shorter one is ordered first.</p>
<p>References <b>data()</b>, and <b>std::min()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt;::size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::copy (_CharT * __s, size_type __n, size_type __pos = 0) const</h3>
<p>Copy substring into C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string to copy value into.
<br/>
<i>__n</i> Number of characters to copy.
<br/>
<i>__pos</i> Index of first character to copy.</p>
<p><b>Returns</b></p>
<p>Number of characters actually copied</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If __pos &gt; size().</p>
<p>Copies up to <i>__n</i> characters starting at <i>__pos</i> into the C string <i>__s</i>. If <i>__pos</i> is greater than size(), out_of_range is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; const_reverse_iterator <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::crbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to the last character in the string. Iteration is done in reverse element order.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; const_reverse_iterator <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::crend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to one before the first character in the string. Iteration is done in reverse element order.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; const _CharT * <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::data () const [inline], [noexcept]</h3>
<p>Return const pointer to contents. This is a pointer to internal data. It is undefined to modify the contents through the returned pointer. To get a pointer that allows modifying the contents use &amp;str[0] instead, (or in C++17 the non-const str.data() overload).</p>
<p>Referenced by <b>std::basic_regex&lt; char &gt;::assign()</b>, <b>compare()</b>, <b>compare()</b>, <b>std::collate&lt; _CharT &gt;::do_compare()</b>, <b>std::collate&lt; _CharT &gt;::do_transform()</b>, <b>find()</b>, <b>std::match_results&lt; const char * &gt;::format()</b>, <b>std::wstring_convert&lt; _Codecvt, _Elem, _Wide_alloc, _Byte_alloc &gt;::from_bytes()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator __sv_type()</b>, <b>std::basic_stringbuf&lt; char &gt;::str()</b>, <b>std::wstring_convert&lt; _Codecvt, _Elem, _Wide_alloc, _Byte_alloc &gt;::to_bytes()</b>, and <b>std::regex_traits&lt; _CharT &gt;::transform()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; _CharT * <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::data () [inline], [noexcept]</h3>
<p>Return non-const pointer to contents. This is a pointer to the character sequence held by the string. Modifying the characters in the sequence is allowed.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; bool <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::empty () const [inline], [nodiscard], [noexcept]</h3>
<p>Returns true if the string is empty. Equivalent to *this == &quot;&quot;.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::back()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::back()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::front()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::front()</b>, <b>std::operator&lt;&lt;()</b>, <b>std::tr2::operator&gt;&gt;()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::pop_back()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; iterator <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::end () [inline]</h3>
<p>Returns a read/write iterator that points one past the last character in the string. Unshares the string.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::crbegin()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::rbegin()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::rbegin()</b>, <b>std::regex_match()</b>, <b>std::regex_match()</b>, <b>std::regex_replace()</b>, <b>std::regex_replace()</b>, and <b>std::regex_search()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; const_iterator <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::end () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points one past the last character in the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt;::iterator <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::erase (iterator __first, iterator __last)</h3>
<p>Remove a range of characters.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> Iterator referencing the first character to remove.
<br/>
<i>__last</i> Iterator referencing the end of the range.</p>
<p><b>Returns</b></p>
<p>Iterator referencing location of first after removal.</p>
<p>Removes the characters in the range [first,last) from this string. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; iterator <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::erase (iterator __position) [inline]</h3>
<p>Remove one character.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> Iterator referencing the character to remove.</p>
<p><b>Returns</b></p>
<p>iterator referencing same location after removal.</p>
<p>Removes the character at <i>__position</i> from this string. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::erase (size_type __pos = 0, size_type __n = <b>npos</b><b>)</b> [inline]<b></b></h3>
<p>Remove characters.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index of first character to remove (default 0).
<br/>
<i>__n</i> Number of characters to remove (default remainder).</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>pos</i> is beyond the end of this string.</p>
<p>Removes <i>__n</i> characters from this string starting at <i>__pos</i>. The length of the string is reduced by <i>__n</i>. If there are &lt; <i>__n</i> characters to remove, the remainder of the string is truncated. If <i>__p</i> is beyond end of string, out_of_range is thrown. The value of the string doesn't change if an error is thrown.</p>
<p>Referenced by <b>std::getline()</b>, <b>std::operator&gt;&gt;()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::pop_back()</b>, and <b>resize()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt;::size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find (_CharT __c, size_type __pos = 0) const [noexcept]</h3>
<p>Find position of a character.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> Character to locate.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for <i>__c</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>References <b>npos</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt;::size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find (const _CharT * __s, size_type __pos, size_type __n) const [noexcept]</h3>
<p>Find position of a C substring.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string to locate.
<br/>
<i>__pos</i> Index of character to search from.
<br/>
<i>__n</i> Number of characters from <i>s</i> to search for.</p>
<p><b>Returns</b></p>
<p>Index of start of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for the first <i>__n</i> characters in <i>__s</i> within this string. If found, returns the index where it begins. If not found, returns npos.</p>
<p>References <b>data()</b>, <b>npos</b>, and <b>size()</b>.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_first_of()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find (const _CharT * __s, size_type __pos = 0) const [inline], [noexcept]</h3>
<p>Find position of a C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string to locate.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of start of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for the value of <i>__s</i> within this string. If found, returns the index where it begins. If not found, returns npos.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find (const _Tp &amp; __svt, size_type __pos = 0) const [inline], [noexcept]</h3>
<p>Find position of a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> The object convertible to string_view to locate.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of start of first occurrence.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos = 0) const [inline], [noexcept]</h3>
<p>Find position of a string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String to locate.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of start of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for value of <i>__str</i> within this string. If found, returns the index where it begins. If not found, returns npos.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt;::size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_first_not_of (_CharT __c, size_type __pos = 0) const [noexcept]</h3>
<p>Find position of a different character.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> Character to avoid.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for a character other than <i>__c</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>References <b>npos</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt;::size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_first_not_of (const _CharT * __s, size_type __pos, size_type __n) const [noexcept]</h3>
<p>Find position of a character not in C substring.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string containing characters to avoid.
<br/>
<i>__pos</i> Index of character to search from.
<br/>
<i>__n</i> Number of characters from __s to consider.</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for a character not contained in the first <i>__n</i> characters of <i>__s</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>References <b>npos</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_first_not_of (const _CharT * __s, size_type __pos = 0) const [inline], [noexcept]</h3>
<p>Find position of a character not in C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string containing characters to avoid.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for a character not contained in <i>__s</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_first_not_of (const _Tp &amp; __svt, size_type __pos = 0) const [inline], [noexcept]</h3>
<p>Find position of a character not in a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> An object convertible to string_view containing characters to avoid.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_first_not_of (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos = 0) const [inline], [noexcept]</h3>
<p>Find position of a character not in string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String containing characters to avoid.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for a character not contained in <i>__str</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_first_not_of()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_first_not_of()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_first_not_of()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_first_of (_CharT __c, size_type __pos = 0) const [inline], [noexcept]</h3>
<p>Find position of a character.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> Character to locate.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for the character <i>__c</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>

<p>Note: equivalent to find(__c, __pos).</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt;::size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_first_of (const _CharT * __s, size_type __pos, size_type __n) const [noexcept]</h3>
<p>Find position of a character of C substring.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> String containing characters to locate.
<br/>
<i>__pos</i> Index of character to search from.
<br/>
<i>__n</i> Number of characters from s to search for.</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for one of the first <i>__n</i> characters of <i>__s</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>References <b>npos</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_first_of (const _CharT * __s, size_type __pos = 0) const [inline], [noexcept]</h3>
<p>Find position of a character of C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> String containing characters to locate.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for one of the characters of <i>__s</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_first_of (const _Tp &amp; __svt, size_type __pos = 0) const [inline], [noexcept]</h3>
<p>Find position of a character of a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> An object convertible to string_view containing characters to locate.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_first_of (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos = 0) const [inline], [noexcept]</h3>
<p>Find position of a character of string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String containing characters to locate.
<br/>
<i>__pos</i> Index of character to search from (default 0).</p>
<p><b>Returns</b></p>
<p>Index of first occurrence.</p>
<p>Starting from <i>__pos</i>, searches forward for one of the characters of <i>__str</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_first_of()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_first_of()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_first_of()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt;::size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_last_not_of (_CharT __c, size_type __pos = <b>npos</b><b>) const</b> [noexcept]<b></b></h3>
<p>Find last position of a different character.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> Character to avoid.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for a character other than <i>__c</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>References <b>npos</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt;::size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_last_not_of (const _CharT * __s, size_type __pos, size_type __n) const [noexcept]</h3>
<p>Find last position of a character not in C substring.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string containing characters to avoid.
<br/>
<i>__pos</i> Index of character to search back from.
<br/>
<i>__n</i> Number of characters from s to consider.</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for a character not contained in the first <i>__n</i> characters of <i>__s</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>References <b>npos</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_last_not_of (const _CharT * __s, size_type __pos = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b></b></h3>
<p>Find last position of a character not in C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string containing characters to avoid.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for a character not contained in <i>__s</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_last_not_of (const _Tp &amp; __svt, size_type __pos = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b></b></h3>
<p>Find last position of a character not in a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> An object convertible to string_view containing characters to avoid.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_last_not_of (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b></b></h3>
<p>Find last position of a character not in string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String containing characters to avoid.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for a character not contained in <i>__str</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_last_not_of()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_last_not_of()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_last_not_of()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_last_of (_CharT __c, size_type __pos = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b></b></h3>
<p>Find last position of a character.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> Character to locate.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for <i>__c</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>

<p>Note: equivalent to rfind(__c, __pos).</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt;::size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_last_of (const _CharT * __s, size_type __pos, size_type __n) const [noexcept]</h3>
<p>Find last position of a character of C substring.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string containing characters to locate.
<br/>
<i>__pos</i> Index of character to search back from.
<br/>
<i>__n</i> Number of characters from s to search for.</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for one of the first <i>__n</i> characters of <i>__s</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>References <b>npos</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_last_of (const _CharT * __s, size_type __pos = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b></b></h3>
<p>Find last position of a character of C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string containing characters to locate.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for one of the characters of <i>__s</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_last_of (const _Tp &amp; __svt, size_type __pos = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b></b></h3>
<p>Find last position of a character of string.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> An object convertible to string_view containing characters to locate.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::find_last_of (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b></b></h3>
<p>Find last position of a character of string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String containing characters to locate.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for one of the characters of <i>__str</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_last_of()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_last_of()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_last_of()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; reference <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::front () [inline]</h3>
<p>Returns a read/write reference to the data at the first element of the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; const_reference <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::front () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reference to the data at the first element of the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; allocator_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::get_allocator () const [inline], [noexcept]</h3>
<p>Return copy of allocator used to construct this string.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::basic_string()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::~basic_string()</b>, <b>assign()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::clear()</b>, <b>std::operator+()</b>, <b>std::operator+()</b>, <b>reserve()</b>, <b>reserve()</b>, and <b>swap()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; iterator <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::insert (iterator __p, _CharT __c) [inline]</h3>
<p>Insert one character.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> Iterator referencing position in string to insert at.
<br/>
<i>__c</i> The character to insert.</p>
<p><b>Returns</b></p>
<p>Iterator referencing newly inserted char.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Inserts character <i>__c</i> at position referenced by <i>__p</i>. If adding character causes the length to exceed max_size(), length_error is thrown. If <i>__p</i> is beyond end of string, out_of_range is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;class _InputIterator&gt; void <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::insert (iterator __p, _InputIterator __beg, _InputIterator __end) [inline]</h3>
<p>Insert a range of characters.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> Iterator referencing location in string to insert at.
<br/>
<i>__beg</i> Start of range.
<br/>
<i>__end</i> End of range.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Inserts characters in range [__beg,__end). If adding characters causes the length to exceed max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; void <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::insert (iterator __p, <b>initializer_list</b>&lt; _CharT &gt; __l) [inline]</h3>
<p>Insert an initializer_list of characters.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> Iterator referencing location in string to insert at.
<br/>
<i>__l</i> The initializer_list of characters to insert.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; void <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::insert (iterator __p, size_type __n, _CharT __c) [inline]</h3>
<p>Insert multiple characters.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> Iterator referencing location in string to insert at.
<br/>
<i>__n</i> Number of characters to insert
<br/>
<i>__c</i> The character to insert.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Inserts <i>__n</i> copies of character <i>__c</i> starting at the position referenced by iterator <i>__p</i>. If adding characters causes the length to exceed max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::insert()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::insert()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::insert()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::insert()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::insert()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::insert (size_type __pos, const _CharT * __s) [inline]</h3>
<p>Insert a C string.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Position in string to insert at.
<br/>
<i>__s</i> The C string to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().
<br/>
<i>std::out_of_range</i> If <i>pos</i> is beyond the end of this string.</p>
<p>Inserts the first <i>n</i> characters of <i>__s</i> starting at <i>__pos</i>. If adding characters causes the length to exceed max_size(), length_error is thrown. If <i>__pos</i> is beyond end(), out_of_range is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::insert (size_type __pos, const _CharT * __s, size_type __n)</h3>
<p>Insert a C substring.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Position in string to insert at.
<br/>
<i>__s</i> The C string to insert.
<br/>
<i>__n</i> The number of characters to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().
<br/>
<i>std::out_of_range</i> If <i>__pos</i> is beyond the end of this string.</p>
<p>Inserts the first <i>__n</i> characters of <i>__s</i> starting at <i>__pos</i>. If adding characters causes the length to exceed max_size(), length_error is thrown. If <i>__pos</i> is beyond end(), out_of_range is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::insert (size_type __pos, const _Tp &amp; __svt) [inline]</h3>
<p>Insert a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Position in string to insert at.
<br/>
<i>__svt</i> The object convertible to string_view to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::insert (size_type __pos, size_type __n, _CharT __c) [inline]</h3>
<p>Insert multiple characters.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index in string to insert at.
<br/>
<i>__n</i> Number of characters to insert
<br/>
<i>__c</i> The character to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().
<br/>
<i>std::out_of_range</i> If <i>__pos</i> is beyond the end of this string.</p>
<p>Inserts <i>__n</i> copies of character <i>__c</i> starting at index <i>__pos</i>. If adding characters causes the length to exceed max_size(), length_error is thrown. If <i>__pos</i> &gt; length(), out_of_range is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::insert (size_type __pos1, const _Tp &amp; __svt, size_type __pos2, size_type __n = <b>npos</b><b>)</b> [inline]<b></b></h3>
<p>Insert a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__pos1</i> Position in string to insert at.
<br/>
<i>__svt</i> The object convertible to string_view to insert from.
<br/>
<i>__pos2</i> Position in string_view to insert from.
<br/>
<i>__n</i> The number of characters to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::insert (size_type __pos1, const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str) [inline]</h3>
<p>Insert value of a string.</p>
<p><b>Parameters</b></p>
<p><i>__pos1</i> Position in string to insert at.
<br/>
<i>__str</i> The string to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Inserts value of <i>__str</i> starting at <i>__pos1</i>. If adding characters causes the length to exceed max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::insert (size_type __pos1, const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos2, size_type __n = <b>npos</b><b>)</b> [inline]<b></b></h3>
<p>Insert a substring.</p>
<p><b>Parameters</b></p>
<p><i>__pos1</i> Position in string to insert at.
<br/>
<i>__str</i> The string to insert.
<br/>
<i>__pos2</i> Start of characters in str to insert.
<br/>
<i>__n</i> Number of characters to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().
<br/>
<i>std::out_of_range</i> If <i>pos1</i> &gt; size() or <i>__pos2</i> &gt; <i>str.size()</i>.</p>
<p>Starting at <i>pos1</i>, insert <i>__n</i> character of <i>__str</i> beginning with <i>__pos2</i>. If adding characters causes the length to exceed max_size(), length_error is thrown. If <i>__pos1</i> is beyond the end of this string or <i>__pos2</i> is beyond the end of <i>__str</i>, out_of_range is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::length () const [inline], [noexcept]</h3>
<p>Returns the number of characters in the string, not including any null-termination.</p>
<p>Referenced by <b>std::collate&lt; _CharT &gt;::do_compare()</b>, <b>std::collate&lt; _CharT &gt;::do_transform()</b>, <b>std::regex_replace()</b>, and <b>reserve()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::max_size () const [inline], [noexcept]</h3>
<p>Returns the size() of the largest possible string.</p>
<p>Referenced by <b>std::getline()</b>, and <b>std::operator&gt;&gt;()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::operator __sv_type () const [inline], [noexcept]</h3>
<p>Convert to a string_view.</p>
<p><b>Returns</b></p>
<p>A string_view.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::operator+= (_CharT __c) [inline]</h3>
<p>Append a character.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> The character to append.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::operator+= (const _CharT * __s) [inline]</h3>
<p>Append a C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The C string to append.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::operator+= (const _Tp &amp; __svt) [inline]</h3>
<p>Append a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> The object convertible to string_view to be appended.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::operator+= (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str) [inline]</h3>
<p>Append a string to this string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> The string to append.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::operator+= (<b>initializer_list</b>&lt; _CharT &gt; __l) [inline]</h3>
<p>Append an initializer_list of characters.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> The initializer_list of characters to be appended.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::operator= (_CharT __c) [inline]</h3>
<p>Set value to string of length 1.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> Source character.</p>
<p>Assigning to a character makes this string length 1 and (*this)[0] == <i>c</i>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::operator= (basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp;&amp; __str) [inline], [noexcept]</h3>
<p>Move assign the value of <i>str</i> to this string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> Source string.</p>
<p>The contents of <i>str</i> are moved into this string (without copying). <i>str</i> is a valid, but unspecified string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::operator= (const _CharT * __s) [inline]</h3>
<p>Copy contents of <i>s</i> into this string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> Source null-terminated string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::operator= (const _Tp &amp; __svt) [inline]</h3>
<p>Set value to string constructed from a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> An object convertible to string_view.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::operator= (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str) [inline]</h3>
<p>Assign the value of <i>str</i> to this string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> Source string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::operator= (<b>initializer_list</b>&lt; _CharT &gt; __l) [inline]</h3>
<p>Set value to string constructed from initializer list.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> std::initializer_list.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; reference <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::operator[] (size_type __pos) [inline]</h3>
<p>Subscript access to the data contained in the string.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> The index of the character to access.</p>
<p><b>Returns</b></p>
<p>Read/write reference to the character.</p>
<p>This operator allows for easy, array-style, data access. Note that data access with this operator is unchecked and out_of_range lookups are not defined. (For checked lookups see at().) Unshares the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; const_reference <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::operator[] (size_type __pos) const [inline], [noexcept]</h3>
<p>Subscript access to the data contained in the string.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> The index of the character to access.</p>
<p><b>Returns</b></p>
<p>Read-only (constant) reference to the character.</p>
<p>This operator allows for easy, array-style, data access. Note that data access with this operator is unchecked and out_of_range lookups are not defined. (For checked lookups see at().)</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::back()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::back()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::front()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::front()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; void <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::pop_back () [inline]</h3>
<p>Remove the last character. The string must be non-empty.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; void <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::push_back (_CharT __c) [inline]</h3>
<p>Append a single character.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> Character to append.</p>
<p>Referenced by <b>std::collate&lt; _CharT &gt;::do_transform()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator+=()</b>, <b>std::operator&lt;&lt;()</b>, <b>std::tr2::operator&gt;&gt;()</b>, and <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; reverse_iterator <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::rbegin () [inline]</h3>
<p>Returns a read/write reverse iterator that points to the last character in the string. Iteration is done in reverse element order. Unshares the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; const_reverse_iterator <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::rbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to the last character in the string. Iteration is done in reverse element order.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; reverse_iterator <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::rend () [inline]</h3>
<p>Returns a read/write reverse iterator that points to one before the first character in the string. Iteration is done in reverse element order. Unshares the string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; const_reverse_iterator <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::rend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to one before the first character in the string. Iteration is done in reverse element order.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (const_iterator __i1, const_iterator __i2, const _Tp &amp; __svt) [inline]</h3>
<p>Replace range of characters with string_view.</p>
<p><b>Parameters</b></p>
<p><i>__i1</i> An iterator referencing the start position to replace at.
<br/>
<i>__i2</i> An iterator referencing the end position for the replace.
<br/>
<i>__svt</i> The object convertible to string_view to insert from.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;class _InputIterator&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (iterator __i1, iterator __i2, _InputIterator __k1, _InputIterator __k2) [inline]</h3>
<p>Replace range of characters with range.</p>
<p><b>Parameters</b></p>
<p><i>__i1</i> Iterator referencing start of range to replace.
<br/>
<i>__i2</i> Iterator referencing end of range to replace.
<br/>
<i>__k1</i> Iterator referencing start of range to insert.
<br/>
<i>__k2</i> Iterator referencing end of range to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [__i1,__i2). In place, characters in the range [__k1,__k2) are inserted. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (iterator __i1, iterator __i2, const _CharT * __s) [inline]</h3>
<p>Replace range of characters with C string.</p>
<p><b>Parameters</b></p>
<p><i>__i1</i> Iterator referencing start of range to replace.
<br/>
<i>__i2</i> Iterator referencing end of range to replace.
<br/>
<i>__s</i> C string value to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [__i1,__i2). In place, the characters of <i>__s</i> are inserted. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (iterator __i1, iterator __i2, const _CharT * __s, size_type __n) [inline]</h3>
<p>Replace range of characters with C substring.</p>
<p><b>Parameters</b></p>
<p><i>__i1</i> Iterator referencing start of range to replace.
<br/>
<i>__i2</i> Iterator referencing end of range to replace.
<br/>
<i>__s</i> C string value to insert.
<br/>
<i>__n</i> Number of characters from s to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [__i1,__i2). In place, the first <i>__n</i> characters of <i>__s</i> are inserted. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (iterator __i1, iterator __i2, const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str) [inline]</h3>
<p>Replace range of characters with string.</p>
<p><b>Parameters</b></p>
<p><i>__i1</i> Iterator referencing start of range to replace.
<br/>
<i>__i2</i> Iterator referencing end of range to replace.
<br/>
<i>__str</i> String value to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [__i1,__i2). In place, the value of <i>__str</i> is inserted. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (iterator __i1, iterator __i2, <b>initializer_list</b>&lt; _CharT &gt; __l) [inline]</h3>
<p>Replace range of characters with initializer_list.</p>
<p><b>Parameters</b></p>
<p><i>__i1</i> Iterator referencing start of range to replace.
<br/>
<i>__i2</i> Iterator referencing end of range to replace.
<br/>
<i>__l</i> The initializer_list of characters to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [__i1,__i2). In place, characters in the range [__k1,__k2) are inserted. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (iterator __i1, iterator __i2, size_type __n, _CharT __c) [inline]</h3>
<p>Replace range of characters with multiple characters.</p>
<p><b>Parameters</b></p>
<p><i>__i1</i> Iterator referencing start of range to replace.
<br/>
<i>__i2</i> Iterator referencing end of range to replace.
<br/>
<i>__n</i> Number of characters to insert.
<br/>
<i>__c</i> Character to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [__i1,__i2). In place, <i>__n</i> copies of <i>__c</i> are inserted. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (size_type __pos, size_type __n, const _Tp &amp; __svt) [inline]</h3>
<p>Replace range of characters with string_view.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> The position to replace at.
<br/>
<i>__n</i> The number of characters to replace.
<br/>
<i>__svt</i> The object convertible to string_view to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (size_type __pos, size_type __n, const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str) [inline]</h3>
<p>Replace characters with value from another string.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index of first character to replace.
<br/>
<i>__n</i> Number of characters to be replaced.
<br/>
<i>__str</i> String to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>pos</i> is beyond the end of this string.
<br/>
<i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [__pos,__pos+__n) from this string. In place, the value of <i>__str</i> is inserted. If <i>__pos</i> is beyond end of string, out_of_range is thrown. If the length of the result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::append()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::assign()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::insert()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::insert()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::insert()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::replace()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (size_type __pos, size_type __n1, const _CharT * __s) [inline]</h3>
<p>Replace characters with value of a C string.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index of first character to replace.
<br/>
<i>__n1</i> Number of characters to be replaced.
<br/>
<i>__s</i> C string to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>pos</i> &gt; size().
<br/>
<i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [__pos,__pos + __n1) from this string. In place, the characters of <i>__s</i> are inserted. If <i>__pos</i> is beyond end of string, out_of_range is thrown. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (size_type __pos, size_type __n1, const _CharT * __s, size_type __n2)</h3>
<p>Replace characters with value of a C substring.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index of first character to replace.
<br/>
<i>__n1</i> Number of characters to be replaced.
<br/>
<i>__s</i> C string to insert.
<br/>
<i>__n2</i> Number of characters from <i>s</i> to use.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>pos1</i> &gt; size().
<br/>
<i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [__pos,__pos + __n1) from this string. In place, the first <i>__n2</i> characters of <i>__s</i> are inserted, or all of <i>__s</i> if <i>__n2</i> is too large. If <i>__pos</i> is beyond end of string, out_of_range is thrown. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (size_type __pos, size_type __n1, size_type __n2, _CharT __c) [inline]</h3>
<p>Replace characters with multiple characters.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index of first character to replace.
<br/>
<i>__n1</i> Number of characters to be replaced.
<br/>
<i>__n2</i> Number of characters to insert.
<br/>
<i>__c</i> Character to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>__pos</i> &gt; size().
<br/>
<i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [pos,pos + n1) from this string. In place, <i>__n2</i> copies of <i>__c</i> are inserted. If <i>__pos</i> is beyond end of string, out_of_range is thrown. If the length of result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, basic_string &amp; &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (size_type __pos1, size_type __n1, const _Tp &amp; __svt, size_type __pos2, size_type __n2 = <b>npos</b><b>)</b> [inline]<b></b></h3>
<p>Replace range of characters with string_view.</p>
<p><b>Parameters</b></p>
<p><i>__pos1</i> The position to replace at.
<br/>
<i>__n1</i> The number of characters to replace.
<br/>
<i>__svt</i> The object convertible to string_view to insert from.
<br/>
<i>__pos2</i> The position in the string_view to insert from.
<br/>
<i>__n2</i> The number of characters to insert.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string &amp; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::replace (size_type __pos1, size_type __n1, const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos2, size_type __n2 = <b>npos</b><b>)</b> [inline]<b></b></h3>
<p>Replace characters with value from another string.</p>
<p><b>Parameters</b></p>
<p><i>__pos1</i> Index of first character to replace.
<br/>
<i>__n1</i> Number of characters to be replaced.
<br/>
<i>__str</i> String to insert.
<br/>
<i>__pos2</i> Index of first character of str to use.
<br/>
<i>__n2</i> Number of characters from str to use.</p>
<p><b>Returns</b></p>
<p>Reference to this string.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>__pos1</i> &gt; size() or <i>__pos2</i> &gt; __str.size().
<br/>
<i>std::length_error</i> If new length exceeds max_size().</p>
<p>Removes the characters in the range [__pos1,__pos1 + n) from this string. In place, the value of <i>__str</i> is inserted. If <i>__pos</i> is beyond end of string, out_of_range is thrown. If the length of the result exceeds max_size(), length_error is thrown. The value of the string doesn't change if an error is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; void <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::reserve ()</h3>
<p>Equivalent to shrink_to_fit().</p>
<p>References <b>capacity()</b>, <b>get_allocator()</b>, and <b>length()</b>.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::push_back()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::shrink_to_fit()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; void <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::reserve (size_type __res_arg)</h3>
<p>Attempt to preallocate enough memory for specified number of characters.</p>
<p><b>Parameters</b></p>
<p><i>__res_arg</i> Number of characters required.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If <i>__res_arg</i> exceeds max_size().</p>
<p>This function attempts to reserve enough memory for the string to hold the specified number of characters. If the number requested is more than max_size(), length_error is thrown.</p>

<p>The advantage of this function is that if optimal code is a necessity and the user can determine the string length that will be required, the user can reserve the memory in advance, and thus prevent a possible reallocation of memory and copying of string data.</p>
<p>References <b>capacity()</b>, <b>get_allocator()</b>, and <b>std::size()</b>.</p>
<p>Referenced by <b>append()</b>, <b>append()</b>, <b>append()</b>, <b>append()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::num_get&lt; _CharT, _InIter &gt;::do_get()</b>, <b>std::operator&lt;&lt;()</b>, <b>std::tr2::operator&gt;&gt;()</b>, and <b>std::basic_stringbuf&lt; _CharT, _Traits, _Alloc &gt;::overflow()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; void <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::resize (size_type __n) [inline]</h3>
<p>Resizes the string to the specified number of characters.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> Number of characters the string should contain.</p>
<p>This function will resize the string to the specified length. If the new size is smaller than the string's current size the string is truncated, otherwise the string is extended and new characters are default-constructed. For basic types such as char, this means setting them to 0.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; void <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::resize (size_type __n, _CharT __c)</h3>
<p>Resizes the string to the specified number of characters.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> Number of characters the string should contain.
<br/>
<i>__c</i> Character to fill any new elements.</p>
<p>This function will resize the string to the specified number of characters. If the number is smaller than the string's current size the string is truncated, otherwise the string is extended and new elements are set to <i>__c</i>.</p>
<p>References <b>append()</b>, <b>erase()</b>, and <b>size()</b>.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::resize()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt;::size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::rfind (_CharT __c, size_type __pos = <b>npos</b><b>) const</b> [noexcept]<b></b></h3>
<p>Find last position of a character.</p>
<p><b>Parameters</b></p>
<p><i>__c</i> Character to locate.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for <i>__c</i> within this string. If found, returns the index where it was found. If not found, returns npos.</p>
<p>References <b>npos</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string&lt; _CharT, _Traits, _Alloc &gt;::size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::rfind (const _CharT * __s, size_type __pos, size_type __n) const [noexcept]</h3>
<p>Find last position of a C substring.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string to locate.
<br/>
<i>__pos</i> Index of character to search back from.
<br/>
<i>__n</i> Number of characters from s to search for.</p>
<p><b>Returns</b></p>
<p>Index of start of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for the first <i>__n</i> characters in <i>__s</i> within this string. If found, returns the index where it begins. If not found, returns npos.</p>
<p>References <b>std::min()</b>, <b>npos</b>, and <b>size()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::rfind (const _CharT * __s, size_type __pos = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b></b></h3>
<p>Find last position of a C string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> C string to locate.
<br/>
<i>__pos</i> Index of character to start search at (default end).</p>
<p><b>Returns</b></p>
<p>Index of start of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for the value of <i>__s</i> within this string. If found, returns the index where it begins. If not found, returns npos.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; template&lt;typename _Tp&gt; _If_sv&lt; _Tp, size_type &gt; <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::rfind (const _Tp &amp; __svt, size_type __pos = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b></b></h3>
<p>Find last position of a string_view.</p>
<p><b>Parameters</b></p>
<p><i>__svt</i> The object convertible to string_view to locate.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of start of last occurrence.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::rfind (const basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __str, size_type __pos = <b>npos</b><b>) const</b> [inline]<b>, </b> [noexcept]<b></b></h3>
<p>Find last position of a string.</p>
<p><b>Parameters</b></p>
<p><i>__str</i> String to locate.
<br/>
<i>__pos</i> Index of character to search back from (default end).</p>
<p><b>Returns</b></p>
<p>Index of start of last occurrence.</p>
<p>Starting from <i>__pos</i>, searches backward for value of <i>__str</i> within this string. If found, returns the index where it begins. If not found, returns npos.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::find_last_of()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::rfind()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::rfind()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::rfind()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; void <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::shrink_to_fit () [inline], [noexcept]</h3>
<p>A non-binding request to reduce capacity() to size().</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::size () const [inline], [noexcept]</h3>
<p>Returns the number of characters in the string, not including any null-termination.</p>
<p>Referenced by <b>std::tr2::dynamic_bitset&lt; _WordT, _Alloc &gt;::dynamic_bitset()</b>, <b>append()</b>, <b>std::basic_regex&lt; char &gt;::assign()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::assign()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::at()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::at()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::back()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::back()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::cend()</b>, <b>compare()</b>, <b>compare()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::compare()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::compare()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::empty()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::end()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::end()</b>, <b>find()</b>, <b>find()</b>, <b>find_first_not_of()</b>, <b>find_first_not_of()</b>, <b>find_first_of()</b>, <b>find_last_not_of()</b>, <b>find_last_not_of()</b>, <b>find_last_of()</b>, <b>std::match_results&lt; const char * &gt;::format()</b>, <b>std::wstring_convert&lt; _Codecvt, _Elem, _Wide_alloc, _Byte_alloc &gt;::from_bytes()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator __sv_type()</b>, <b>std::operator+()</b>, <b>std::operator+()</b>, <b>std::tr2::operator&gt;&gt;()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator[]()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator[]()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::pop_back()</b>, <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::push_back()</b>, <b>resize()</b>, <b>rfind()</b>, <b>rfind()</b>, <b>std::basic_stringbuf&lt; char &gt;::str()</b>, <b>std::wstring_convert&lt; _Codecvt, _Elem, _Wide_alloc, _Byte_alloc &gt;::to_bytes()</b>, and <b>std::regex_traits&lt; _CharT &gt;::transform()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; basic_string <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::substr (size_type __pos = 0, size_type __n = <b>npos</b><b>) const</b> [inline]<b></b></h3>
<p>Get a substring.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Index of first character (default 0).
<br/>
<i>__n</i> Number of characters in substring (default remainder).</p>
<p><b>Returns</b></p>
<p>The new string.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If __pos &gt; size().</p>
<p>Construct and return a new string using the <i>__n</i> characters starting at <i>__pos</i>. If the string is too short, use the remainder of the characters. If <i>__pos</i> is beyond the end of the string, out_of_range is thrown.</p> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; void <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::swap (basic_string&lt; _CharT, _Traits, _Alloc &gt; &amp; __s) [noexcept]</h3>
<p>Swap contents with another string.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> String to swap with.</p>
<p>Exchanges the contents of this string with that of <i>__s</i> in constant time.</p>
<p>References <b>get_allocator()</b>.</p>
<p>Referenced by <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::assign()</b>, and <b>std::basic_string&lt; char_type, _Traits, _Alloc &gt;::operator=()</b>.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits, typename _Alloc&gt; const size_type <b>std::basic_string</b>&lt; _CharT, _Traits, _Alloc &gt;::npos [static]</h3>
<p>Value returned by various member functions when they fail.</p>
<p>Referenced by <b>basic_string()</b>, <b>std::bitset&lt; _Nb &gt;::bitset()</b>, <b>std::bitset&lt; _Nb &gt;::bitset()</b>, <b>std::tr2::dynamic_bitset&lt; _WordT, _Alloc &gt;::dynamic_bitset()</b>, <b>find()</b>, <b>find()</b>, <b>find_first_not_of()</b>, <b>find_first_not_of()</b>, <b>find_first_of()</b>, <b>find_last_not_of()</b>, <b>find_last_not_of()</b>, <b>find_last_of()</b>, <b>rfind()</b>, and <b>rfind()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
