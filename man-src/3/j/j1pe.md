---
title: "J1PE(3)"
name: "j1pe"
section: "3"
letter: "j"
url: "/docs/linux/man/3-j1pe/"
description: "Judy – C library functions for creating and accessing dynamic arrays"
---

<p>Judy – C library functions for creating and accessing dynamic arrays</p> <h2>SYNOPSIS</h2>
<pre><code>Judy1  - maps an Index (word) to a bit
JudyL  - maps an Index (word) to a Value (word/pointer)
JudySL - maps an Index (null terminated string) to a Value
JudyHS - maps an Index (array-of-bytes) of Length to a Value</code></pre><h2>DESCRIPTION</h2>
<p>The Judy family of functions supports fully dynamic arrays. These arrays may be indexed by a 32- or 64-bit word (depending on processor word size), a null terminated string or an array-of-bytes plus length. A dynamic array (sparsely populated) can also be thought of as a <i>mapping function</i> or <i>associative memory</i>.</p>
<p>A <b>Word_t</b> is a <i>typedef unsigned long int </i> in <b>Judy.h</b> and must be the same size as <i>sizeof(void *)</i> I.E. a pointer.</p>
<p><b>Judy1</b> functions: <b>Index</b> is a <b>Word_t</b> and <b>Value</b> is just a <b>bit</b> or simply a flag that <b>Index</b> is present or missing from the array. This can be thought of as a huge bitmap.</p>
<p><b>JudyL</b> functions: <b>Index</b> is a <b>Word_t</b> and <b>Value</b> is a <b>Word_t</b>. This makes <b>JudyL</b> a pure word-to-word/pointer mapper. <b>JudySL</b> and <b>JudyHL</b> are based on this property of <b>JudyL</b>.</p>
<p><b>JudySL</b> functions: <b>Index</b> is a null-terminated string and <b>Value</b> is a <b>Word_t</b>.</p>
<p><b>JudyHS</b> functions: <b>Index</b> is an array-of-bytes of length: <b>Length</b>. <b>Value</b> is a <b>Word_t</b>. This new addition (May 2004) to Judy is a hybird using the best features of hashing and Judy methods. The author believes <b>JudyHS</b> is a good replacement for a hashing method when resizing the hash table is done during population growth. A correctly tuned hash method with a <b>static</b> hash table size and population is unbeatable for speed. However, <b>JudyHS</b> will perform better than a hashing method with smaller and larger populations than the optimum hash table size. <b>JudyHS</b> does not have a degenerate performance case where knowledge of the hash algorithm can be exploited. (I.E. JudyHS does not use a linked list to handle hash collisions, it uses a tree of <b>JudyL</b> arrays and a virtual hash table size of 4 billion).</p>
<p>Judy arrays are both <b>speed-</b> -efficient<b>, with no</b> <b>tuning or configuration required, across a wide range of index set types</b> <b>(sequential, periodic, clustered, random). Judy's speed and memory</b> <b>usage are typically better than other data storage models such as</b> <b>skiplists, linked lists, binary, ternary, b-trees, or even hashing, and</b> <b>improves with very large data sets.</b></p>
<p>A Judy array is created merely by defining a null pointer and then storing (inserting) the first element into the array under that pointer. The memory used by a Judy array is nearly proportional to the population (number of elements).</p>
<p>Judy has two Application Program Interfaces (APIs): a C macro interface, and a function call interface. Because the macro forms are sometimes faster and have a simpler error handling interface than the equivalent functions, they are the preferred way of using the Judy functions.</p>
<p>Since an initial (empty) Judy array is represented by a null pointer, it is possible to construct an array of Judy arrays. In other words, a Judy array's <b>Values</b> (except Judy1) can be pointers to other Judy arrays. This makes it very simple to construct an array with an arbitrary number of dimensions or <b>Index</b> sizes. (JudySL and JudyHS are implemented using JudyL this way).</p> <h2>A 10 MINUTE TECHNICAL DESCRIPTION</h2>
<p>may be found at <i>http://judy.sourceforge.net/downloads/10minutes.htm</i></p> <h2>A 3 HOUR TECHNICAL DESCRIPTION (out of date and a bit corny)</h2>
<p>may be found at <i>http://judy.sourceforge.net/application/shop_interm.pdf</i></p> <h2><b>DOWNLOADS</b></h2>
<p>Judy source downloads are available at <i>http://sourceforge.net/projects/judy</i> <br/> Binarys may be built and installed in a minute or two after downloading</p>
<p>For versions including more platforms and/or new features see: <i>http://judy.sourceforge.net/downloads/</i></p> <h2>AUTHOR</h2>
<p>Judy was invented by Doug Baskins (dougbaskins .AT, yahoo.com) and implemented by Hewlett-Packard. (Note: Judy is named for the inventor's sister, after discarding many proposed names.)</p> <h2><b>FILES</b></h2>
<p>Locations of interest include: <br/> <i>http://sourceforge.net/projects/judy</i> -- project downloads <br/> <i>file:/usr/share/doc/Judy/</i> -- for HTML version of man pages. <br/> /usr/share/doc/Judy/demo/ -- demonstration program source files. <br/> The author attempted to write interesting application notes using advanced features of Judy. They may be found at <i>&quot;http://judy.sourceforge.net/application/</i> (Some may be out of date).</p> <h2><b>ERRORS</b></h2>
<p>A lot of thought (and time) went into making error handling in Judy simple, while maintaining flexibility and capability. Error handling is a very boring subject even to write about. So read this short section and use the recommended second method. It generates the fastest code, uses the least amount of memory and requires you to write extra code only for insert/deletes functions. Also it is compatible with the other two methods. This method is for production code that may want to handle <i>malloc()</i> fails differently than the Judy default. If the Judy default method of handling <i>malloc()</i> fails are OK, then use the first method.</p>
<p>There are <i>two (2)</i> categories of Judy error returns, (or for any dynamic ADT):</p>
<p>1) User programming errors (bugs) such as memory corruption or invalid pointers. <br/> 2) Out-of-memory (<i>malloc()</i> failure) with <b>I</b>nsert (<b>S</b>et) or <b>D</b>elete (<b>U</b>nset) when modifying a Judy array. Not all calls to insert and delete call <i>malloc()</i>, so they may succeed even when a call to <i>malloc()</i> would fail. <br/>
</p>
<p>There are roughly <i>three (3)</i> methods of handling errors when using the macros:</p> <h2>1) Default Error Handling Method</h2>
<p>The default is to print error messages to <b>stderr</b>, for example:</p>

