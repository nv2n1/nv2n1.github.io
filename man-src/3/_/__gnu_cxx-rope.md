---
title: "__gnu_cxx::rope(3)"
name: "__gnu_cxx-rope"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-rope/"
description: "__gnu_cxx::rope< _CharT, _Alloc >"
---

<p>__gnu_cxx::rope&lt; _CharT, _Alloc &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rope&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Rope_RopeConcatenation&lt; _CharT, _Alloc &gt; __C
typedef _Rope_RopeFunction&lt; _CharT, _Alloc &gt; __F
typedef _Rope_RopeLeaf&lt; _CharT, _Alloc &gt; __L
typedef _Rope_RopeSubstring&lt; _CharT, _Alloc &gt; __S
typedef __alloc_traits&lt; _Alloc &gt;::template rebind&lt; __C &gt;::other _CAlloc
typedef __alloc_traits&lt; _Alloc &gt;::template rebind&lt; _CharT &gt;::other _DataAlloc
typedef __alloc_traits&lt; _Alloc &gt;::template rebind&lt; __F &gt;::other _FAlloc
typedef __alloc_traits&lt; _Alloc &gt;::template rebind&lt; __L &gt;::other _LAlloc
typedef __alloc_traits&lt; _Alloc &gt;::template rebind&lt; __S &gt;::other _SAlloc
typedef _Rope_const_iterator&lt; _CharT, _Alloc &gt; const_iterator
typedef const _CharT * const_pointer
typedef _CharT const_reference
typedef std::reverse_iterator&lt; const_iterator &gt; const_reverse_iterator
typedef std::ptrdiff_t difference_type
typedef _Rope_iterator&lt; _CharT, _Alloc &gt; iterator
typedef _Rope_char_ptr_proxy&lt; _CharT, _Alloc &gt; pointer
typedef _Rope_char_ref_proxy&lt; _CharT, _Alloc &gt; reference
typedef std::reverse_iterator&lt; iterator &gt; reverse_iterator
typedef std::size_t size_type
typedef _CharT value_type</code></pre><h3>Public Member Functions</h3><pre><code>rope (_CharT __c, const allocator_type &amp;__a=allocator_type())
rope (char_producer&lt; _CharT &gt; *__fn, size_type __len, bool __delete_fn, const allocator_type &amp;__a=allocator_type())
rope (const _CharT *__s, const _CharT *__e, const allocator_type &amp;__a=allocator_type())
rope (const _CharT *__s, const allocator_type &amp;__a=allocator_type())
rope (const _CharT *__s, size_type __len, const allocator_type &amp;__a=allocator_type())
rope (const allocator_type &amp;__a=allocator_type())
rope (const const_iterator &amp;__s, const const_iterator &amp;__e, const allocator_type &amp;__a=allocator_type())
rope (const iterator &amp;__s, const iterator &amp;__e, const allocator_type &amp;__a=allocator_type())
rope (const rope &amp;__x, const allocator_type &amp;__a=allocator_type())
rope (size_type __n, _CharT __c, const allocator_type &amp;__a=allocator_type())
allocator_type &amp; _M_get_allocator ()
const allocator_type &amp; _M_get_allocator () const
rope &amp; append ()
rope &amp; append (_CharT __c)
rope &amp; append (const _CharT *__c_string)
rope &amp; append (const _CharT *__iter, size_type __n)
rope &amp; append (const _CharT *__s, const _CharT *__e)
rope &amp; append (const rope &amp;__y)
rope &amp; append (const_iterator __s, const_iterator __e)
rope &amp; append (size_type __n, _CharT __c)
void apply_to_pieces (size_type __begin, size_type __end, _Rope_char_consumer&lt; _CharT &gt; &amp;__c) const
_CharT at (size_type __pos) const
_CharT back () const
void balance ()
const_iterator begin ()
const_iterator begin () const
const _CharT * c_str () const
void clear ()
int compare (const rope &amp;__y) const
const_iterator const_begin () const
const_iterator const_end () const
const_reverse_iterator const_rbegin () const
const_reverse_iterator const_rend () const
void copy (_CharT *__buffer) const
size_type copy (size_type __pos, size_type __n, _CharT *__buffer) const
void delete_c_str ()
void dump ()
bool empty () const
const_iterator end ()
const_iterator end () const
iterator erase (const iterator &amp;__p)
iterator erase (const iterator &amp;__p, const iterator &amp;__q)
void erase (size_type __p, size_type __n)
size_type find (_CharT __c, size_type __pos=0) const
size_type find (const _CharT *__s, size_type __pos=0) const
_CharT front () const
allocator_type get_allocator () const
iterator insert (const iterator &amp;__p)
iterator insert (const iterator &amp;__p, _CharT __c)
iterator insert (const iterator &amp;__p, const _CharT *__i, const _CharT *__j)
iterator insert (const iterator &amp;__p, const _CharT *__i, size_type __n)
iterator insert (const iterator &amp;__p, const _CharT *c_string)
iterator insert (const iterator &amp;__p, const const_iterator &amp;__i, const const_iterator &amp;__j)
iterator insert (const iterator &amp;__p, const iterator &amp;__i, const iterator &amp;__j)
iterator insert (const iterator &amp;__p, const rope &amp;__r)
iterator insert (const iterator &amp;__p, size_type __n, _CharT __c)
void insert (size_type __p)
void insert (size_type __p, _CharT __c)
void insert (size_type __p, const _CharT *__c_string)
void insert (size_type __p, const _CharT *__i, const _CharT *__j)
void insert (size_type __p, const _CharT *__i, size_type __n)
void insert (size_type __p, const const_iterator &amp;__i, const const_iterator &amp;__j)
void insert (size_type __p, const iterator &amp;__i, const iterator &amp;__j)
void insert (size_type __p, const rope &amp;__r)
void insert (size_type __p, size_type __n, _CharT __c)
size_type length () const
size_type max_size () const
iterator mutable_begin ()
iterator mutable_end ()
reverse_iterator mutable_rbegin ()
reference mutable_reference_at (size_type __pos)
reverse_iterator mutable_rend ()
rope &amp; operator= (const rope &amp;__x)
_CharT operator[] (size_type __pos) const
void pop_back ()
void pop_front ()
void push_back (_CharT __x)
void push_front (_CharT __x)
const_reverse_iterator rbegin ()
const_reverse_iterator rbegin () const
const_reverse_iterator rend ()
const_reverse_iterator rend () const
void replace (const iterator &amp;__p, _CharT __c)
void replace (const iterator &amp;__p, const _CharT *__c_string)
void replace (const iterator &amp;__p, const _CharT *__i, const _CharT *__j)
void replace (const iterator &amp;__p, const _CharT *__i, size_type __n)
void replace (const iterator &amp;__p, const iterator &amp;__q, _CharT __c)
void replace (const iterator &amp;__p, const iterator &amp;__q, const _CharT *__c_string)
void replace (const iterator &amp;__p, const iterator &amp;__q, const _CharT *__i, const _CharT *__j)
void replace (const iterator &amp;__p, const iterator &amp;__q, const _CharT *__i, size_type __n)
void replace (const iterator &amp;__p, const iterator &amp;__q, const const_iterator &amp;__i, const const_iterator &amp;__j)
void replace (const iterator &amp;__p, const iterator &amp;__q, const iterator &amp;__i, const iterator &amp;__j)
void replace (const iterator &amp;__p, const iterator &amp;__q, const rope &amp;__r)
void replace (const iterator &amp;__p, const rope &amp;__r)
void replace (const iterator &amp;__p, const_iterator __i, const_iterator __j)
void replace (const iterator &amp;__p, iterator __i, iterator __j)
void replace (size_type __p, _CharT __c)
void replace (size_type __p, const _CharT *__c_string)
void replace (size_type __p, const _CharT *__i, const _CharT *__j)
void replace (size_type __p, const _CharT *__i, size_type __i_len)
void replace (size_type __p, const const_iterator &amp;__i, const const_iterator &amp;__j)
void replace (size_type __p, const iterator &amp;__i, const iterator &amp;__j)
void replace (size_type __p, const rope &amp;__r)
void replace (size_type __p, size_type __n, _CharT __c)
void replace (size_type __p, size_type __n, const _CharT *__c_string)
void replace (size_type __p, size_type __n, const _CharT *__i, const _CharT *__j)
void replace (size_type __p, size_type __n, const _CharT *__i, size_type __i_len)
void replace (size_type __p, size_type __n, const const_iterator &amp;__i, const const_iterator &amp;__j)
void replace (size_type __p, size_type __n, const iterator &amp;__i, const iterator &amp;__j)
void replace (size_type __p, size_type __n, const rope &amp;__r)
const _CharT * replace_with_c_str ()
size_type size () const
rope&lt; _CharT, _Alloc &gt; substr (const_iterator __start)
rope substr (const_iterator __start, const_iterator __end) const
rope substr (iterator __start) const
rope substr (iterator __start, iterator __end) const
rope substr (size_type __start, size_type __len=1) const
void swap (rope &amp;__b)</code></pre><h3>Static Public Member Functions</h3><pre><code>static __C * _C_allocate (std::size_t __n)
static void _C_deallocate (__C *__p, std::size_t __n)
static _CharT * _Data_allocate (std::size_t __n)
static void _Data_deallocate (_CharT *__p, std::size_t __n)
static __F * _F_allocate (std::size_t __n)
static void _F_deallocate (__F *__p, std::size_t __n)
static __L * _L_allocate (std::size_t __n)
static void _L_deallocate (__L *__p, std::size_t __n)
static __S * _S_allocate (std::size_t __n)
static void _S_deallocate (__S *__p, std::size_t __n)</code></pre><h3>Public Attributes</h3><p>_RopeRep * _M_tree_ptr</p><h3>Static Public Attributes</h3><p>static const size_type npos</p><h3>Protected Types</h3><pre><code>enum { _S_copy_max }
typedef _Rope_base&lt; _CharT, _Alloc &gt; _Base
typedef _CharT * _Cstrptr
typedef _Rope_RopeConcatenation&lt; _CharT, _Alloc &gt; _RopeConcatenation
typedef _Rope_RopeFunction&lt; _CharT, _Alloc &gt; _RopeFunction
typedef _Rope_RopeLeaf&lt; _CharT, _Alloc &gt; _RopeLeaf
typedef _Rope_RopeRep&lt; _CharT, _Alloc &gt; _RopeRep
typedef _Rope_RopeSubstring&lt; _CharT, _Alloc &gt; _RopeSubstring
typedef _Rope_self_destruct_ptr&lt; _CharT, _Alloc &gt; _Self_destruct_ptr
typedef _Base::allocator_type allocator_type</code></pre><h3>Static Protected Member Functions</h3><pre><code>static size_type _S_allocated_capacity (size_type __n)
static bool _S_apply_to_pieces (_Rope_char_consumer&lt; _CharT &gt; &amp;__c, const _RopeRep *__r, size_type __begin, size_type __end)
static _RopeRep * _S_concat (_RopeRep *__left, _RopeRep *__right)
static _RopeRep * _S_concat_char_iter (_RopeRep *__r, const _CharT *__iter, size_type __slen, allocator_type &amp;__a)
static _RopeRep * _S_destr_concat_char_iter (_RopeRep *__r, const _CharT *__iter, size_type __slen, allocator_type &amp;__a)
static _RopeLeaf * _S_destr_leaf_concat_char_iter (_RopeLeaf *__r, const _CharT *__iter, size_type __slen)
static _CharT _S_fetch (_RopeRep *__r, size_type __pos)
static _CharT * _S_fetch_ptr (_RopeRep *__r, size_type __pos)
static bool _S_is0 (_CharT __c)
static _RopeLeaf * _S_leaf_concat_char_iter (_RopeLeaf *__r, const _CharT *__iter, size_type __slen)
static _RopeConcatenation * _S_new_RopeConcatenation (_RopeRep *__left, _RopeRep *__right, allocator_type &amp;__a)
static _RopeFunction * _S_new_RopeFunction (char_producer&lt; _CharT &gt; *__f, size_type __size, bool __d, allocator_type &amp;__a)
static _RopeLeaf * _S_new_RopeLeaf (_CharT *__s, size_type __size, allocator_type &amp;__a)
static _RopeSubstring * _S_new_RopeSubstring (_Rope_RopeRep&lt; _CharT, _Alloc &gt; *__b, size_type __s, size_type __l, allocator_type &amp;__a)
static void _S_ref (_RopeRep *__t)
static _RopeLeaf * _S_RopeLeaf_from_unowned_char_ptr (const _CharT *__s, size_type __size, allocator_type &amp;__a)
static size_type _S_rounded_up_size (size_type __n)
static _RopeRep * _S_substring (_RopeRep *__base, size_type __start, size_type __endp1)
static _RopeRep * _S_tree_concat (_RopeRep *__left, _RopeRep *__right)
static void _S_unref (_RopeRep *__t)
static _RopeRep * replace (_RopeRep *__old, size_type __pos1, size_type __pos2, _RopeRep *__r)</code></pre><h3>Static Protected Attributes</h3><p>static _CharT _S_empty_c_str [1]</p><h3>Friends</h3><pre><code>class _Rope_char_ptr_proxy&lt; _CharT, _Alloc &gt;
class _Rope_char_ref_proxy&lt; _CharT, _Alloc &gt;
class _Rope_const_iterator&lt; _CharT, _Alloc &gt;
class _Rope_iterator&lt; _CharT, _Alloc &gt;
class _Rope_iterator_base&lt; _CharT, _Alloc &gt;
struct _Rope_RopeRep&lt; _CharT, _Alloc &gt;
struct _Rope_RopeSubstring&lt; _CharT, _Alloc &gt;
template&lt;class _CharT2, class _Alloc2&gt; rope&lt; _CharT2, _Alloc2 &gt; operator+ (const rope&lt; _CharT2, _Alloc2 &gt; &amp;__left, _CharT2 __right)
template&lt;class _CharT2, class _Alloc2&gt; rope&lt; _CharT2, _Alloc2 &gt; operator+ (const rope&lt; _CharT2, _Alloc2 &gt; &amp;__left, const _CharT2 *__right)
template&lt;class _CharT2, class _Alloc2&gt; rope&lt; _CharT2, _Alloc2 &gt; operator+ (const rope&lt; _CharT2, _Alloc2 &gt; &amp;__left, const rope&lt; _CharT2, _Alloc2 &gt; &amp;__right)</code></pre><h2>Detailed Description</h2> <h3>template&lt;class _CharT, class _Alloc&gt;</h3>
<p>class __gnu_cxx::rope&lt; _CharT, _Alloc &gt;&quot;This is an SGI extension.</p>

<p><b>Todo</b></p>
<p>Needs documentation! See http://gcc.gnu.org/onlinedocs/libstdc++/manual/documentation_style.html</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
