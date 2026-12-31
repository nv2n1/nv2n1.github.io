---
title: "talloc(3)"
name: "talloc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-talloc/"
description: "talloc – hierarchical reference counted memory pool system with destructors"
---

<p>talloc – hierarchical reference counted memory pool system with destructors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;talloc.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>If you are used to talloc from Samba3 then please read this carefully, as talloc has changed a lot.</p>
<p>The new talloc is a hierarchical, reference counted memory pool system with destructors. Quite a mouthful really, but not too bad once you get used to it.</p>
<p>Perhaps the biggest change from Samba3 is that there is no distinction between a &quot;talloc context&quot; and a &quot;talloc pointer&quot;. Any pointer returned from talloc() is itself a valid talloc context. This means you can do this:</p>
 <pre>    struct foo *X = talloc(mem_ctx, struct foo);
    X-&gt;name = talloc_strdup(X, &quot;foo&quot;);
    </pre> <p>and the pointer X-&gt;name would be a &quot;child&quot; of the talloc context X which is itself a child of mem_ctx. So if you do talloc_free(mem_ctx) then it is all destroyed, whereas if you do talloc_free(X) then just X and X-&gt;name are destroyed, and if you do talloc_free(X-&gt;name) then just the name element of X is destroyed.</p>
<p>If you think about this, then what this effectively gives you is an n-ary tree, where you can free any part of the tree with talloc_free().</p>
<p>If you find this confusing, then I suggest you run the testsuite program to watch talloc in action. You may also like to add your own tests to testsuite.c to clarify how some particular situation is handled.</p> <h2>TALLOC API</h2>
<p>The following is a complete guide to the talloc API. Read it all at least twice.</p> <h3>(type *)talloc(const void *ctx, type);</h3>
<p>The talloc() macro is the core of the talloc library. It takes a memory <i>ctx</i> and a <i>type</i>, and returns a pointer to a new area of memory of the given <i>type</i>.</p>
<p>The returned pointer is itself a talloc context, so you can use it as the <i>ctx</i> argument to more calls to talloc() if you wish.</p>
<p>The returned pointer is a &quot;child&quot; of the supplied context. This means that if you talloc_free() the <i>ctx</i> then the new child disappears as well. Alternatively you can free just the child.</p>
<p>The <i>ctx</i> argument to talloc() can be NULL, in which case a new top level context is created.</p> <h3>void *talloc_size(const void *ctx, size_t size);</h3>
<p>The function talloc_size() should be used when you don't have a convenient type to pass to talloc(). Unlike talloc(), it is not type safe (as it returns a void *), so you are on your own for type checking.</p> <h3>(typeof(ptr)) talloc_ptrtype(const void *ctx, ptr);</h3>
<p>The talloc_ptrtype() macro should be used when you have a pointer and want to allocate memory to point at with this pointer. When compiling with gcc &gt;= 3 it is typesafe. Note this is a wrapper of talloc_size() and talloc_get_name() will return the current location in the source file. and not the type.</p> <h3>int talloc_free(void *ptr);</h3>
<p>The talloc_free() function frees a piece of talloc memory, and all its children. You can call talloc_free() on any pointer returned by talloc().</p>
<p>The return value of talloc_free() indicates success or failure, with 0 returned for success and -1 for failure. The only possible failure condition is if <i>ptr</i> had a destructor attached to it and the destructor returned -1. See “talloc_set_destructor()” for details on destructors.</p>
<p>If this pointer has an additional parent when talloc_free() is called then the memory is not actually released, but instead the most recently established parent is destroyed. See “talloc_reference()” for details on establishing additional parents.</p>
<p>For more control on which parent is removed, see “talloc_unlink()”.</p>
<p>talloc_free() operates recursively on its children.</p>
<p>From the 2.0 version of talloc, as a special case, talloc_free() is refused on pointers that have more than one parent, as talloc would have no way of knowing which parent should be removed. To free a pointer that has more than one parent please use talloc_unlink().</p>
<p>To help you find problems in your code caused by this behaviour, if you do try and free a pointer with more than one parent then the talloc logging function will be called to give output like this:</p>
 <pre>	    ERROR: talloc_free with references at some_dir/source/foo.c:123
		reference at some_dir/source/other.c:325
		reference at some_dir/source/third.c:121
	  </pre> <p>Please see the documentation for talloc_set_log_fn() and talloc_set_log_stderr() for more information on talloc logging functions.</p> <h3>void *talloc_reference(const void *ctx, const void *ptr);</h3>
