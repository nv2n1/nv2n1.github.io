---
title: "JudyL(3)"
name: "judyl"
section: "3"
letter: "j"
url: "/docs/linux/man/3-judyl/"
description: "JudyL – C library for creating and accessing a dynamic array of words, using a word as an index."
---

<p>JudyL – C library for creating and accessing a dynamic array of words, using a word as an index.</p> <h2>SYNOPSIS</h2>
<pre><code>cc [flags] sourcefiles -lJudy
#include &lt;Judy.h&gt;
int      Rc_int;                          // return code - integer
Word_t   Rc_word;                         // return code - unsigned word
Word_t   Index, Index1, Index2, Nth;
PWord_t  PValue;                          // pointer to return value
Pvoid_t PJLArray = (Pvoid_t) NULL;        // initialize JudyL array
JLI( PValue,  PJLArray, Index);          // JudyLIns()
JLD( Rc_int,  PJLArray, Index);          // JudyLDel()
JLG( PValue,  PJLArray, Index);          // JudyLGet()
JLC( Rc_word, PJLArray, Index1, Index2); // JudyLCount()
JLBC(PValue,  PJLArray, Nth, Index);     // JudyLByCount()
JLFA(Rc_word, PJLArray);                 // JudyLFreeArray()
JLMU(Rc_word, PJLArray);                 // JudyLMemUsed()
JLF( PValue,  PJLArray, Index);          // JudyLFirst()
JLN( PValue,  PJLArray, Index);          // JudyLNext()
JLL( PValue,  PJLArray, Index);          // JudyLLast()
JLP( PValue,  PJLArray, Index);          // JudyLPrev()
JLFE(Rc_int,  PJLArray, Index);          // JudyLFirstEmpty()
JLNE(Rc_int,  PJLArray, Index);          // JudyLNextEmpty()
JLLE(Rc_int,  PJLArray, Index);          // JudyLLastEmpty()
JLPE(Rc_int,  PJLArray, Index);          // JudyLPrevEmpty()</code></pre><h2>DESCRIPTION</h2>
<p>A JudyL array is the equivalent of an array of word-sized values. A <b>Value</b> is addressed by an <b>Index</b> (key). The array may be sparse, and the <b>Index</b> may be any word-sized number. Memory to support the array is allocated as index/value pairs are inserted, and released as index/value pairs are deleted. A JudyL array can also be thought of as a mapper, that is &quot;map&quot; a word to another word/pointer.</p>
<p>As with an ordinary array, there are no duplicate indexes in a JudyL array.</p>
<p>The value may be used as a scalar, or a pointer to a structure or block of data (or even another Judy array).</p>
<p>A JudyL array is allocated with a <b>NULL</b> pointer</p>

<pre>Pvoid_t PJLArray = (Pvoid_t) NULL;</pre>
<p>Using the macros described here, rather than the <b>JudyL function calls</b>, the default error handling sends a message to the standard error and terminates the program with <i><a href="/docs/linux/man/1-exit/">exit</a>(1);</i>. For other error handling methods, see the <i>ERRORS</i> section. <i>JLI</i>( PValue, PJLArray, Index); // <b>JudyLIns()</b></p>
<p>Because the macro forms are sometimes faster and have a simpler error handling interface than the equivalent <b>JudyL functions</b>, they are the preferred way of calling the JudyL functions.</p>
<dl> 
<dt> <br/> <b>JLI(PValue, PJLArray, Index)</b> // <b>JudyLIns()</b></dt> 
<dd>Insert an <b>Index</b> and <b>Value</b> into the JudyL array <b>PJLArray</b>. If the <b>Index</b> is successfully inserted, the <b>Value</b> is initialized to 0. If the <b>Index</b> was already present, the <b>Value</b> is not modified.</dd>
<dd>Return <b>PValue</b> pointing to <b>Value</b>. Your program can use this pointer to read or modify <b>Value</b> until the next <b>JLI()</b> (insert), <b>JLD()</b> (delete) or <b>JLFA()</b> (freearray) is executed on <b>PJLArray</b>. Examples:</dd> 
 
