---
title: "cpu_alloc_size(3)"
name: "cpu_alloc_size"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpu_alloc_size/"
description: "CPU_SET, CPU_CLR, CPU_ISSET, CPU_ZERO, CPU_COUNT, CPU_AND, CPU_OR, CPU_XOR, CPU_EQUAL, CPU_ALLOC, CPU_ALLOC_SIZE, CPU_FREE, CPU_SET_S, CPU_CLR_S, CPU_ISSET_S, CPU_ZERO_S, CPU_COUNT_S, CPU_AND_S, CPU_OR_S, CPU_XOR_S, CPU_EQUAL_S – macros for manipulating CPU sets"
---

<p>CPU_SET, CPU_CLR, CPU_ISSET, CPU_ZERO, CPU_COUNT, CPU_AND, CPU_OR, CPU_XOR, CPU_EQUAL, CPU_ALLOC, CPU_ALLOC_SIZE, CPU_FREE, CPU_SET_S, CPU_CLR_S, CPU_ISSET_S, CPU_ZERO_S, CPU_COUNT_S, CPU_AND_S, CPU_OR_S, CPU_XOR_S, CPU_EQUAL_S - macros for manipulating CPU sets</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;sched.h&gt;
void CPU_ZERO(cpu_set_t *set);
void CPU_SET(int cpu, cpu_set_t *set);
void CPU_CLR(int cpu, cpu_set_t *set);
int  CPU_ISSET(int cpu, cpu_set_t *set);
int  CPU_COUNT(cpu_set_t *set);
void CPU_AND(cpu_set_t *destset,
             cpu_set_t *srcset1, cpu_set_t *srcset2);
void CPU_OR(cpu_set_t *destset,
             cpu_set_t *srcset1, cpu_set_t *srcset2);
void CPU_XOR(cpu_set_t *destset,
             cpu_set_t *srcset1, cpu_set_t *srcset2);
int  CPU_EQUAL(cpu_set_t *set1, cpu_set_t *set2);
cpu_set_t *CPU_ALLOC(int num_cpus);
void CPU_FREE(cpu_set_t *set);
size_t CPU_ALLOC_SIZE(int num_cpus);
void CPU_ZERO_S(size_t setsize, cpu_set_t *set);
void CPU_SET_S(int cpu, size_t setsize, cpu_set_t *set);
void CPU_CLR_S(int cpu, size_t setsize, cpu_set_t *set);
int  CPU_ISSET_S(int cpu, size_t setsize, cpu_set_t *set);
int  CPU_COUNT_S(size_t setsize, cpu_set_t *set);
void CPU_AND_S(size_t setsize, cpu_set_t *destset,
             cpu_set_t *srcset1, cpu_set_t *srcset2);
void CPU_OR_S(size_t setsize, cpu_set_t *destset,
             cpu_set_t *srcset1, cpu_set_t *srcset2);
void CPU_XOR_S(size_t setsize, cpu_set_t *destset,
             cpu_set_t *srcset1, cpu_set_t *srcset2);