<p>The talloc_reference() function makes <i>ctx</i> an additional parent of <i>ptr</i>.</p>
<p>The return value of talloc_reference() is always the original pointer <i>ptr</i>, unless talloc ran out of memory in creating the reference in which case it will return NULL (each additional reference consumes around 48 bytes of memory on intel x86 platforms).</p>
<p>If <i>ptr</i> is NULL, then the function is a no-op, and simply returns NULL.</p>
<p>After creating a reference you can free it in one of the following ways:</p>

<p>•you can talloc_free() any parent of the original pointer. That will reduce the number of parents of this pointer by 1, and will cause this pointer to be freed if it runs out of parents.</p>

<p>•you can talloc_free() the pointer itself if it has at maximum one parent. This behaviour has been changed since the release of version 2.0. Further information in the description of &quot;talloc_free&quot;.</p>
<p>For more control on which parent to remove, see “talloc_unlink()”.</p> <h3>int talloc_unlink(const void *ctx, void *ptr);</h3>
<p>The talloc_unlink() function removes a specific parent from <i>ptr</i>. The <i>ctx</i> passed must either be a context used in talloc_reference() with this pointer, or must be a direct parent of ptr.</p>
<p>Note that if the parent has already been removed using talloc_free() then this function will fail and will return -1. Likewise, if <i>ptr</i> is NULL, then the function will make no modifications and return -1.</p>
<p>Usually you can just use talloc_free() instead of talloc_unlink(), but sometimes it is useful to have the additional control on which parent is removed.</p> <h3>void talloc_set_destructor(const void *ptr, int (*destructor)(void *));</h3>
<p>The function talloc_set_destructor() sets the <i>destructor</i> for the pointer <i>ptr</i>. A <i>destructor</i> is a function that is called when the memory used by a pointer is about to be released. The destructor receives <i>ptr</i> as an argument, and should return 0 for success and -1 for failure.</p>
<p>The <i>destructor</i> can do anything it wants to, including freeing other pieces of memory. A common use for destructors is to clean up operating system resources (such as open file descriptors) contained in the structure the destructor is placed on.</p>
<p>You can only place one destructor on a pointer. If you need more than one destructor then you can create a zero-length child of the pointer and place an additional destructor on that.</p>
<p>To remove a destructor call talloc_set_destructor() with NULL for the destructor.</p>
<p>If your destructor attempts to talloc_free() the pointer that it is the destructor for then talloc_free() will return -1 and the free will be ignored. This would be a pointless operation anyway, as the destructor is only called when the memory is just about to go away.</p> <h3>int talloc_increase_ref_count(const void *<i>ptr</i>);</h3>
<p>The talloc_increase_ref_count(<i>ptr</i>) function is exactly equivalent to:</p>
 <pre>talloc_reference(NULL, ptr);</pre> <p>You can use either syntax, depending on which you think is clearer in your code.</p>
<p>It returns 0 on success and -1 on failure.</p> <h3>size_t talloc_reference_count(const void *<i>ptr</i>);</h3>
<p>Return the number of references to the pointer.</p> <h3>void talloc_set_name(const void *ptr, const char *fmt, ...);</h3>
<p>Each talloc pointer has a &quot;name&quot;. The name is used principally for debugging purposes, although it is also possible to set and get the name on a pointer in as a way of &quot;marking&quot; pointers in your code.</p>
<p>The main use for names on pointer is for &quot;talloc reports&quot;. See “talloc_report_depth_cb()”, “talloc_report_depth_file()”, “talloc_report()” “talloc_report()” and “talloc_report_full()” for details. Also see “talloc_enable_leak_report()” and “talloc_enable_leak_report_full()”.</p>
<p>The talloc_set_name() function allocates memory as a child of the pointer. It is logically equivalent to:</p>
 <pre>talloc_set_name_const(ptr, talloc_asprintf(ptr, fmt, ...));</pre> <p>Note that multiple calls to talloc_set_name() will allocate more memory without releasing the name. All of the memory is released when the ptr is freed using talloc_free().</p> <h3>void talloc_set_name_const(const void *<i>ptr</i>, const char *<i>name</i>);</h3>
