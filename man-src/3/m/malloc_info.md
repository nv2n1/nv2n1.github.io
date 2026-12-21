---

title: "malloc_info(3)"
name: "malloc_info"
section: "3"
letter: "m"
url: "/docs/linux/man/3-malloc_info/"
description: "malloc_info – export malloc state to a stream"
---

<p>malloc_info – export malloc state to a stream</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;malloc.h&gt;
int malloc_info(int options, FILE *stream);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>malloc_info</b>() function exports an XML string that describes the current state of the memory-allocation implementation in the caller. The string is printed on the file stream <i>stream</i>. The exported string includes information about all arenas (see <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)).</p>
<p>As currently implemented, <i>options</i> must be zero.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>malloc_info</b>() returns 0. On failure, it returns -1, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>options</i> was nonzero.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>malloc_info ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.10.</p> <h2>NOTES</h2>
<p>The memory-allocation information is provided as an XML string (rather than a C structure) because the information may change over time (according to changes in the underlying implementation). The output XML string includes a version field.</p>
<p>The <b>open_memstream</b>(3) function can be used to send the output of <b>malloc_info</b>() directly into a buffer in memory, rather than to a file.</p>
<p>The <b>malloc_info</b>() function is designed to address deficiencies in <b><a href="/docs/linux/man/3-malloc_stats/">malloc_stats</a></b>(3) and <b><a href="/docs/linux/man/3-mallinfo/">mallinfo</a></b>(3).</p> <h2>EXAMPLES</h2>
<p>The program below takes up to four command-line arguments, of which the first three are mandatory. The first argument specifies the number of threads that the program should create. All of the threads, including the main thread, allocate the number of blocks of memory specified by the second argument. The third argument controls the size of the blocks to be allocated. The main thread creates blocks of this size, the second thread created by the program allocates blocks of twice this size, the third thread allocates blocks of three times this size, and so on.</p>
<p>The program calls <b>malloc_info</b>() twice to display the memory-allocation state. The first call takes place before any threads are created or memory allocated. The second call is performed after all threads have allocated memory.</p>
<p>In the following example, the command-line arguments specify the creation of one additional thread, and both the main thread and the additional thread allocate 10000 blocks of memory. After the blocks of memory have been allocated, <b>malloc_info</b>() shows the state of two allocation arenas.</p>