<dd> <pre>*PValue = 1234;
Value = *PValue;</pre> </dd> 
 
<dd>Return <b>PValue</b> set to <b>PJERR</b> if a <i>malloc()</i> fail occured. <b>Note</b>: <b>JLI()</b> and <b>JLD()</b> reorganize the JudyL array. Therefore, <b>PValue</b> returned from previous <b>JudyL</b> calls become invalid and must be re-acquired.</dd></dl>
<dl> 
<dt> <br/> <b>JLD(Rc_int, PJLArray, Index)</b> // <b>JudyLDel()</b></dt> 
<dd>Delete the <b>Index</b>/<b>Value</b> pair from the JudyL array.</dd>
<dd>Return <b>Rc_int</b> set to 1 if successful. Return <b>Rc_int</b> set to 0 if <b>Index</b> was not present. Return <b>Rc_int</b> set to <b>JERR</b> if a <i>malloc()</i> fail occured.</dd></dl>
<dl> 
<dt> <br/> <b>JLG(PValue, PJLArray, Index)</b> // <b>JudyLGet()</b></dt> 
<dd>Get the pointer <b>PValue</b> associated with <b>Index</b> in the <b>PJLArray</b> Judy array.</dd>
<dd>Return <b>PValue</b> pointing to <b>Value</b>. Return <b>PValue</b> set to <b>NULL</b> if the <b>Index</b> was not present. Return <b>PValue</b> set to <b>PJERR</b> if a <i>malloc()</i> fail occured.</dd></dl>
<dl> 
<dt> <br/> <b>JLC(Rc_word, PJLArray, Index1, Index2)</b> // <b>JudyLCount()</b></dt> 
<dd>Count the number of indexes present in the JudyL array <b>PJLArray</b> between <b>Index1</b> and <b>Index2</b> (inclusive).</dd>
<dd>Return <b>Rc_word</b> set to the count. A return value of 0 can be valid as a count.</dd> 
 
<dd>To count all indexes present in a JudyL array, use:</dd> 
 
