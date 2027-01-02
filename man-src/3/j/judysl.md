---
title: "JudySL(3)"
name: "judysl"
section: "3"
letter: "j"
url: "/docs/linux/man/3-judysl/"
description: "JudySL – C library for creating and accessing a dynamic array, using a null-terminated string as an Index (associative array)"
---

<p>JudySL – C library for creating and accessing a dynamic array, using a null-terminated string as an <b>Index</b> (associative array)</p> <h2>SYNOPSIS</h2>
<pre><code>cc [flags] sourcefiles -lJudy
#include &lt;Judy.h&gt;
#define MAXLINELEN 1000000           // define maximum string length
Word_t * PValue;                     // JudySL array element
uint8_t  Index[MAXLINELEN];          // string
int      Rc_int;                     // return value
Word_t   Rc_word;                    // full word return value
Pvoid_t PJSLArray = (Pvoid_t) NULL;  // initialize JudySL array
JSLI( PValue,  PJSLArray, Index);   // JudySLIns()
JSLD( Rc_int,  PJSLArray, Index);   // JudySLDel()
JSLG( PValue,  PJSLArray, Index);   // JudySLGet()
JSLFA(Rc_word, PJSLArray);          // JudySLFreeArray()
JSLF( PValue,  PJSLArray, Index);   // JudySLFirst()
JSLN( PValue,  PJSLArray, Index);   // JudySLNext()
JSLL( PValue,  PJSLArray, Index);   // JudySLLast()
JSLP( PValue,  PJSLArray, Index);   // JudySLPrev()</code></pre><h2>DESCRIPTION</h2>
<p>A JudySL array is the equivalent of a sorted set of strings, each associated with a <b>Value</b> (word). A <b>Value</b> is addressed by an <b>Index</b> (key), which is a null-terminated character string of any length. Memory to support the array is allocated as index/value pairs are inserted, and released as index/value pairs are deleted. This is a form of associative array, where array elements are also sorted lexicographically (case-sensitive) by indexes. This could be thought of as</p>

<pre>void * JudySLArray[&quot;Toto, I don't think we're in Kansas any more&quot;];</pre>
<p>A JudySL array is allocated with a <b>NULL</b> pointer</p>

<pre>Pvoid_t PJSLArray = (Pvoid_t) NULL;</pre><p>As with an ordinary array, there are no duplicate indexes (strings) in a JudySL array.</p><p>Using the macros described here, rather than the <b>JudySL function calls</b>, the default error handling sends a message to the standard error and terminates the program with <b><a href="/docs/linux/man/1-exit/">exit</a>(1)</b>.</p> <h2><b>JSLI(PValue,</b> <b>PJSLArray,</b> <b>Index)</b> // <b>JudySLIns()</b></h2>
<p>Insert an <b>Index</b> string and <b>Value</b> in the JudySL array <b>PJSLArray</b>. If the <b>Index</b> is successfully inserted, the <b>Value</b> is initialized to 0. If the <b>Index</b> was already present, the <b>Value</b> is not modified.</p>
<p>Return <b>PValue</b> pointing to <b>Index</b>'s <b>Value</b>. Your program must use this pointer to modify the <b>Value</b>, for example:</p>

<pre>*PValue = 1234;</pre>
<p><b>Note</b>: <b>JSLI()</b> and <b>JSLD</b> reorganize the JudySL array. Therefore, pointers returned from previous <b>JudySL</b> calls become invalid and must be reacquired.</p> <h2><b>JSLD(Rc_int,</b> <b>PJSLArray,</b> <b>Index)</b> // <b>JudySLDel()</b></h2>
<p>Delete the specified <b>Index</b>/<b>Value</b> pair (array element) from the JudySL array.</p>
<p>Return <b>Rc_int</b> set to 1 if successful. array and it was previously inserted. Return <b>Rc_int</b> set to 0 if <b>Index</b> was not present.</p> <h2><b>JSLG(PValue,</b> <b>PJSLArray,</b> <b>Index)</b> // <b>JudySLGet()</b></h2>
<p>Get the pointer to <b>Index</b>'s <b>Value</b>.</p>
<p>Return <b>PValue</b> pointing to <b>Index</b>'s <b>Value</b>. Return <b>PValue</b> set to <b>NULL</b> if the <b>Index</b> was not present.</p> <h2><b>JSLFA(Rc_word,</b> <b>PJSLArray)</b> // <b>JudySLFreeArray()</b></h2>
<p>Given a pointer to a JudySL array (<b>PJSLArray</b>), free the entire array (much faster than using a <b>JSLN()</b>, <b>JSLD()</b> loop.)</p>
<p>Return <b>Rc_word</b> set to the number of bytes freed and <b>PJSLArray</b> set to NULL.</p> <h2>JudySL Search Functions</h2>
<p>The JudySL search functions allow you to search for indexes in the array. You may search inclusively or exclusively, in either forward or reverse directions.</p>
<p>If successful, <b>Index</b> is returned set to the found index, and <b>PValue</b> is returned set to a pointer to <b>Index</b>'s <b>Value</b>. If unsuccessful, <b>PValue</b> is returned set to <b>NULL</b>, and <b>Index</b> contains no useful information. <b>PValue</b> must be tested for non-<b>NULL</b> prior to using <b>Index</b>, since a search failure is possible.</p>
<p><b>Note</b>: To accomodate all possible returns, the <b>Index</b> buffer must be at least as large as the largest string stored in the array.</p> <h2><b>JSLF(PValue,</b> <b>PJSLArray,</b> <b>Index)</b> // <b>JudySLFirst()</b></h2>
<p>Search (inclusive) for the first index present that is equal to or greater than the passed <b>Index</b> string. (Start with a null string to find the first index in the array.) <b>JSLF()</b> is typically used to <i>begin</i> a sorted-order scan of the valid indexes in a JudySL array.</p>

