---
title: "RTE_CACHE_LINE_MIN_SIZE(3)"
name: "rte_cache_line_min_size"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_cache_line_min_size/"
description: "rte_common.h"
---

<p>rte_common.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;assert.h&gt;
#include &lt;limits.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdalign.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_config.h&gt;
#include &lt;rte_os.h&gt;</code></pre><h3>Macros</h3><pre><code>#define __rte_aligned(a)
#define __rte_packed (RTE_DEPRECATED(__rte_packed) __attribute__((__packed__)))
#define __rte_packed_begin
#define __rte_may_alias __attribute__((__may_alias__))
#define RTE_DEPRECATED(x)
#define __rte_diagnostic_push _Pragma('GCC diagnostic push')
#define __rte_diagnostic_ignored_wcast_qual _Pragma('GCC diagnostic ignored ´-Wcast-qual´')
#define __rte_weak RTE_DEPRECATED(__rte_weak) __attribute__((__weak__))
#define __rte_pure __attribute__((pure))
#define __rte_used __attribute__((used))
#define __rte_unused __attribute__((__unused__))
#define __rte_restrict __restrict
#define RTE_SET_USED(x)
#define __rte_format_printf(format_index, first_arg)
#define __rte_section(name)
#define __rte_alloc_size(...)
#define __rte_alloc_align(argno)
#define __rte_malloc
#define __rte_dealloc(dealloc, argno)
#define RTE_INIT_PRIO(func, prio)
#define RTE_INIT(func)
#define RTE_FINI_PRIO(func, prio)
#define RTE_FINI(func)
#define __rte_noreturn __attribute__((noreturn))
#define __rte_unreachable()
#define __rte_warn_unused_result __attribute__((warn_unused_result))
#define __rte_always_inline inline __attribute__((always_inline))
#define __rte_noinline __attribute__((noinline))
#define __rte_hot __attribute__((hot))
#define __rte_cold __attribute__((cold))
#define __rte_assume(condition)
#define __rte_no_asan
#define RTE_PTR_ADD(ptr, x)
#define RTE_PTR_SUB(ptr, x)
#define RTE_PTR_DIFF(ptr1, ptr2)
#define RTE_PTR_UNQUAL(X)
#define RTE_CAST_PTR(type, ptr)
#define RTE_CAST_FIELD(var, field, type)
#define RTE_PTR_ALIGN_FLOOR(ptr, align)
#define RTE_ALIGN_FLOOR(val, align)
#define RTE_PTR_ALIGN_CEIL(ptr, align)
#define RTE_ALIGN_CEIL(val, align)
#define RTE_PTR_ALIGN(ptr, align)
#define RTE_ALIGN(val, align)
#define RTE_ALIGN_MUL_CEIL(v, mul)
#define RTE_ALIGN_MUL_FLOOR(v, mul)
#define RTE_ALIGN_MUL_NEAR(v, mul)
#define RTE_BUILD_BUG_ON(condition)
#define RTE_CACHE_LINE_MASK (RTE_CACHE_LINE_SIZE-1)
#define RTE_CACHE_LINE_ROUNDUP(size)
#define RTE_CACHE_LINE_MIN_SIZE 64
#define __rte_cache_aligned __rte_aligned(RTE_CACHE_LINE_SIZE)
#define __rte_cache_min_aligned __rte_aligned(RTE_CACHE_LINE_MIN_SIZE)
#define RTE_CACHE_GUARD _RTE_CACHE_GUARD_HELPER1(__LINE__)
#define RTE_MIN(a, b)
#define RTE_MIN_T(a, b, t)
#define RTE_MAX(a, b)
#define RTE_MAX_T(a, b, t)
#define offsetof(TYPE, MEMBER)
#define container_of(ptr, type, member)
#define RTE_SWAP(a, b)
#define RTE_SIZEOF_FIELD(type, field)
#define RTE_STR(x)
#define RTE_FMT(fmt, ...)
#define RTE_LEN2MASK(ln, tp)
#define RTE_DIM(a)</code></pre><h3>Typedefs</h3><pre><code>typedef uint64_t phys_addr_t
typedef uint64_t rte_iova_t</code></pre><h3>Functions</h3><p>static int rte_is_aligned (const void *const __rte_restrict ptr, const unsigned int align) uint64_t rte_str_to_size (const char *str) __rte_experimental char * rte_size_to_str (char *buf, int buf_size, uint64_t count, bool use_iec, const char *unit) __rte_noreturn void rte_exit (int exit_code, const char *format,...) __rte_format_printf(2</p><h3>Variables</h3><pre><code>__extension__ typedef void * RTE_MARKER [0]
__extension__ typedef uint8_t RTE_MARKER8 [0]
__extension__ typedef uint16_t RTE_MARKER16 [0]
__extension__ typedef uint32_t RTE_MARKER32 [0]
__extension__ typedef uint64_t RTE_MARKER64 [0]</code></pre><h2>Detailed Description</h2>
<p>Generic, commonly-used macro and inline function definitions for DPDK.</p>
<p>Definition in file <b>rte_common.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define __rte_aligned( a)</h3>
<p><b>Value:</b></p>
<pre>__attribute__((__aligned__(a)))</pre>

<p>Force type alignment</p>

<p>This macro should be used when alignment of a struct or union type is required. For toolchain compatibility it should appear between the {struct,union} keyword and tag. e.g.</p>

<p>struct <b>__rte_aligned(8)</b> tag { ... };</p>

<p>If alignment of an object/variable is required then this macro should not be used, instead prefer C11 alignas(a).</p>
<p>Definition at line <b>121</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_packed (<b>RTE_DEPRECATED</b>(__rte_packed) __attribute__((__packed__)))</h3>
<p><b>Deprecated</b></p>  <p><b>See also</b></p>
<p><b>__rte_packed_begin</b></p>
<p>__rte_packed_end</p> <p>Force a structure to be packed</p>
<p>Definition at line <b>144</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_packed_begin</h3>
<p>Force a structure to be packed Usage: struct __rte_packed_begin mystruct { ... } __rte_packed_end; union __rte_packed_begin myunion { ... } __rte_packed_end; Note: alignment attributes when present should precede __rte_packed_begin.</p>
<p>Definition at line <b>158</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_may_alias __attribute__((__may_alias__))</h3>
<p>Macro to mark a type that is not subject to type-based aliasing rules</p>
<p>Definition at line <b>168</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_DEPRECATED( x)</h3>
<p>Macro to mark macros and defines scheduled for removal</p>
<p>Definition at line <b>188</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_diagnostic_push _Pragma('GCC diagnostic push')</h3>
<p>Macros to cause the compiler to remember the state of the diagnostics as of each push, and restore to that point at each pop.</p>
<p>Definition at line <b>196</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_diagnostic_ignored_wcast_qual _Pragma('GCC diagnostic ignored ´-Wcast-qual´')</h3>
<p>Macro to disable compiler warnings about removing a type qualifier from the target type.</p>
<p>Definition at line <b>208</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_weak <b>RTE_DEPRECATED</b>(__rte_weak) __attribute__((__weak__))</h3>
<p>Mark a function or variable to a weak reference.</p>
<p>Definition at line <b>219</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_pure __attribute__((pure))</h3>
<p>Mark a function to be pure.</p>
<p>Definition at line <b>228</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_used __attribute__((used))</h3>
<p>Force symbol to be generated even if it appears to be unused.</p>
<p>Definition at line <b>237</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_unused __attribute__((__unused__))</h3>
<p>short definition to mark a function parameter unused</p>
<p>Definition at line <b>248</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_restrict __restrict</h3>
<p>Mark pointer as restricted with regard to pointer aliasing.</p>
<p>Definition at line <b>255</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_SET_USED( x)</h3>
<p><b>Value:</b></p>
<pre>(void)(x)</pre>

<p>definition to mark a variable or function parameter as used so as to avoid a compiler warning</p>
<p>Definition at line <b>264</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_format_printf( format_index, first_arg)</h3>
<p><b>Value:</b></p>
<pre>    __attribute__((format(printf, format_index, first_arg)))</pre>

<p>Check format string and its arguments at compile-time.</p>

<p>GCC on Windows assumes MS-specific format string by default, even if the underlying stdio implementation is ANSI-compliant, so this must be overridden.</p>
<p>Definition at line <b>280</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_section( name)</h3>
<p><b>Value:</b></p>
<pre>    __attribute__((section(name)))</pre>

<p>Specify data or function section/segment.</p>
<p>Definition at line <b>292</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_alloc_size( ...)</h3>
<p>Tells compiler that the function returns a value that points to memory, where the size is given by the one or two arguments. Used by compiler to validate object size.</p>
<p>Definition at line <b>305</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_alloc_align( argno)</h3>
<p>Tells the compiler that the function returns a value that points to memory aligned by a function argument.</p>

<p>Note: not enabled on Clang because it warns if align argument is zero.</p>
<p>Definition at line <b>318</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_malloc</h3>
<p>Tells the compiler this is a function like malloc and that the pointer returned cannot alias any other pointer (ie new memory).</p>
<p>Definition at line <b>328</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_dealloc( dealloc, argno)</h3>
<p>With recent GCC versions also able to track that proper deallocator function is used for this pointer.</p>
<p>Definition at line <b>339</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_INIT_PRIO( func, prio)</h3>
<p><b>Value:</b></p>
<pre>static void __attribute__((constructor(RTE_PRIO(prio)), used)) func(void)</pre>

<p>Run function before main() with high priority.</p>

<p><b>Parameters</b></p>
<p><i>func</i> Constructor function.
<br/>
<i>prio</i> Priority number must be above 100. Lowest number is the first to run.</p>
<p>Definition at line <b>361</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_INIT( func)</h3>
<p><b>Value:</b></p>
<pre>    RTE_INIT_PRIO(func, LAST)</pre>

<p>Run function before main() with low priority.</p>

<p>The constructor will be run after prioritized constructors.</p>

<p><b>Parameters</b></p>
<p><i>func</i> Constructor function.</p>
<p>Definition at line <b>393</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_FINI_PRIO( func, prio)</h3>
<p><b>Value:</b></p>
<pre>static void __attribute__((destructor(RTE_PRIO(prio)), used)) func(void)</pre>

<p>Run after main() with low priority.</p>

<p><b>Parameters</b></p>
<p><i>func</i> Destructor function name.
<br/>
<i>prio</i> Priority number must be above 100. Lowest number is the last to run.</p>
<p>Definition at line <b>407</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_FINI( func)</h3>
<p><b>Value:</b></p>
<pre>    RTE_FINI_PRIO(func, LAST)</pre>

<p>Run after main() with high priority.</p>

<p>The destructor will be run <i>before</i> prioritized destructors.</p>

<p><b>Parameters</b></p>
<p><i>func</i> Destructor function name.</p>
<p>Definition at line <b>434</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_noreturn __attribute__((noreturn))</h3>
<p>Hint never returning function</p>
<p>Definition at line <b>443</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_unreachable()</h3>
<p><b>Value:</b></p>
<pre>__assume(0)</pre>

<p>Hint point in program never reached</p>
<p>Definition at line <b>452</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_warn_unused_result __attribute__((warn_unused_result))</h3>
<p>Issue a warning in case the function's return value is ignored.</p>

<p>The use of this attribute should be restricted to cases where ignoring the marked function's return value is almost always a bug. With GCC, some effort is required to make clear that ignoring the return value is intentional. The usual void-casting method to mark something unused as used does not suppress the warning with this compiler.</p>

<pre>__rte_warn_unused_result int foo();
void ignore_foo_result(void) {
        foo(); // generates a warning with all compilers
        (void)foo(); // still generates the warning with GCC (but not clang)
        int unused __rte_unused;
        unused = foo(); // does the trick with all compilers
 }</pre>
<p>Definition at line <b>481</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_always_inline inline __attribute__((always_inline))</h3>
<p>Force a function to be inlined</p>
<p>Definition at line <b>490</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_noinline __attribute__((noinline))</h3>
<p>Force a function to be noinlined</p>
<p>Definition at line <b>499</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_hot __attribute__((hot))</h3>
<p>Hint function in the hot path</p>
<p>Definition at line <b>508</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_cold __attribute__((cold))</h3>
<p>Hint function in the cold path</p>
<p>Definition at line <b>517</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_assume( condition)</h3>
<p><b>Value:</b></p>
<pre>__assume(condition)</pre>

<p>Hint precondition</p>

<p><b>Warning</b></p>
<p>Depending on the compiler, any code in condition might be executed. This currently only occurs with GCC prior to version 13.</p>
<p>Definition at line <b>533</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_no_asan</h3>
<p>Disable AddressSanitizer on some code</p>
<p>Definition at line <b>546</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_PTR_ADD( ptr, x)</h3>
<p><b>Value:</b></p>
<pre>((void*)((uintptr_t)(ptr) + (x)))</pre>

<p>add a byte-value offset to a pointer</p>
<p>Definition at line <b>554</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_PTR_SUB( ptr, x)</h3>
<p><b>Value:</b></p>
<pre>((void *)((uintptr_t)(ptr) - (x)))</pre>

<p>subtract a byte-value offset from a pointer</p>
<p>Definition at line <b>559</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_PTR_DIFF( ptr1, ptr2)</h3>
<p><b>Value:</b></p>
<pre>((uintptr_t)(ptr1) - (uintptr_t)(ptr2))</pre>

<p>get the difference between two pointer values, i.e. how far apart in bytes are the locations they point two. It is assumed that ptr1 is greater than ptr2.</p>
<p>Definition at line <b>566</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_PTR_UNQUAL( X)</h3>
<p><b>Value:</b></p>
<pre>((void *)(uintptr_t)(X))</pre>

<p>Macro to discard qualifiers (such as const, volatile, restrict) from a pointer, without the compiler emitting a warning.</p>
<p>Definition at line <b>574</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_CAST_PTR( type, ptr)</h3>
<p><b>Value:</b></p>
<pre>((type)(uintptr_t)(ptr))</pre>

<p>Macro to cast a pointer to a specific type, without the compiler emitting a warning about discarding qualifiers.</p>

<p><b>Warning</b></p>
<p>When casting a pointer to point to a larger type, the resulting pointer may be misaligned, which results in undefined behavior. E.g.:</p>
<p>struct s { uint16_t a; uint8_t b; uint8_t c; uint8_t d; } v; uint16_t * p = RTE_CAST_PTR(uint16_t *, &amp;v.c); // &quot;p&quot; is not 16 bit aligned!</p>
<p>Definition at line <b>593</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_CAST_FIELD( var, field, type)</h3>
<p><b>Value:</b></p>
<pre>    (*(type *)((uintptr_t)(var) + offsetof(typeof(*(var)), field)))</pre>

<p>Workaround to cast a const field of a structure to non-const type.</p>
<p>Definition at line <b>598</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_PTR_ALIGN_FLOOR( ptr, align)</h3>
<p><b>Value:</b></p>
<pre>    ((typeof(ptr))RTE_ALIGN_FLOOR((uintptr_t)(ptr), align))</pre>

<p>Macro to align a pointer to a given power-of-two. The resultant pointer will be a pointer of the same type as the first parameter, and point to an address no higher than the first parameter. Second parameter must be a power-of-two value.</p>
<p>Definition at line <b>610</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_ALIGN_FLOOR( val, align)</h3>
<p><b>Value:</b></p>
<pre>    (typeof(val))((val) &amp; (~((typeof(val))((align) - 1))))</pre>

<p>Macro to align a value to a given power-of-two. The resultant value will be of the same type as the first parameter, and will be no bigger than the first parameter. Second parameter must be a power-of-two value.</p>
<p>Definition at line <b>619</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_PTR_ALIGN_CEIL( ptr, align)</h3>
<p><b>Value:</b></p>
<pre>    RTE_PTR_ALIGN_FLOOR((typeof(ptr))RTE_PTR_ADD(ptr, (align) - 1), align)</pre>

<p>Macro to align a pointer to a given power-of-two. The resultant pointer will be a pointer of the same type as the first parameter, and point to an address no lower than the first parameter. Second parameter must be a power-of-two value.</p>
<p>Definition at line <b>628</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_ALIGN_CEIL( val, align)</h3>
<p><b>Value:</b></p>
<pre>    RTE_ALIGN_FLOOR(((val) + ((typeof(val)) (align) - 1)), align)</pre>

<p>Macro to align a value to a given power-of-two. The resultant value will be of the same type as the first parameter, and will be no lower than the first parameter. Second parameter must be a power-of-two value.</p>
<p>Definition at line <b>637</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_PTR_ALIGN( ptr, align)</h3>
<p><b>Value:</b></p>
<pre>RTE_PTR_ALIGN_CEIL(ptr, align)</pre>

<p>Macro to align a pointer to a given power-of-two. The resultant pointer will be a pointer of the same type as the first parameter, and point to an address no lower than the first parameter. Second parameter must be a power-of-two value. This function is the same as RTE_PTR_ALIGN_CEIL</p>
<p>Definition at line <b>647</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_ALIGN( val, align)</h3>
<p><b>Value:</b></p>
<pre>RTE_ALIGN_CEIL(val, align)</pre>

<p>Macro to align a value to a given power-of-two. The resultant value will be of the same type as the first parameter, and will be no lower than the first parameter. Second parameter must be a power-of-two value. This function is the same as RTE_ALIGN_CEIL</p>
<p>Definition at line <b>656</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_ALIGN_MUL_CEIL( v, mul)</h3>
<p><b>Value:</b></p>
<pre>    ((((v) + (typeof(v))(mul) - 1) / ((typeof(v))(mul))) * (typeof(v))(mul))</pre>

<p>Macro to align a value to the multiple of given value. The resultant value will be of the same type as the first parameter and will be no lower than the first parameter.</p>
<p>Definition at line <b>663</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_ALIGN_MUL_FLOOR( v, mul)</h3>
<p><b>Value:</b></p>
<pre>    (((v) / ((typeof(v))(mul))) * (typeof(v))(mul))</pre>

<p>Macro to align a value to the multiple of given value. The resultant value will be of the same type as the first parameter and will be no higher than the first parameter.</p>
<p>Definition at line <b>671</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_ALIGN_MUL_NEAR( v, mul)</h3>
<p><b>Value:</b></p>
<pre>    __extension__ ({                    \
        typeof(v) ceil = RTE_ALIGN_MUL_CEIL(v, mul);    \
        typeof(v) floor = RTE_ALIGN_MUL_FLOOR(v, mul);  \
        (ceil - (v)) &gt; ((v) - floor) ? floor : ceil;    \
    })</pre>

<p>Macro to align value to the nearest multiple of the given value. The resultant value might be greater than or less than the first parameter whichever difference is the lowest.</p>
<p>Definition at line <b>679</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_BUILD_BUG_ON( condition)</h3>
<p><b>Value:</b></p>
<pre>do { static_assert(!(condition), #condition); } while (0)</pre>

<p>Triggers an error at compilation time if the condition is true.</p>

<p>The do { } while(0) exists to workaround a bug in clang (#55821) where it would not handle _Static_assert in a switch case.</p>
<p>Definition at line <b>716</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_CACHE_LINE_MASK (RTE_CACHE_LINE_SIZE-1)</h3>
<p>Cache line mask.</p>
<p>Definition at line <b>721</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_CACHE_LINE_ROUNDUP( size)</h3>
<p><b>Value:</b></p>
<pre>RTE_ALIGN_CEIL(size, RTE_CACHE_LINE_SIZE)</pre>

<p>Return the first cache-aligned value greater or equal to size.</p>
<p>Definition at line <b>724</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_CACHE_LINE_MIN_SIZE 64</h3>
<p>Cache line size in terms of log2 Minimum Cache line size.</p>
<p>Definition at line <b>736</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_cache_aligned <b>__rte_aligned</b>(RTE_CACHE_LINE_SIZE)</h3>
<p>Force alignment to cache line.</p>
<p>Definition at line <b>739</b> of file <b>rte_common.h</b>.</p> <h3>#define __rte_cache_min_aligned <b>__rte_aligned</b>(<b>RTE_CACHE_LINE_MIN_SIZE</b>)</h3>
<p>Force minimum cache line alignment.</p>
<p>Definition at line <b>742</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_CACHE_GUARD _RTE_CACHE_GUARD_HELPER1(__LINE__)</h3>
<p>Empty cache lines, to guard against false sharing-like effects on systems with a next-N-lines hardware prefetcher.</p>

<p>Use as spacing between data accessed by different lcores, to prevent cache thrashing on hardware with speculative prefetching.</p>

<p>Note: Although <b>COUNTER</b> would be better for uniqueness, it is not yet (March 2026) part of the C standard, so compilation would fail when building in pedantic mode.</p>
<p>Definition at line <b>759</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_MIN( a, b)</h3>
<p><b>Value:</b></p>
<pre>    __extension__ ({ \
        typeof (a) _a = (a); \
        typeof (b) _b = (b); \
        _a &lt; _b ? _a : _b; \
    })</pre>

<p>Macro to return the minimum of two numbers</p>
<p>Definition at line <b>799</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_MIN_T( a, b, t)</h3>
<p><b>Value:</b></p>
<pre>    ((t)(a) &lt; (t)(b) ? (t)(a) : (t)(b))</pre>

<p>Macro to return the minimum of two numbers</p>

<p>As opposed to RTE_MIN, it does not use temporary variables so it is not safe if a or b is an expression. Yet it is guaranteed to be constant for use in static_assert().</p>
<p>Definition at line <b>813</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_MAX( a, b)</h3>
<p><b>Value:</b></p>
<pre>    __extension__ ({ \
        typeof (a) _a = (a); \
        typeof (b) _b = (b); \
        _a &gt; _b ? _a : _b; \
    })</pre>

<p>Macro to return the maximum of two numbers</p>
<p>Definition at line <b>819</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_MAX_T( a, b, t)</h3>
<p><b>Value:</b></p>
<pre>    ((t)(a) &gt; (t)(b) ? (t)(a) : (t)(b))</pre>

<p>Macro to return the maximum of two numbers</p>

<p>As opposed to RTE_MAX, it does not use temporary variables so it is not safe if a or b is an expression. Yet it is guaranteed to be constant for use in static_assert().</p>
<p>Definition at line <b>833</b> of file <b>rte_common.h</b>.</p> <h3>#define offsetof( TYPE, MEMBER)</h3>
<p><b>Value:</b></p>
<pre>__builtin_offsetof (TYPE, MEMBER)</pre>

<p>Return the offset of a field in a structure.</p>
<p>Definition at line <b>840</b> of file <b>rte_common.h</b>.</p> <h3>#define container_of( ptr, type, member)</h3>
<p><b>Value:</b></p>
<pre>            __extension__ ({        \
            const typeof(((type *)0)-&gt;member) *_ptr = (ptr); \
            __rte_unused type *_target_ptr =    \
                (type *)(ptr);              \
            (type *)(((uintptr_t)_ptr) - offsetof(type, member)); \
        })</pre>

<p>Return pointer to the wrapping struct instance.</p>

<p>Example:</p>

<p>struct wrapper { ... struct child c; ... };</p>

<p>struct child *x = obtain(...); struct wrapper *w = <b>container_of(x, struct wrapper, c)</b>;</p>
<p>Definition at line <b>862</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_SWAP( a, b)</h3>
<p><b>Value:</b></p>
<pre>    __extension__ ({ \
        typeof (a) _a = a; \
        a = b; \
        b = _a; \
    })</pre>

<p>Swap two variables.</p>
<p>Definition at line <b>872</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_SIZEOF_FIELD( type, field)</h3>
<p><b>Value:</b></p>
<pre>(sizeof(((type *)0)-&gt;field))</pre>

<p>Get the size of a field in a structure.</p>

<p><b>Parameters</b></p>
<p><i>type</i> The type of the structure.
<br/>
<i>field</i> The field in the structure.</p>
<p><b>Returns</b></p>
<p>The size of the field in the structure, in bytes.</p>
<p>Definition at line <b>889</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_STR( x)</h3>
<p><b>Value:</b></p>
<pre>_RTE_STR(x)</pre>

<p>Take a macro value and get a string version of it</p>
<p>Definition at line <b>893</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_FMT( fmt, ...)</h3>
<p><b>Value:</b></p>
<pre>fmt &quot;%.0s&quot;, __VA_ARGS__ &quot;&quot;</pre>

<p>ISO C helpers to modify format strings using variadic macros. This is a replacement for the &quot;, ## __VA_ARGS__&quot; GNU extension. An empty s argument is appended to avoid a dangling comma.</p>
<p>Definition at line <b>900</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_LEN2MASK( ln, tp)</h3>
<p><b>Value:</b></p>
<pre>    ((tp)((uint64_t)-1 &gt;&gt; (sizeof(uint64_t) * CHAR_BIT - (ln))))</pre>

<p>Mask value of type &quot;tp&quot; for the first &quot;ln&quot; bit set.</p>
<p>Definition at line <b>905</b> of file <b>rte_common.h</b>.</p> <h3>#define RTE_DIM( a)</h3>
<p><b>Value:</b></p>
<pre>(sizeof (a) / sizeof ((a)[0]))</pre>

<p>Number of elements in the array.</p>
<p>Definition at line <b>909</b> of file <b>rte_common.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> uint64_t <b>phys_addr_t</b></h3>
<p>Physical address</p>
<p>Definition at line <b>764</b> of file <b>rte_common.h</b>.</p> <h3><b>typedef</b> uint64_t <b>rte_iova_t</b></h3>
<p>IO virtual address type. When the physical addressing mode (IOVA as PA) is in use, the translation from an IO virtual address (IOVA) to a physical address is a direct mapping, i.e. the same value. Otherwise, in virtual mode (IOVA as VA), an IOMMU may do the translation.</p>
<p>Definition at line <b>774</b> of file <b>rte_common.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_is_aligned (const void *const <b>__rte_restrict</b> ptr, const unsigned int align) [inline], [static]</h3>
<p>Checks if a pointer is aligned to a given power-of-two value</p>

<p><b>Parameters</b></p>
<p><i>ptr</i> The pointer whose alignment is to be checked
<br/>
<i>align</i> The power-of-two value to which the ptr should be aligned</p>
<p><b>Returns</b></p>
<p><a href="/docs/linux/man/1-true/">True</a>(1) where the pointer is correctly aligned, false(0) otherwise</p>
<p>Definition at line <b>698</b> of file <b>rte_common.h</b>.</p> <h3>uint64_t rte_str_to_size (const char * str)</h3>
<p>Converts a numeric string to the equivalent uint64_t value. As well as straight number conversion, also recognises the suffixes k, m and g for kilobytes, megabytes and gigabytes respectively.</p>

<p>If a negative number is passed in i.e. a string with the first non-black character being &quot;-&quot;, zero is returned. Zero is also returned in the case of an error with the strtoull call in the function.</p>

<p><b>Parameters</b></p>
<p><i>str</i> String containing number to convert.</p>
<p><b>Returns</b></p>
<p>Number.</p> <h3>__rte_experimental char * rte_size_to_str (char * buf, int buf_size, uint64_t count, bool use_iec, const char * unit)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Converts the uint64_t value provided to a human-readable string. It null-terminates the string, truncating the data if needed. An optional unit (like &quot;B&quot;) can be provided as a string. It will be appended to the number, and a space will be inserted before the unit if needed.</p>

<p>Sample outputs: (1) &quot;use_iec&quot; disabled, (2) &quot;use_iec&quot; enabled, (3) &quot;use_iec&quot; enabled and &quot;B&quot; as unit. 0 : &quot;0&quot;, &quot;0&quot;, &quot;0 B&quot; 700 : &quot;700&quot;, &quot;700&quot;, &quot;700 B&quot; 1000 : &quot;1.00 k&quot;, &quot;1000&quot;, &quot;1000 B&quot; 1024 : &quot;1.02 k&quot;, &quot;1.00 ki&quot;, &quot;1.00 kiB&quot; 21474836480 : &quot;21.5 G&quot;, &quot;20.0 Gi&quot;, &quot;20.0 GiB&quot; 109951162777600 : &quot;110 T&quot;, &quot;100 Ti&quot;, &quot;100 TiB&quot;</p>

<p><b>Parameters</b></p>
<p><i>buf</i> Buffer to write the string to.
<br/>
<i>buf_size</i> Size of the buffer.
<br/>
<i>count</i> Number to convert.
<br/>
<i>use_iec</i> If true, use IEC units (1024-based), otherwise use SI units (1000-based).
<br/>
<i>unit</i> Unit to append to the string (Like &quot;B&quot; for bytes). Can be NULL.</p>
<p><b>Returns</b></p>
<p>buf on success, NULL if the buffer is too small.</p> <h3><b>__rte_noreturn</b> void rte_exit (int exit_code, const char * format, ...)</h3>
<p>Function to terminate the application immediately, printing an error message and returning the exit_code back to the shell.</p>

<p>This function never returns</p>

<p><b>Parameters</b></p>
<p><i>exit_code</i> The exit code to be returned by the application
<br/>
<i>format</i> The format string to be used for printing the message. This can include printf format characters which will be expanded using any further parameters to the function.</p> <h2>Variable Documentation</h2> <h3>__extension__ <b>typedef</b> void* RTE_MARKER[0]</h3>
<p>Generic marker for any place in a structure.</p>
<p>Definition at line <b>782</b> of file <b>rte_common.h</b>.</p> <h3>__extension__ <b>typedef</b> uint8_t RTE_MARKER8[0]</h3>
<p>Marker for 1B alignment in a structure.</p>
<p>Definition at line <b>784</b> of file <b>rte_common.h</b>.</p> <h3>__extension__ <b>typedef</b> uint16_t RTE_MARKER16[0]</h3>
<p>Marker for 2B alignment in a structure.</p>
<p>Definition at line <b>786</b> of file <b>rte_common.h</b>.</p> <h3>__extension__ <b>typedef</b> uint32_t RTE_MARKER32[0]</h3>
<p>Marker for 4B alignment in a structure.</p>
<p>Definition at line <b>788</b> of file <b>rte_common.h</b>.</p> <h3>__extension__ <b>typedef</b> uint64_t RTE_MARKER64[0]</h3>
<p>Marker for 8B alignment in a structure.</p>
<p>Definition at line <b>790</b> of file <b>rte_common.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