<p>The function talloc_set_name_const() is just like talloc_set_name(), but it takes a string constant, and is much faster. It is extensively used by the &quot;auto naming&quot; macros, such as talloc_p().</p>
<p>This function does not allocate any memory. It just copies the supplied pointer into the internal representation of the talloc ptr. This means you must not pass a <i>name</i> pointer to memory that will disappear before <i>ptr</i> is freed with talloc_free().</p> <h3>void *talloc_named(const void *<i>ctx</i>, size_t <i>size</i>, const char *<i>fmt</i>, ...);</h3>
<p>The talloc_named() function creates a named talloc pointer. It is equivalent to:</p>
 <pre>ptr = talloc_size(ctx, size);
talloc_set_name(ptr, fmt, ....);</pre> <h3>void *talloc_named_const(const void *<i>ctx</i>, size_t <i>size</i>, const char *<i>name</i>);</h3>
<p>This is equivalent to:</p>
 <pre>ptr = talloc_size(ctx, size);
talloc_set_name_const(ptr, name);</pre> <h3>const char *talloc_get_name(const void *<i>ptr</i>);</h3>
<p>This returns the current name for the given talloc pointer, <i>ptr</i>. See “talloc_set_name()” for details.</p> <h3>void *talloc_init(const char *<i>fmt</i>, ...);</h3>
<p>This function creates a zero length named talloc context as a top level context. It is equivalent to:</p>
 <pre>talloc_named(NULL, 0, fmt, ...);</pre> <h3>void *talloc_new(void *<i>ctx</i>);</h3>
<p>This is a utility macro that creates a new memory context hanging off an existing context, automatically naming it &quot;talloc_new: __location__&quot; where __location__ is the source line it is called from. It is particularly useful for creating a new temporary working context.</p> <h3>(<i>type</i> *)talloc_realloc(const void *<i>ctx</i>, void *<i>ptr</i>, <i>type</i>, <i>count</i>);</h3>
<p>The talloc_realloc() macro changes the size of a talloc pointer. It has the following equivalences:</p>
 <pre>talloc_realloc(ctx, NULL, type, 1) ==&gt; talloc(ctx, type);
talloc_realloc(ctx, ptr, type, 0)  ==&gt; talloc_free(ptr);</pre> <p>The <i>ctx</i> argument is only used if <i>ptr</i> is not NULL, otherwise it is ignored.</p>
<p>talloc_realloc() returns the new pointer, or NULL on failure. The call will fail either due to a lack of memory, or because the pointer has more than one parent (see “talloc_reference()”).</p> <h3>void *talloc_realloc_size(const void *ctx, void *ptr, size_t size);</h3>
<p>the talloc_realloc_size() function is useful when the type is not known so the type-safe talloc_realloc() cannot be used.</p> <h3>TYPE *talloc_steal(const void *<i>new_ctx</i>, const TYPE *<i>ptr</i>);</h3>
<p>The talloc_steal() function changes the parent context of a talloc pointer. It is typically used when the context that the pointer is currently a child of is going to be freed and you wish to keep the memory for a longer time.</p>
<p>The talloc_steal() function returns the pointer that you pass it. It does not have any failure modes.</p>
<p>It is possible to produce loops in the parent/child relationship if you are not careful with talloc_steal(). No guarantees are provided as to your sanity or the safety of your data if you do this.</p>
<p>Note that if you try and call talloc_steal() on a pointer that has more than one parent then the result is ambiguous. Talloc will choose to remove the parent that is currently indicated by talloc_parent() and replace it with the chosen parent. You will also get a message like this via the talloc logging functions:</p>
 <pre>	  WARNING: talloc_steal with references at some_dir/source/foo.c:123
		reference at some_dir/source/other.c:325
		reference at some_dir/source/third.c:121
	  </pre> <p>To unambiguously change the parent of a pointer please see the function “talloc_reparent()”. See the talloc_set_log_fn() documentation for more information on talloc logging.</p> <h3>TYPE *talloc_reparent(const void *<i>old_parent</i>, const void *<i>new_parent</i>, const TYPE *<i>ptr</i>);</h3>