<dd> <pre>JLC(Rc_word, PJLArray, 0, -1);</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JLBC(PValue, PJLArray, Nth, Index)</b> // <b>JudyLByCount()</b></dt> 
<dd>Locate the <b>Nth</b> index that is present in the JudyL array <b>PJLArray</b> (<b>Nth</b> = 1 returns the first index present).</dd>
<dd>Return <b>PValue</b> pointing to its <b>Value</b> and <b>Index</b> set to the <b>Nth</b> index if found, otherwise return <b>PValue</b> set to <b>NULL</b> (the value of <b>Index</b> is undefined).</dd></dl>
<dl> 
<dt> <br/> <b>JLFA(Rc_word, PJLArray)</b> // <b>JudyLFreeArray()</b></dt> 
<dd>Given a pointer to a JudyL array, free the entire array (much faster than using a <b>JLN()</b>, <b>JLD()</b> loop).</dd>
<dd>Return <b>Rc_word</b> set to the number of bytes freed and <b>PJLArray</b> set to <b>NULL</b>.</dd></dl>
<dl> 
<dt> <br/> <b>JLMU(Rc_word, PJLArray)</b> // <b>JudyLMemUsed()</b></dt> 
<dd>Return <b>Rc_word</b> set to the number of bytes of memory <i>malloc()</i>'ed by <b>PJLArray</b>. This is a very fast routine, and may be used before and after a <b>JLI()</b> or <b>JLD()</b> call with little performance impact.</dd> 
<dt> <br/> <b>JudyL Search Functions</b></dt> 
<dd><b>JLF()</b>, <b>JLN()</b>, <b>JLL()</b>, <b>JLP()</b> allow you to search for indexes in the array. You may search inclusively or exclusively, in either forward or reverse directions. If successful, <b>Index</b> is returned set to the found index, and <b>PValue</b> is returned set to a pointer to <b>Index</b>'s <b>Value</b>. If unsuccessful, <b>PValue</b> is returned set to <b>NULL</b>, and <b>Index</b> contains no useful information. <b>PValue</b> must be tested for non-<b>NULL</b> prior to using <b>Index</b>, since a search failure is possible.</dd>
<dd><b>JLFE()</b>, <b>JLNE()</b>, <b>JLLE()</b>, <b>JLPE()</b> allow you to search for indexes that are not present (&quot;empty&quot;) in the array. You may search inclusively or exclusively, in either forward or reverse directions. If successful, <b>Index</b> is returned set to a not present (&quot;empty&quot;) index, and <b>Rc_int</b> is returned set to 1. If unsuccessful, <b>Rc_int</b> is returned set to 0, and and <b>Index</b> contains no useful information. <b>Rc_int</b> must be checked prior to using <b>Index</b>, since a search failure is possible.</dd></dl>
<dl> 
<dt> <br/> <b>JLF(PValue, PJLArray, Index)</b> // <b>JudyLFirst()</b></dt> 
<dd>Search (inclusive) for the first index present that is equal to or greater than the passed <b>Index</b>. (Start with <b>Index</b> = 0 to find the first index in the array.) <b>JLF()</b> is typically used to <i>begin</i> a sorted-order scan of the indexes present in a JudyL array.</dd> 
<dt> <br/> <b>JLN(PValue, PJLArray, Index)</b> // <b>JudyLNext()</b></dt> 
<dd>Search (exclusive) for the next index present that is greater than the passed <b>Index</b>. <b>JLN()</b> is typically used to <i>continue</i> a sorted-order scan of the indexes present in a JudyL array, or to locate a &quot;neighbor&quot; of a given index.</dd> 
<dt> <br/> <b>JLL(PValue, PJLArray, Index)</b> // <b>JudyLLast()</b></dt> 
<dd>Search (inclusive) for the last index present that is equal to or less than the passed <b>Index</b>. (Start with <b>Index</b> = -1, that is, all ones, to find the last index in the array.) <b>JLL()</b> is typically used to <i>begin</i> a reverse-sorted-order scan of the indexes present in a JudyL array.</dd> 
<dt> <br/> <b>JLP(PValue, PJLArray, Index)</b> // <b>JudyLPrev()</b></dt> 
<dd>Search (exclusive) for the previous index present that is less than the passed <b>Index</b>. <b>JLP()</b> is typically used to <i>continue</i> a reverse-sorted-order scan of the indexes present in a JudyL array, or to locate a &quot;neighbor&quot; of a given index.</dd> 
<dt> <br/> <b>JLFE(Rc_int, PJLArray, Index)</b> // <b>JudyLFirstEmpty()</b></dt> 
<dd>Search (inclusive) for the first index absent that is equal to or greater than the passed <b>Index</b>. (Start with <b>Index</b> = 0 to find the first index absent in the array.)</dd> 
<dt> <br/> <b>JLNE(Rc_int, PJLArray, Index)</b> // <b>JudyLNextEmpty()</b></dt> 
<dd>Search (exclusive) for the next index absent that is greater than the passed <b>Index</b>.</dd> 
<dt> <br/> <b>JLLE(Rc_int, PJLArray, Index)</b> // <b>JudyLLastEmpty()</b></dt> 
<dd>Search (inclusive) for the last index absent that is equal to or less than the passed <b>Index</b>. (Start with <b>Index</b> = -1, that is, all ones, to find the last index absent in the array.)</dd> 
<dt> <br/> <b>JLPE(Rc_int, PJLArray, Index)</b> // <b>JudyLPrevEmpty()</b></dt> 
<dd>Search (exclusive) for the previous index absent that is less than the passed <b>Index</b>.</dd>
</dl> <h2>Multi-dimensional JudyL Arrays</h2>
<p>Storing a pointer to another JudyL array in a JudyL array's <b>Value</b> is a simple way to support dynamic multi-dimensional arrays. These arrays (or trees) built using JudyL arrays are very fast and memory efficient. (In fact, that is how JudySL and JudyHS are implemented). An arbitrary number of dimensions can be realized this way. To terminate the number of dimensions (or tree), the <b>Value</b> pointer is marked to <b>NOT</b> point to another Judy array. A <b>JLAP_INVALID</b> flag is used in the least significant bit(s) of the pointer. After the flag <b>JLAP_INVALID</b> is removed, it is used as a pointer to the users data. The <b>Judy.h</b> header file defines <b>JLAP_INVALID</b>. See code fragment below.</p>
<p>Note: The current version of <b>Judy.h</b> changed this flag from 0x4 to 0x1 to allow for a <i>malloc()</i> that does not deliver memory on an 8 byte aligned boundry (such as old versions of valgrind).</p>
<p>The following example code segment can be used to determine whether or not a pointer points to another JudyL:</p>