<pre>$ <b>getconf GNU_LIBC_VERSION</b>
glibc 2.13
$ <b>./a.out 1 10000 100</b>
============ Before allocating blocks ============
&lt;malloc version=&quot;1&quot;&gt;
&lt;heap nr=&quot;0&quot;&gt;
&lt;sizes&gt;
&lt;/sizes&gt;
&lt;total type=&quot;fast&quot; count=&quot;0&quot; size=&quot;0&quot;/&gt;
&lt;total type=&quot;rest&quot; count=&quot;0&quot; size=&quot;0&quot;/&gt;
&lt;system type=&quot;current&quot; size=&quot;135168&quot;/&gt;
&lt;system type=&quot;max&quot; size=&quot;135168&quot;/&gt;
&lt;aspace type=&quot;total&quot; size=&quot;135168&quot;/&gt;
&lt;aspace type=&quot;mprotect&quot; size=&quot;135168&quot;/&gt;
&lt;/heap&gt;
&lt;total type=&quot;fast&quot; count=&quot;0&quot; size=&quot;0&quot;/&gt;
&lt;total type=&quot;rest&quot; count=&quot;0&quot; size=&quot;0&quot;/&gt;
&lt;system type=&quot;current&quot; size=&quot;135168&quot;/&gt;
&lt;system type=&quot;max&quot; size=&quot;135168&quot;/&gt;
&lt;aspace type=&quot;total&quot; size=&quot;135168&quot;/&gt;
&lt;aspace type=&quot;mprotect&quot; size=&quot;135168&quot;/&gt;
&lt;/malloc&gt;
============ After allocating blocks ============
&lt;malloc version=&quot;1&quot;&gt;
&lt;heap nr=&quot;0&quot;&gt;
&lt;sizes&gt;
&lt;/sizes&gt;
&lt;total type=&quot;fast&quot; count=&quot;0&quot; size=&quot;0&quot;/&gt;
&lt;total type=&quot;rest&quot; count=&quot;0&quot; size=&quot;0&quot;/&gt;
&lt;system type=&quot;current&quot; size=&quot;1081344&quot;/&gt;
&lt;system type=&quot;max&quot; size=&quot;1081344&quot;/&gt;
&lt;aspace type=&quot;total&quot; size=&quot;1081344&quot;/&gt;
&lt;aspace type=&quot;mprotect&quot; size=&quot;1081344&quot;/&gt;
&lt;/heap&gt;
&lt;heap nr=&quot;1&quot;&gt;
&lt;sizes&gt;
&lt;/sizes&gt;
&lt;total type=&quot;fast&quot; count=&quot;0&quot; size=&quot;0&quot;/&gt;
&lt;total type=&quot;rest&quot; count=&quot;0&quot; size=&quot;0&quot;/&gt;
&lt;system type=&quot;current&quot; size=&quot;1032192&quot;/&gt;
&lt;system type=&quot;max&quot; size=&quot;1032192&quot;/&gt;
&lt;aspace type=&quot;total&quot; size=&quot;1032192&quot;/&gt;
&lt;aspace type=&quot;mprotect&quot; size=&quot;1032192&quot;/&gt;
&lt;/heap&gt;
&lt;total type=&quot;fast&quot; count=&quot;0&quot; size=&quot;0&quot;/&gt;
&lt;total type=&quot;rest&quot; count=&quot;0&quot; size=&quot;0&quot;/&gt;
&lt;system type=&quot;current&quot; size=&quot;2113536&quot;/&gt;
&lt;system type=&quot;max&quot; size=&quot;2113536&quot;/&gt;
&lt;aspace type=&quot;total&quot; size=&quot;2113536&quot;/&gt;
&lt;aspace type=&quot;mprotect&quot; size=&quot;2113536&quot;/&gt;
&lt;/malloc&gt;
</pre><h3>Program source</h3>
<pre>#include &lt;err.h&gt;
#include &lt;errno.h&gt;
#include &lt;malloc.h&gt;
#include &lt;pthread.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
static size_t        blockSize;
static size_t        numThreads;
static unsigned int  numBlocks;
static void *
thread_func(void *arg)
{
    int tn = (int) arg;
    /* The multiplier '(2 + tn)' ensures that each thread (including
       the main thread) allocates a different amount of memory.  */
    for (unsigned int j = 0; j &lt; numBlocks; j++)
        if (malloc(blockSize * (2 + tn)) == NULL)
            err(EXIT_FAILURE, &quot;malloc-thread&quot;);
    sleep(100);         /* Sleep until main thread terminates.  */
    return NULL;
}
int
main(int argc, char *argv[])
{
    int        sleepTime;
    pthread_t  *thr;
    if (argc &lt; 4) {
        fprintf(stderr,
                &quot;%s num-threads num-blocks block-size [sleep-time]\n&quot;,
                argv[0]);
        exit(EXIT_FAILURE);
    }
    numThreads = atoi(argv[1]);
    numBlocks = atoi(argv[2]);
    blockSize = atoi(argv[3]);
    sleepTime = (argc &gt; 4) ? atoi(argv[4]) : 0;
    thr = calloc(numThreads, sizeof(*thr));
    if (thr == NULL)
        err(EXIT_FAILURE, &quot;calloc&quot;);
    printf(&quot;============ Before allocating blocks ============\n&quot;);
    malloc_info(0, stdout);
    /* Create threads that allocate different amounts of memory.  */
    for (size_t tn = 0; tn &lt; numThreads; tn++) {
        errno = pthread_create(&amp;thr[tn], NULL, thread_func,
                               (void *) tn);
        if (errno != 0)
            err(EXIT_FAILURE, &quot;pthread_create&quot;);
        /* If we add a sleep interval after the start-up of each
           thread, the threads likely won't contend for malloc
           mutexes, and therefore additional arenas won't be
           allocated (see malloc(3)).  */
        if (sleepTime &gt; 0)
            sleep(sleepTime);
    }
    /* The main thread also allocates some memory.  */
    for (unsigned int j = 0; j &lt; numBlocks; j++)
        if (malloc(blockSize) == NULL)
            err(EXIT_FAILURE, &quot;malloc&quot;);
    sleep(2);           /* Give all threads a chance to
                           complete allocations.  */
    printf(&quot;\n============ After allocating blocks ============\n&quot;);
    malloc_info(0, stdout);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mallinfo/">mallinfo</a></b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-malloc_stats/">malloc_stats</a></b>(3), <b><a href="/docs/linux/man/3-mallopt/">mallopt</a></b>(3), <b>open_memstream</b>(3)</p>