int  CPU_EQUAL_S(size_t setsize, cpu_set_t *set1, cpu_set_t *set2);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>cpu_set_t</i> data structure represents a set of CPUs. CPU sets are used by <b><a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a></b>(2) and similar interfaces.</p>
<p>The <i>cpu_set_t</i> data type is implemented as a bit mask. However, the data structure should be treated as opaque: all manipulation of CPU sets should be done via the macros described in this page.</p>
<p>The following macros are provided to operate on the CPU set <i>set</i>:</p>
<dl> 
<dt><b>CPU_ZERO</b>()</dt> 
<dd>Clears <i>set</i>, so that it contains no CPUs.</dd> 
<dt><b>CPU_SET</b>()</dt> 
<dd>Add CPU <i>cpu</i> to <i>set</i>.</dd> 
<dt><b>CPU_CLR</b>()</dt> 
<dd>Remove CPU <i>cpu</i> from <i>set</i>.</dd> 
<dt><b>CPU_ISSET</b>()</dt> 
<dd>Test to see if CPU <i>cpu</i> is a member of <i>set</i>.</dd> 
<dt><b>CPU_COUNT</b>()</dt> 
<dd>Return the number of CPUs in <i>set</i>.</dd>
</dl>
<p>Where a <i>cpu</i> argument is specified, it should not produce side effects, since the above macros may evaluate the argument more than once.</p>
<p>The first CPU on the system corresponds to a <i>cpu</i> value of 0, the next CPU corresponds to a <i>cpu</i> value of 1, and so on. No assumptions should be made about particular CPUs being available, or the set of CPUs being contiguous, since CPUs can be taken offline dynamically or be otherwise absent. The constant <b>CPU_SETSIZE</b> (currently 1024) specifies a value one greater than the maximum CPU number that can be stored in <i>cpu_set_t</i>.</p>
<p>The following macros perform logical operations on CPU sets:</p>
<dl> 
<dt><b>CPU_AND</b>()</dt> 
<dd>Store the intersection of the sets <i>srcset1</i> and <i>srcset2</i> in <i>destset</i> (which may be one of the source sets).</dd> 
<dt><b>CPU_OR</b>()</dt> 
<dd>Store the union of the sets <i>srcset1</i> and <i>srcset2</i> in <i>destset</i> (which may be one of the source sets).</dd> 
<dt><b>CPU_XOR</b>()</dt> 
<dd>Store the XOR of the sets <i>srcset1</i> and <i>srcset2</i> in <i>destset</i> (which may be one of the source sets). The XOR means the set of CPUs that are in either <i>srcset1</i> or <i>srcset2</i>, but not both.</dd> 
<dt><b>CPU_EQUAL</b>()</dt> 
<dd>Test whether two CPU set contain exactly the same CPUs.</dd>
</dl> <h3>Dynamically sized CPU sets</h3>
<p>Because some applications may require the ability to dynamically size CPU sets (e.g., to allocate sets larger than that defined by the standard <i>cpu_set_t</i> data type), glibc nowadays provides a set of macros to support this.</p>
<p>The following macros are used to allocate and deallocate CPU sets:</p>
<dl> 
<dt><b>CPU_ALLOC</b>()</dt> 
<dd>Allocate a CPU set large enough to hold CPUs in the range 0 to <i>num_cpus-1</i>.</dd> 
<dt><b>CPU_ALLOC_SIZE</b>()</dt> 
<dd>Return the size in bytes of the CPU set that would be needed to hold CPUs in the range 0 to <i>num_cpus-1</i>. This macro provides the value that can be used for the <i>setsize</i> argument in the <b>CPU_*_S</b>() macros described below.</dd> 
<dt><b>CPU_FREE</b>()</dt> 
<dd>Free a CPU set previously allocated by <b>CPU_ALLOC</b>().</dd>
</dl>
<p>The macros whose names end with &quot;_S&quot; are the analogs of the similarly named macros without the suffix. These macros perform the same tasks as their analogs, but operate on the dynamically allocated CPU set(s) whose size is <i>setsize</i> bytes.</p> <h2>RETURN VALUE</h2>
<p><b>CPU_ISSET</b>() and <b>CPU_ISSET_S</b>() return nonzero if <i>cpu</i> is in <i>set</i>; otherwise, it returns 0.</p>
<p><b>CPU_COUNT</b>() and <b>CPU_COUNT_S</b>() return the number of CPUs in <i>set</i>.</p>
<p><b>CPU_EQUAL</b>() and <b>CPU_EQUAL_S</b>() return nonzero if the two CPU sets are equal; otherwise, they return 0.</p>
<p><b>CPU_ALLOC</b>() returns a pointer on success, or NULL on failure. (Errors are as for <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3).)</p>
<p><b>CPU_ALLOC_SIZE</b>() returns the number of bytes required to store a CPU set of the specified cardinality.</p>
<p>The other functions do not return a value.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>The <b>CPU_ZERO</b>(), <b>CPU_SET</b>(), <b>CPU_CLR</b>(), and <b>CPU_ISSET</b>() macros were added in glibc 2.3.3.</p>
<p><b>CPU_COUNT</b>() first appeared in glibc 2.6.</p>
<p><b>CPU_AND</b>(), <b>CPU_OR</b>(), <b>CPU_XOR</b>(), <b>CPU_EQUAL</b>(), <b>CPU_ALLOC</b>(), <b>CPU_ALLOC_SIZE</b>(), <b>CPU_FREE</b>(), <b>CPU_ZERO_S</b>(), <b>CPU_SET_S</b>(), <b>CPU_CLR_S</b>(), <b>CPU_ISSET_S</b>(), <b>CPU_AND_S</b>(), <b>CPU_OR_S</b>(), <b>CPU_XOR_S</b>(), and <b>CPU_EQUAL_S</b>() first appeared in glibc 2.7.</p> <h2>NOTES</h2>
<p>To duplicate a CPU set, use <b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3).</p>
<p>Since CPU sets are bit masks allocated in units of long words, the actual number of CPUs in a dynamically allocated CPU set will be rounded up to the next multiple of <i>sizeof(unsigned long)</i>. An application should consider the contents of these extra bits to be undefined.</p>
<p>Notwithstanding the similarity in the names, note that the constant <b>CPU_SETSIZE</b> indicates the number of CPUs in the <i>cpu_set_t</i> data type (thus, it is effectively a count of the bits in the bit mask), while the <i>setsize</i> argument of the <b>CPU_*_S</b>() macros is a size in bytes.</p>
<p>The data types for arguments and return values shown in the SYNOPSIS are hints what about is expected in each case. However, since these interfaces are implemented as macros, the compiler won't necessarily catch all type errors if you violate the suggestions.</p> <h2>BUGS</h2>
<p>On 32-bit platforms with glibc 2.8 and earlier, <b>CPU_ALLOC</b>() allocates twice as much space as is required, and <b>CPU_ALLOC_SIZE</b>() returns a value twice as large as it should. This bug should not affect the semantics of a program, but does result in wasted memory and less efficient operation of the macros that operate on dynamically allocated CPU sets. These bugs are fixed in glibc 2.9.</p> <h2>EXAMPLES</h2>
<p>The following program demonstrates the use of some of the macros used for dynamically allocated CPU sets.</p>