<p>The talloc_reparent() function changes the parent context of a talloc pointer. It is typically used when the context that the pointer is currently a child of is going to be freed and you wish to keep the memory for a longer time.</p>
<p>The talloc_reparent() function returns the pointer that you pass it. It does not have any failure modes.</p>
<p>The difference between talloc_reparent() and talloc_steal() is that talloc_reparent() can specify which parent you wish to change. This is useful when a pointer has multiple parents via references.</p> <h3>TYPE *talloc_move(const void *<i>new_ctx</i>, TYPE **<i>ptr</i>);</h3>
<p>The talloc_move() function is a wrapper around talloc_steal() which zeros the source pointer after the move. This avoids a potential source of bugs where a programmer leaves a pointer in two structures, and uses the pointer from the old structure after it has been moved to a new one.</p> <h3>size_t talloc_total_size(const void *<i>ptr</i>);</h3>
<p>The talloc_total_size() function returns the total size in bytes used by this pointer and all child pointers. Mostly useful for debugging.</p>
<p>Passing NULL is allowed, but it will only give a meaningful result if talloc_enable_leak_report() or talloc_enable_leak_report_full() has been called.</p> <h3>size_t talloc_total_blocks(const void *<i>ptr</i>);</h3>
<p>The talloc_total_blocks() function returns the total memory block count used by this pointer and all child pointers. Mostly useful for debugging.</p>
<p>Passing NULL is allowed, but it will only give a meaningful result if talloc_enable_leak_report() or talloc_enable_leak_report_full() has been called.</p> <h3>void talloc_report(const void *ptr, FILE *f);</h3>
<p>The talloc_report() function prints a summary report of all memory used by <i>ptr</i>. One line of report is printed for each immediate child of ptr, showing the total memory and number of blocks used by that child.</p>
<p>You can pass NULL for the pointer, in which case a report is printed for the top level memory context, but only if talloc_enable_leak_report() or talloc_enable_leak_report_full() has been called.</p> <h3>void talloc_report_full(const void *<i>ptr</i>, FILE *<i>f</i>);</h3>
<p>This provides a more detailed report than talloc_report(). It will recursively print the entire tree of memory referenced by the pointer. References in the tree are shown by giving the name of the pointer that is referenced.</p>
<p>You can pass NULL for the pointer, in which case a report is printed for the top level memory context, but only if talloc_enable_leak_report() or talloc_enable_leak_report_full() has been called.</p> <h3></h3>
<p><b>void talloc_report_depth_cb(</b><i>const void *ptr</i><b>, </b><i>int depth</i><b>, </b><i>int max_depth</i><b>, </b><i>void (*callback)(const void *ptr, int depth, int max_depth, int is_ref, void *priv)</i><b>, </b><i>void *priv</i><b>);</b></p>
<p>This provides a more flexible reports than talloc_report(). It will recursively call the callback for the entire tree of memory referenced by the pointer. References in the tree are passed with <i>is_ref = 1</i> and the pointer that is referenced.</p>
<p>You can pass NULL for the pointer, in which case a report is printed for the top level memory context, but only if talloc_enable_leak_report() or talloc_enable_leak_report_full() has been called.</p>
<p>The recursion is stopped when depth &gt;= max_depth. max_depth = -1 means only stop at leaf nodes.</p> <h3></h3>
<p><b>void talloc_report_depth_file(</b><i>const void *ptr</i><b>, </b><i>int depth</i><b>, </b><i>int max_depth</i><b>, </b><i>FILE *f</i><b>);</b></p>
<p>This provides a more flexible reports than talloc_report(). It will let you specify the depth and max_depth.</p> <h3>void talloc_enable_leak_report(void);</h3>
<p>This enables calling of talloc_report(NULL, stderr) when the program exits. In Samba4 this is enabled by using the --leak-report command line option.</p>
<p>For it to be useful, this function must be called before any other talloc function as it establishes a &quot;null context&quot; that acts as the top of the tree. If you don't call this function first then passing NULL to talloc_report() or talloc_report_full() won't give you the full tree printout.</p>
<p>Here is a typical talloc report:</p>
 <pre>talloc report on 'null_context' (total 267 bytes in 15 blocks)