<pre>PValue = (PWord_t)PMultiDimArray;</pre>
<pre>for (Dim = 0; ;Dim++)
{
   if (PValue == (PWord_t)NULL) goto IndexNotFound;</pre>
<pre>   /* Advance to next dimension in array */
   JLG(PValue, (Pvoid_t)*PValue, Index[Dim]);</pre>
<pre>   /* Check if pointer to user buffer: */
   if (*PValue &amp; JLAP_INVALID)) break;
}
UPointer = (UPointer_t) (*PValue &amp; ~JLAP_INVALID);  // mask and cast.
printf(&quot;User object pointer is 0x%lx\n&quot;, (Word_t) UPointer);
       &amp;.&amp;.&amp;.</pre>
<p>Note: This works because <i>malloc()</i> guarantees to return a pointer with the least bit(s) == 0x0. You must remove <b>JLAP_INVALID</b> before using the pointer.</p> <h2><b>ERRORS:</b> See: <i>Judy_3.htm#ERRORS</i></h2> <h2>EXAMPLE</h2>
<p>Read a series of index/value pairs from the standard input, store in a JudyL array, and then print out in sorted order.</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;Judy.h&gt;</pre>
<pre>Word_t   Index;                     // array index
Word_t   Value;                     // array element value
Word_t * PValue;                    // pointer to array element value
int      Rc_int;                    // return code</pre>
<pre>Pvoid_t  PJLArray = (Pvoid_t) NULL; // initialize JudyL array</pre>
<pre>while (scanf(&quot;%lu %lu&quot;, &amp;Index, &amp;Value))
{
    JLI(PValue, PJLArray, Index);
    If (PValue == PJERR) goto process_malloc_failure;
    *PValue = Value;                 // store new value
}
// Next, visit all the stored indexes in sorted order, first ascending,
// then descending, and delete each index during the descending pass.</pre>
<pre>Index = 0;
JLF(PValue, PJLArray, Index);
while (PValue != NULL)
{
    printf(&quot;%lu %lu\n&quot;, Index, *PValue));
    JLN(PValue, PJLArray, Index);
}</pre>
<pre>Index = -1;
JLL(PValue, PJLArray, Index);
while (PValue != NULL)
{
    printf(&quot;%lu %lu\n&quot;, Index, *PValue));</pre>
<pre>    JLD(Rc_int, PJLArray, Index);
    if (Rc_int == JERR) goto process_malloc_failure;</pre>
<pre>    JLP(PValue, PJLArray, Index);
}</pre> <h2>AUTHOR</h2>
<p>Judy was invented by Doug Baskins and implemented -Packard.</p> <h2>SEE ALSO</h2>
<p><i>Judy</i>(3), <i>Judy1</i>(3), <i>JudySL</i>(3), <i>JudyHS</i>(3), <br/> <i>malloc()</i>, <br/> <i>http://judy.sourceforge.net</i>, for more information and Application Notes.</p>
