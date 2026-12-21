---

title: "memusage(1)"
name: "memusage"
section: "1"
letter: "m"
url: "/docs/linux/man/1-memusage/"
description: "memusage – profile memory usage of a program"
---

<p>memusage – profile memory usage of a program</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>memusage</code></td> <td>[<i>option</i> ...] <i>program</i> [<i>programoption</i> ...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>memusage</b> is a <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1) script which profiles memory usage of the program, <i>program</i>. It preloads the <b>libmemusage.so</b> library into the caller's environment (via the <b>LD_PRELOAD</b> environment variable; see <b>ld.so</b>(8)). The <b>libmemusage.so</b> library traces memory allocation by intercepting calls to <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-calloc/">calloc</a></b>(3), <b><a href="/docs/linux/man/3-free/">free</a></b>(3), and <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3); optionally, calls to <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-mremap/">mremap</a></b>(2), and <b><a href="/docs/linux/man/2-munmap/">munmap</a></b>(2) can also be intercepted.</p>
<p><b>memusage</b> can output the collected data in textual form, or it can use <b><a href="/docs/linux/man/1-memusagestat/">memusagestat</a></b>(1) (see the <b>-p</b> option, below) to create a PNG file containing graphical representation of the collected data.</p> <h3>Memory usage summary</h3>
<p>The &quot;Memory usage summary&quot; line output by <b>memusage</b> contains three fields:</p> <dl> 
<dt><b>heap total</b></dt> 
<dd>Sum of <i>size</i> arguments of all <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) calls, products of arguments (<i>n</i>*<i>size</i>) of all <b><a href="/docs/linux/man/3-calloc/">calloc</a></b>(3) calls, and sum of <i>length</i> arguments of all <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) calls. In the case of <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3) and <b><a href="/docs/linux/man/2-mremap/">mremap</a></b>(2), if the new size of an allocation is larger than the previous size, the sum of all such differences (new size minus old size) is added.</dd> 
<dt><b>heap peak</b></dt> 
<dd>Maximum of all <i>size</i> arguments of <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), all products of <i>n</i>*<i>size</i> of <b><a href="/docs/linux/man/3-calloc/">calloc</a></b>(3), all <i>size</i> arguments of <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3), <i>length</i> arguments of <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), and <i>new_size</i> arguments of <b><a href="/docs/linux/man/2-mremap/">mremap</a></b>(2).</dd> 
<dt><b>stack peak</b></dt> 
<dd>Before the first call to any monitored function, the stack pointer address (base stack pointer) is saved. After each function call, the actual stack pointer address is read and the difference from the base stack pointer computed. The maximum of these differences is then the stack peak.</dd>
</dl> <p>Immediately following this summary line, a table shows the number calls, total memory allocated or deallocated, and number of failed calls for each intercepted function. For <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3) and <b><a href="/docs/linux/man/2-mremap/">mremap</a></b>(2), the additional field &quot;nomove&quot; shows reallocations that changed the address of a block, and the additional &quot;dec&quot; field shows reallocations that decreased the size of the block. For <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3), the additional field &quot;free&quot; shows reallocations that caused a block to be freed (i.e., the reallocated size was 0).</p>
<p>The &quot;realloc/total memory&quot; of the table output by <b>memusage</b> does not reflect cases where <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3) is used to reallocate a block of memory to have a smaller size than previously. This can cause sum of all &quot;total memory&quot; cells (excluding &quot;free&quot;) to be larger than the &quot;free/total memory&quot; cell.</p> <h3>Histogram for block sizes</h3>
<p>The &quot;Histogram for block sizes&quot; provides a breakdown of memory allocations into various bucket sizes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n </b><i>name</i></dt> 
 
<dt><b>--progname=</b><i>name</i></dt> 
<dd>Name of the program file to profile.</dd> 
<dt><b>-p </b><i>file</i></dt> 
 
<dt><b>--png=</b><i>file</i></dt> 
<dd>Generate PNG graphic and store it in <i>file</i>.</dd> 
<dt><b>-d </b><i>file</i></dt> 
 
<dt><b>--data=</b><i>file</i></dt> 
<dd>Generate binary data file and store it in <i>file</i>.</dd> 
<dt><b>-u</b></dt> 
 