libcli/auth/spnego_parse.c:55  contains   31 bytes in   2 blocks
libcli/auth/spnego_parse.c:55  contains   31 bytes in   2 blocks
iconv(UTF8,CP850)              contains   42 bytes in   2 blocks
libcli/auth/spnego_parse.c:55  contains   31 bytes in   2 blocks
iconv(CP850,UTF8)              contains   42 bytes in   2 blocks
iconv(UTF8,UTF-16LE)           contains   45 bytes in   2 blocks
iconv(UTF-16LE,UTF8)           contains   45 bytes in   2 blocks
      </pre> <h3>void talloc_enable_leak_report_full(void);</h3>
<p>This enables calling of talloc_report_full(NULL, stderr) when the program exits. In Samba4 this is enabled by using the --leak-report-full command line option.</p>
<p>For it to be useful, this function must be called before any other talloc function as it establishes a &quot;null context&quot; that acts as the top of the tree. If you don't call this function first then passing NULL to talloc_report() or talloc_report_full() won't give you the full tree printout.</p>
<p>Here is a typical full report:</p>
 <pre>full talloc report on 'root' (total 18 bytes in 8 blocks)
p1               contains     18 bytes in   7 blocks (ref 0)
    r1               contains     13 bytes in   2 blocks (ref 0)
        reference to: p2
    p2               contains      1 bytes in   1 blocks (ref 1)
    x3               contains      1 bytes in   1 blocks (ref 0)
    x2               contains      1 bytes in   1 blocks (ref 0)
    x1               contains      1 bytes in   1 blocks (ref 0)
      </pre> <h3>(<i>type</i> *)talloc_zero(const void *<i>ctx</i>, <i>type</i>);</h3>
<p>The talloc_zero() macro is equivalent to:</p>
 <pre>ptr = talloc(ctx, type);
if (ptr) memset(ptr, 0, sizeof(type));</pre> <h3>void *talloc_zero_size(const void *<i>ctx</i>, size_t <i>size</i>)</h3>
<p>The talloc_zero_size() function is useful when you don't have a known type.</p> <h3>void *talloc_memdup(const void *<i>ctx</i>, const void *<i>p</i>, size_t size);</h3>
<p>The talloc_memdup() function is equivalent to:</p>
 <pre>ptr = talloc_size(ctx, size);
if (ptr) memcpy(ptr, p, size);</pre> <h3>char *talloc_strdup(const void *<i>ctx</i>, const char *<i>p</i>);</h3>
<p>The talloc_strdup() function is equivalent to:</p>
 <pre>ptr = talloc_size(ctx, strlen(p)+1);
if (ptr) memcpy(ptr, p, strlen(p)+1);</pre> <p>This function sets the name of the new pointer to the passed string. This is equivalent to:</p>
 <pre>talloc_set_name_const(ptr, ptr)</pre> <h3>char *talloc_strndup(const void *<i>t</i>, const char *<i>p</i>, size_t <i>n</i>);</h3>
<p>The talloc_strndup() function is the talloc equivalent of the C library function <a href="/docs/linux/man/3-strndup/">strndup</a>(3).</p>
<p>This function sets the name of the new pointer to the passed string. This is equivalent to:</p>
 <pre>talloc_set_name_const(ptr, ptr)</pre> <h3>char *talloc_vasprintf(const void *<i>t</i>, const char *<i>fmt</i>, va_list <i>ap</i>);</h3>
<p>The talloc_vasprintf() function is the talloc equivalent of the C library function <a href="/docs/linux/man/3-vasprintf/">vasprintf</a>(3).</p>
<p>This function sets the name of the new pointer to the new string. This is equivalent to:</p>
 <pre>talloc_set_name_const(ptr, ptr)</pre> <h3>char *talloc_asprintf(const void *<i>t</i>, const char *<i>fmt</i>, ...);</h3>
<p>The talloc_asprintf() function is the talloc equivalent of the C library function <a href="/docs/linux/man/3-asprintf/">asprintf</a>(3).</p>
<p>This function sets the name of the new pointer to the passed string. This is equivalent to:</p>
 <pre>talloc_set_name_const(ptr, ptr)</pre> <h3>char *talloc_asprintf_append(char *s, const char *fmt, ...);</h3>