<pre>uint8_t Index[MAXLINELEN];
strcpy (Index, &quot;&quot;);
JSLF(PValue, PJSLArray, Index);</pre> <h2><b>JSLN(PValue,</b> <b>PJSLArray,</b> <b>Index)</b> // <b>JudySLNext()</b></h2>
<p>Search (exclusive) for the next index present that is greater than the passed <b>Index</b> string. <b>JSLN()</b> is typically used to <i>continue</i> a sorted-order scan of the valid indexes in a JudySL array, or to locate a &quot;neighbor&quot; of a given index.</p> <h2><b>JSLL(PValue,</b> <b>PJSLArray,</b> <b>Index)</b> // <b>JudySLLast()</b></h2>
<p>Search (inclusive) for the last index present that is equal to or less than the passed <b>Index</b> string. (Start with a maximum-valued string to look up the last index in the array, such as a max-length string of 0xff bytes.) <b>JSLL()</b> is typically used to <i>begin</i> a reverse-sorted-order scan of the valid indexes in a JudySL array.</p> <h2><b>JSLP(PValue,</b> <b>PJSLArray,</b> <b>Index)</b> // <b>JudySLPrev()</b></h2>
<p>Search (exclusive) for the previous index present that is less than the passed <b>Index</b> string. <b>JSLP()</b> is typically used to <i>continue</i> a reverse-sorted-order scan of the valid indexes in a JudySL array, or to locate a &quot;neighbor&quot; of a given index.</p> <h2><b>ERRORS:</b> See: <i>Judy_3.htm#ERRORS</i></h2> <h2>EXAMPLE of a string sort routine</h2>
<pre>#include &lt;stdio.h&gt;
#include &lt;Judy.h&gt;</pre>
<pre>#define MAXLINE 1000000                 // max string (line) length</pre>
<pre>uint8_t   Index[MAXLINE];               // string to insert</pre>
<pre>int     // Usage:  JudySort &lt; file_to_sort
main()
{
    Pvoid_t   PJArray = (PWord_t)NULL;  // Judy array.
    PWord_t   PValue;                   // Judy array element.
    Word_t    Bytes;                    // size of JudySL array.</pre>
<pre>    while (fgets(Index, MAXLINE, stdin) != (char *)NULL)
    {
        JSLI(PValue, PJArray, Index);   // store string into array
        if (PValue == PJERR)            // if out of memory?
        {                               // so do something
            printf(&quot;Malloc failed -- get more ram\n&quot;);
            exit(1);
        }
        ++(*PValue);                    // count instances of string
    }
    Index[0] = '\0';                    // start with smallest string.
    JSLF(PValue, PJArray, Index);       // get first string
    while (PValue != NULL)
    {
        while ((*PValue)--)             // print duplicates
            printf(&quot;%s&quot;, Index);
        JSLN(PValue, PJArray, Index);   // get next string
    }
    JSLFA(Bytes, PJArray);              // free array</pre>
<pre>    fprintf(stderr, &quot;The JudySL array used %lu bytes of memory\n&quot;, Bytes);
    return (0);
}</pre> <h2>AUTHOR</h2>
<p>Judy was invented by Doug Baskins and implemented -Packard.</p> <h2>SEE ALSO</h2>
<p><i>Judy</i>(3), <i>Judy1</i>(3), <i>JudyL</i>(3), <i>JudyHS</i>(3), <br/> <i>malloc()</i>, <br/> the Judy website, <i>http://judy.sourceforge.net</i>, for further information and Application Notes.</p>