<dt><b>--unbuffered</b></dt> 
<dd>Do not buffer output.</dd> 
<dt><b>-b </b><i>size</i></dt> 
 
<dt><b>--buffer=</b><i>size</i></dt> 
<dd>Collect <i>size</i> entries before writing them out.</dd> 
<dt><b>--no-timer</b></dt> 
<dd>Disable timer-based (<b>SIGPROF</b>) sampling of stack pointer value.</dd> 
<dt><b>-m</b></dt> 
 
<dt><b>--mmap</b></dt> 
<dd>Also trace <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-mremap/">mremap</a></b>(2), and <b><a href="/docs/linux/man/2-munmap/">munmap</a></b>(2).</dd> 
<dt><b>-?</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Print help and exit.</dd> 
<dt><b>--usage</b></dt> 
<dd>Print a short usage message and exit.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Print version information and exit.</dd> 
<dt>The following options apply only when generating graphical output:</dt> 
 
<dt><b>-t</b></dt> 
 
<dt><b>--time-based</b></dt> 
<dd>Use time (rather than number of function calls) as the scale for the X axis.</dd> 
<dt><b>-T</b></dt> 
 
<dt><b>--total</b></dt> 
<dd>Also draw a graph of total memory use.</dd> 
<dt><b>--title=</b><i>name</i></dt> 
<dd>Use <i>name</i> as the title of the graph.</dd> 
<dt><b>-x </b><i>size</i></dt> 
 
<dt><b>--x-size=</b><i>size</i></dt> 
<dd>Make the graph <i>size</i> pixels wide.</dd> 
<dt><b>-y </b><i>size</i></dt> 
 
<dt><b>--y-size=</b><i>size</i></dt> 
<dd>Make the graph <i>size</i> pixels high.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status of <b>memusage</b> is equal to the exit status of the profiled program.</p> <h2>BUGS</h2>
<p>To report bugs, see <a href="http://www.gnu.org/software/libc/bugs.html">http://www.gnu.org/software/libc/bugs.html</a></p> <h2>EXAMPLES</h2>
<p>Below is a simple program that reallocates a block of memory in cycles that rise to a peak before then cyclically reallocating the memory in smaller blocks that return to zero. After compiling the program and running the following commands, a graph of the memory usage of the program can be found in the file <i>memusage.png</i>:</p>

<pre>$<b> memusage --data=memusage.dat ./a.out</b>;
...
Memory usage summary: heap total: 45200, heap peak: 6440, stack peak: 224
        total calls  total memory  failed calls
 malloc|         1           400             0
realloc|        40         44800             0  (nomove:40, dec:19, free:0)
 calloc|         0             0             0
   free|         1           440
Histogram for block sizes:
  192-207             1   2% ================
...
 2192-2207            1   2% ================
 2240-2255            2   4% =================================
 2832-2847            2   4% =================================
 3440-3455            2   4% =================================
 4032-4047            2   4% =================================
 4640-4655            2   4% =================================
 5232-5247            2   4% =================================
 5840-5855            2   4% =================================
 6432-6447            1   2% ================
$<b> memusagestat memusage.dat memusage.png</b>;
</pre><h3>Program source</h3>
<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#define CYCLES 20
int
main(int argc, char *argv[])
{
    int i, j;
    size_t size;
    int *p;
    size = sizeof(*p) * 100;
    printf(&quot;malloc: %zu\n&quot;, size);
    p = malloc(size);
    for (i = 0; i &lt; CYCLES; i++) {
        if (i &lt; CYCLES / 2)
            j = i;
        else
            j--;
        size = sizeof(*p) * (j * 50 + 110);
        printf(&quot;realloc: %zu\n&quot;, size);
        p = realloc(p, size);
        size = sizeof(*p) * ((j + 1) * 150 + 110);
        printf(&quot;realloc: %zu\n&quot;, size);
        p = realloc(p, size);
    }
    free(p);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memusagestat/">memusagestat</a></b>(1), <b><a href="/docs/linux/man/1-mtrace/">mtrace</a></b>(1), <b>ld.so</b>(8)</p>