<p>The talloc_asprintf_append() function appends the given formatted string to the given string.</p>
<p>This function sets the name of the new pointer to the new string. This is equivalent to:</p>
 <pre>talloc_set_name_const(ptr, ptr)</pre> <h3>(type *)talloc_array(const void *ctx, type, unsigned int count);</h3>
<p>The talloc_array() macro is equivalent to:</p>
 <pre>(type *)talloc_size(ctx, sizeof(type) * count);</pre> <p>except that it provides integer overflow protection for the multiply, returning NULL if the multiply overflows.</p> <h3>void *talloc_array_size(const void *ctx, size_t size, unsigned int count);</h3>
<p>The talloc_array_size() function is useful when the type is not known. It operates in the same way as talloc_array(), but takes a size instead of a type.</p> <h3>(typeof(ptr)) talloc_array_ptrtype(const void *ctx, ptr, unsigned int count);</h3>
<p>The talloc_ptrtype() macro should be used when you have a pointer to an array and want to allocate memory of an array to point at with this pointer. When compiling with gcc &gt;= 3 it is typesafe. Note this is a wrapper of talloc_array_size() and talloc_get_name() will return the current location in the source file. and not the type.</p> <h3>void *talloc_realloc_fn(const void *ctx, void *ptr, size_t size)</h3>
<p>This is a non-macro version of talloc_realloc(), which is useful as libraries sometimes want a realloc function pointer. A <a href="/docs/linux/man/3-realloc/">realloc</a>(3) implementation encapsulates the functionality of <a href="/docs/linux/man/3-malloc/">malloc</a>(3), <a href="/docs/linux/man/3-free/">free</a>(3) and <a href="/docs/linux/man/3-realloc/">realloc</a>(3) in one call, which is why it is useful to be able to pass around a single function pointer.</p> <h3>void *talloc_autofree_context(void);</h3>
<p>This is a handy utility function that returns a talloc context which will be automatically freed on program exit. This can be used to reduce the noise in memory leak reports.</p> <h3>void *talloc_check_name(const void *ptr, const char *name);</h3>
<p>This function checks if a pointer has the specified <i>name</i>. If it does then the pointer is returned. It it doesn't then NULL is returned.</p> <h3>(type *)talloc_get_type(const void *ptr, type);</h3>
<p>This macro allows you to do type checking on talloc pointers. It is particularly useful for void* private pointers. It is equivalent to this:</p>
 <pre>(type *)talloc_check_name(ptr, #type)</pre> <h3>talloc_set_type(const void *ptr, type);</h3>
<p>This macro allows you to force the name of a pointer to be a particular <i>type</i>. This can be used in conjunction with talloc_get_type() to do type checking on void* pointers.</p>
<p>It is equivalent to this:</p>
 <pre>talloc_set_name_const(ptr, #type)</pre> <h3>talloc_set_log_fn(void (*log_fn)(const char *message));</h3>
<p>This function sets a logging function that talloc will use for warnings and errors. By default talloc will not print any warnings or errors.</p> <h3>talloc_set_log_stderr(void);</h3>
<p>This sets the talloc log function to write log messages to stderr</p> <h2>PERFORMANCE</h2>
<p>All the additional features of <a href="/docs/linux/man/3-talloc/">talloc</a>(3) over <a href="/docs/linux/man/3-malloc/">malloc</a>(3) do come at a price. We have a performance test in Samba that measures talloc() versus malloc() performance, and it seems that talloc() is about 50% slower than malloc() (AMD Ryzen 9 3900X). For Samba, the great reduction in code complexity that we get by using talloc makes this worthwhile, especially as the total overhead of talloc/malloc in Samba is already quite small.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-malloc/">malloc</a>(3), <a href="/docs/linux/man/3-strndup/">strndup</a>(3), <a href="/docs/linux/man/3-vasprintf/">vasprintf</a>(3), <a href="/docs/linux/man/3-asprintf/">asprintf</a>(3), <b>http://talloc.samba.org/</b></p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p> <h2>COPYRIGHT/LICENSE</h2>
<p>Copyright (C) Andrew Tridgell 2004</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see http://www.gnu.org/licenses/.</p>
