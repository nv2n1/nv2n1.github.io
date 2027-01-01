---
title: "__gnu_cxx::__detail(3)"
name: "__gnu_cxx-__detail"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-__detail/"
description: "__gnu_cxx::__detail – Implementation details not part of the namespace __gnu_cxx interface."
---

<p>__gnu_cxx::__detail – Implementation details not part of the namespace __gnu_cxx interface.</p>
 <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>class __mini_vector __mini_vector&lt;&gt; is a stripped down version of the full-fledged std::vector&lt;&gt;. class _Bitmap_counter The bitmap counter which acts as the bitmap manipulator, and manages the bit-manipulation functions and the searching and identification functions on the bit-map. class _Ffit_finder The class which acts as a predicate for applying the first-fit memory allocation policy for the bitmap allocator.</p><h3>Enumerations</h3><p>enum { _S_max_rope_depth } enum { bits_per_byte, bits_per_block } enum _Tag { _S_leaf, _S_concat, _S_substringfn, _S_function }</p><h3>Functions</h3><p>void __bit_allocate (std::size_t *__pbmap, std::size_t __pos) throw () Mark a memory address as allocated by re-setting the corresponding bit in the bit-map. void __bit_free (std::size_t *__pbmap, std::size_t __pos) throw () Mark a memory address as free by setting the corresponding bit in the bit-map. template&lt;typename _ForwardIterator, typename _Tp, typename _Compare&gt; _ForwardIterator __lower_bound (_ForwardIterator __first, _ForwardIterator __last, const _Tp &amp;__val, _Compare __comp) template&lt;typename _AddrPair&gt; std::size_t __num_bitmaps (_AddrPair __ap) The number of Bit-maps pointed to by the address pair passed to the function. template&lt;typename _AddrPair&gt; std::size_t __num_blocks (_AddrPair __ap) The number of Blocks pointed to by the address pair passed to the function.</p><h2>Detailed Description</h2>
<p>Implementation details not part of the namespace __gnu_cxx interface.</p> <h2>Function Documentation</h2> <h3>void __gnu_cxx::__detail::__bit_allocate (std::size_t * __pbmap, std::size_t __pos) [inline]</h3>
<p>Mark a memory address as allocated by re-setting the corresponding bit in the bit-map.</p>
<p>Referenced by <b>__gnu_cxx::bitmap_allocator&lt; _Tp1 &gt;::_M_allocate_single_object()</b>.</p> <h3>void __gnu_cxx::__detail::__bit_free (std::size_t * __pbmap, std::size_t __pos) [inline]</h3>
<p>Mark a memory address as free by setting the corresponding bit in the bit-map.</p>
<p>Referenced by <b>__gnu_cxx::bitmap_allocator&lt; _Tp1 &gt;::_M_deallocate_single_object()</b>.</p> <h3>template&lt;typename _AddrPair&gt; std::size_t __gnu_cxx::__detail::__num_bitmaps (_AddrPair __ap) [inline]</h3>
<p>The number of Bit-maps pointed to by the address pair passed to the function.</p>
<p>References <b>__num_blocks()</b>.</p>
<p>Referenced by <b>__gnu_cxx::bitmap_allocator&lt; _Tp1 &gt;::_M_allocate_single_object()</b>, and <b>__gnu_cxx::bitmap_allocator&lt; _Tp1 &gt;::_M_deallocate_single_object()</b>.</p> <h3>template&lt;typename _AddrPair&gt; std::size_t __gnu_cxx::__detail::__num_blocks (_AddrPair __ap) [inline]</h3>
<p>The number of Blocks pointed to by the address pair passed to the function.</p>
<p>Referenced by <b>__num_bitmaps()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