<pre>#define _GNU_SOURCE
#include &lt;sched.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
#include &lt;assert.h&gt;
int
main(int argc, char *argv[])
{
    cpu_set_t *cpusetp;
    size_t size, num_cpus;
    if (argc &lt; 2) {
        fprintf(stderr, &quot;Usage: %s &lt;num-cpus&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    num_cpus = atoi(argv[1]);
    cpusetp = CPU_ALLOC(num_cpus);
    if (cpusetp == NULL) {
        perror(&quot;CPU_ALLOC&quot;);
        exit(EXIT_FAILURE);
    }
    size = CPU_ALLOC_SIZE(num_cpus);
    CPU_ZERO_S(size, cpusetp);
    for (size_t cpu = 0; cpu &lt; num_cpus; cpu += 2)
        CPU_SET_S(cpu, size, cpusetp);
    printf(&quot;CPU_COUNT() of set:    %d\n&quot;, CPU_COUNT_S(size, cpusetp));
    CPU_FREE(cpusetp);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a></b>(2), <b><a href="/docs/linux/man/3-pthread_attr_setaffinity_np/">pthread_attr_setaffinity_np</a></b>(3), <b><a href="/docs/linux/man/3-pthread_setaffinity_np/">pthread_setaffinity_np</a></b>(3), <b><a href="/docs/linux/man/7-cpuset/">cpuset</a></b>(7)</p>
