---
title: "wl_array(3)"
name: "wl_array"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_array/"
description: "wl_array"
---

<p>wl_array</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-util.h&gt;</code></pre><h3>Public Member Functions</h3><pre><code>void wl_array_init (struct wl_array *array)
void wl_array_release (struct wl_array *array)
void * wl_array_add (struct wl_array *array, size_t size)
int wl_array_copy (struct wl_array *array, struct wl_array *source)</code></pre><h3>Data Fields</h3><p>size_t size size_t alloc void * data</p><h3>Related Symbols</h3><pre><code>(Note that these are not member symbols.)
#define wl_array_for_each(pos, array)</code></pre><h2>Detailed Description</h2>
<p>Dynamic array</p>

<p>A <b>wl_array</b> is a dynamic array that can only grow until released. It is intended for relatively small allocations whose size is variable or not known in advance. While construction of a <b>wl_array</b> does not require all elements to be of the same size, <b>wl_array_for_each()</b> does require all elements to have the same type and size.</p> <h2>Member Function Documentation</h2> <h3>void * wl_array_add (struct <b>wl_array</b> * array, size_t size)</h3>
<p>Increases the size of the array by size bytes.</p>

<p><b>Parameters</b></p>
<p><i>array</i> Array whose size is to be increased
<br/>
<i>size</i> Number of bytes to increase the size of the array by</p>
<p><b>Returns</b></p>
<p>A pointer to the beginning of the newly appended space, or NULL when resizing fails.</p> <h3>int wl_array_copy (struct <b>wl_array</b> * array, struct <b>wl_array</b> * source)</h3>
<p>Copies the contents of source to array.</p>

<p><b>Parameters</b></p>
<p><i>array</i> Destination array to copy to
<br/>
<i>source</i> Source array to copy from</p>
<p><b>Returns</b></p>
<p>0 on success, or -1 on failure</p> <h3>void wl_array_init (struct <b>wl_array</b> * array)</h3>
<p>Initializes the array.</p>

<p><b>Parameters</b></p>
<p><i>array</i> Array to initialize</p> <h3>void wl_array_release (struct <b>wl_array</b> * array)</h3>
<p>Releases the array data.</p>

<p><b>Note</b></p>
<p>Leaves the array in an invalid state.</p>
<p><b>Parameters</b></p>
<p><i>array</i> Array whose data is to be released</p> <h2>Friends And Related Symbol Documentation</h2> <h3>#define wl_array_for_each( pos, array) [related]</h3>
<p><b>Value:</b></p>
<pre>        for (pos = (array)-&gt;data;                                       \
             (array)-&gt;size != 0 &amp;&amp;                                      \
             (const char *) pos &lt; ((const char *) (array)-&gt;data + (array)-&gt;size); \
             (pos)++)</pre>

<p>Iterates over an array.</p>

<p>This macro expresses a for-each iterator for <b>wl_array</b>. It assigns each element in the array to pos, which can then be referenced in a trailing code block. pos must be a pointer to the array element type, and all array elements must be of the same type and size.</p>

<p><b>Parameters</b></p>
<p><i>pos</i> Cursor that each array element will be assigned to
<br/>
<i>array</i> Array to iterate over</p>
<p><b>See also</b></p>
<p>wl_list_for_each()</p> <h2>Field Documentation</h2> <h3>size_t wl_array::alloc</h3>
<p>Allocated space</p> <h3>void* wl_array::data</h3>
<p>Array data</p> <h3>size_t wl_array::size</h3>
<p>Array size</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