<pre>File 'YourCfile.c', line 1234: JudyLIns(), JU_ERRNO_* == 2, ID == 321</pre><p>This indicates that an error occurred in the <b>JudyLIns()</b> function at line 321. Line 1234 is the line in 'YourCfile.c' where the <b>JLI()</b> call failed. JU_ERRNO_* == 2 is equal to JU_ERRNO_NOMEM (as defined in the <b>Judy.h</b> file). The ID number indicates the source line number in the function where the error originated. Your program then terminates with an <i><a href="/docs/linux/man/1-exit/">exit</a>(1);</i>. By default, both categories of Judy error returns are printed this way. (The 'ID == 321' is for die hards that want more detail or for debugging Judy itself.)
</p><h2>2) Disable Macro Error Handling</h2>
<p>When your program is &quot;bug free&quot;, the only errors returned should be <i>malloc()</i> failures. Therefore all error returns can be treated as a <i>malloc()</i> failure. By using the below <b>#define</b>, all error testing and printing is turned off. Additional code needs to be added to the code that can have <i>malloc()</i> failures. Judy was designed to leave the same data in the array before the call if a <i>malloc()</i> fail occurs. (During testing of Judy, we found very few <i>malloc()</i>/OS's that were bug free after a <i>malloc()</i> failure. Sometimes it took weeks to discover because most systems go into a paging frenzy before running out of memory).</p>

<pre>#define JUDYERROR_NOTEST 1</pre><p>(in your program code), or</p>
<pre>cc -DJUDYERROR_NOTEST <i>sourcefile</i> -lJudy</pre><p>(on your command line).</p>
<pre>// This is an example of how to program using method two (2).</pre>
<pre>JLI(PValue, PLArray, Index);
if (PValue == PJERR) goto out_of_memory_handling;
&amp;.&amp;.&amp;.</pre>
<pre>JLD(RC_int, PLArray, Index);
if (RC_int == JERR) goto out_of_memory_handling;
&amp;.&amp;.&amp;.</pre>
<pre>J1S(RC_int, P1Array, Index);
if (RC_int == JERR) goto out_of_memory_handling;
&amp;.&amp;.&amp;.</pre>
<pre>J1U(RC_int, P1Array, Index);
if (RC_int == JERR) goto out_of_memory_handling;
&amp;.&amp;.&amp;.</pre>
<p>Note: Without 'JUDYERROR_NOTEST' defined, the 'goto out_of_memory_handling' will never be executed and will be optimized out by the compiler. The default method will be used -- Macro will print error information if an error occurs as explained above.</p><p>With 'JUDYERROR_NOTEST' defined, the 'goto out_of_memory_handling' will be executed when an error occurs -- which should only happen when <i>malloc()</i> fails.</p> <h2>3) User-Specified JUDYERROR() Macro Method</h2>
<p>The <b>JUDYERROR()</b> macro (in <b>Judy.h</b>) provides flexibility for handling error returns as needed to suit your program while still using the Judy array macros instead of function calls. You can use a different <b>JUDYERROR()</b> macro to suit your needs. The following example is a possible alternative to the default. It is used to distinguish between the two types of errors (described above), and explicitly test for the remaining JU_ERRNO_NOMEM errors possible in your program.</p>

<pre>// This is an example of Judy macro API to continue when out of memory 
// and print and exit(1) when any other error occurs.</pre>
<pre>#ifndef JUDYERROR_NOTEST
#include &lt;stdio.h&gt;  // needed for fprintf()</pre>
<pre>// This is the macro that the Judy macro APIs use for return codes of -1:</pre>
<pre>#define JUDYERROR(CallerFile, CallerLine, JudyFunc, JudyErrno, JudyErrID) \
{                                                                         \
    if ((JudyErrno) != JU_ERRNO_NOMEM) /* ! a malloc() failure */         \
    {                                                                     \
        (void) fprintf(stderr, &quot;File '%s', line %d: %s(), &quot;               \
            &quot;JU_ERRNO_* == %d, ID == %d\n&quot;,                               \
            CallerFile, CallerLine,                                       \
            JudyFunc, JudyErrno, JudyErrID);                              \
        exit(1);                                                          \
    }                                                                     \
}
#endif // JUDYERROR_NOTEST not defined
</pre><p>This error handling macro must be included before the <b>#include &lt;Judy.h&gt;</b> statement in your program.</p><h2>SEE ALSO</h2>
<p><b>Judy1(3)</b>, <b>JudyL(3)</b>, <b>JudySL(3)</b>, <b>JudyHS(3)</b></p>
