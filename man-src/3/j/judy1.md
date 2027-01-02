---
title: "Judy1(3)"
name: "judy1"
section: "3"
letter: "j"
url: "/docs/linux/man/3-judy1/"
description: "Judy1 – C library for creating and accessing a dynamic array of bits, using any value of a word as an index."
---

<p>Judy1 – C library for creating and accessing a dynamic array of bits, using any value of a word as an index.</p> <h2>SYNOPSIS</h2>
<pre><code>cc [flags] sourcefiles -lJudy
#include &lt;Judy.h&gt;
int     Rc_int;                          // return code - integer
Word_t  Rc_word;                         // return code - unsigned word
Word_t  Index, Index1, Index2, Nth;
Pvoid_t PJ1Array = (Pvoid_t) NULL;       // initialize Judy1 array
J1S( Rc_int,  PJ1Array, Index);          // Judy1Set()
J1U( Rc_int,  PJ1Array, Index);          // Judy1Unset()
J1T( Rc_int,  PJ1Array, Index);          // Judy1Test()
J1C( Rc_word, PJ1Array, Index1, Index2); // Judy1Count()
J1BC(Rc_int,  PJ1Array, Nth, Index);     // Judy1ByCount()
J1FA(Rc_word, PJ1Array);                 // Judy1FreeArray()
J1MU(Rc_word, PJ1Array);                 // Judy1MemUsed()
J1F( Rc_int,  PJ1Array, Index);          // Judy1First()
J1N( Rc_int,  PJ1Array, Index);          // Judy1Next()
J1L( Rc_int,  PJ1Array, Index);          // Judy1Last()
J1P( Rc_int,  PJ1Array, Index);          // Judy1Prev()
J1FE(Rc_int,  PJ1Array, Index);          // Judy1FirstEmpty()
J1NE(Rc_int,  PJ1Array, Index);          // Judy1NextEmpty()
J1LE(Rc_int,  PJ1Array, Index);          // Judy1LastEmpty()
J1PE(Rc_int,  PJ1Array, Index);          // Judy1PrevEmpty()</code></pre><h2>DESCRIPTION</h2>
<p>A Judy1 array is the equivalent of a bit array or bit map. A bit is addressed by an <b>Index</b> (key). The array may be sparse, and the <b>Index</b> may be any word-sized <b>Value</b>. If an index is present, it represents a set bit (a bit set represents an index present). If an index is absent, it represents an unset bit (a bit unset represents an absent index).</p>
<p>A Judy1 array is allocated with a <b>NULL</b> pointer</p>

<pre>Pvoid_t PJ1Array = (Pvoid_t) NULL;</pre><p>Memory to support the array is allocated as bits are set, and released as bits are unset. If the Judy1 pointer (<b>PJ1Array</b>) is NULL, all bits are unset (and the Judy1 array requires no memory).</p><p>As with an ordinary array, a Judy1 array contains no duplicate indexes.</p>
<p>Using the macros described here, rather than the <b>Judy1 function calls</b>, the default error handling sends a message to the standard error and terminates the program with <b><a href="/docs/linux/man/1-exit/">exit</a>(1)</b>. For other error handling methods, see the <i>ERRORS</i> section.</p>
<p>Because the macro forms are sometimes faster and have a simpler error handling interface than the equivalent <i>functions</i>, they are the preferred way of calling the Judy1 functions.</p>
<dl> 
<dt> <br/> <b>J1S(Rc_int, PJ1Array, Index);</b> // <b>Judy1Set()</b></dt> 
<dd>Set <b>Index</b>'s bit in the Judy1 array <b>PJ1Array</b>.</dd>
<dd>Return <b>Rc_int</b> set to 1 if <b>Index</b>'s bit was previously unset (successful), otherwise 0 if the bit was already set (unsuccessful).</dd></dl>
<dl> 
<dt> <br/> <b>J1U(Rc_int, PJ1Array, Index);</b> // <b>Judy1Unset()</b></dt> 
<dd>Unset <b>Index</b>'s bit in the Judy1 array <b>PJ1Array</b>; that is, remove <b>Index</b> from the Judy1 array.</dd>
<dd>Return <b>Rc_int</b> set to 1 if <b>Index</b>'s bit was previously set (successful), otherwise 0 if the bit was already unset (unsuccessful).</dd></dl>
<dl> 
<dt> <br/> <b>J1T(Rc_int, PJ1Array, Index);</b> // <b>Judy1Test()</b></dt> 
<dd>Test if <b>Index</b>'s bit is set in the Judy1 array <b>PJ1Array</b>.</dd>
<dd>Return <b>Rc_int</b> set to 1 if <b>Index</b>'s bit is set (<b>Index</b> is present), 0 if it is unset (<b>Index</b> is absent).</dd></dl>
<dl> 
<dt> <br/> <b>J1C(Rc_word, PJ1Array, Index1, Index2);</b> // <b>Judy1Count()</b></dt> 
<dd>Count the number of indexes present in the Judy1 array <b>PJ1Array</b> between <b>Index1</b> and <b>Index2</b> (inclusive).</dd>
<dd>Return <b>Rc_word</b> set to the count. A return <b>Value</b> of 0 can be valid as a count, or it can indicate a special case for fully populated array (32-bit machines only). See <b>Judy1Count()</b> for ways to resolve this.</dd> 
 
<dd>To count all indexes present (population) in a Judy1 bit array, use:</dd> 
 
<dd> <pre>J1C(Rc_word, PJ1Array, 0, -1);</pre> <b>Note:</b> The -1 promotes to the maximum index, that is, all ones.</dd></dl>
<dl> 
<dt> <br/> <b>J1BC(Rc_int, PJ1Array, Nth, Index);</b> // <b>Judy1ByCount()</b></dt> 
<dd>Locate the <b>Nth</b> index that is present in the Judy1 array <b>PJ1Array</b> (<b>Nth</b> = 1 returns the first index present). To refer to the last index in a fully populated array (all indexes present, which is rare), use <b>Nth</b> = 0.</dd>
<dd>Return <b>Rc_int</b> set to 1 and <b>Index</b> set to the <b>Nth</b> index if found, otherwise return <b>Rc_int</b> set to 0 (the <b>Value</b> of <b>Index</b> contains no useful information).</dd></dl>
<dl> 
<dt> <br/> <b>J1FA(Rc_word, PJ1Array);</b> // <b>Judy1FreeArray()</b></dt> 
<dd>Free the entire Judy1 array <b>PJ1Array</b> (much faster than using a <b>J1N()</b>, <b>J1U()</b> loop).</dd>
<dd>Return <b>Rc_word</b> set to the number of bytes freed, and <b>PJ1Array</b> set to <b>NULL</b>.</dd></dl>
<dl> 
<dt> <br/> <b>J1MU(Rc_word, PJ1Array);</b> // <b>Judy1MemUsed()</b></dt> 
<dd>Return <b>Rc_word</b> set to the number of bytes of memory currently in use by Judy1 array <b>PJ1Array</b>. This is a very fast routine, and may be used after a <b>J1S()</b> or <b>J1U()</b> call with little performance impact.</dd> 
<dt> <br/> <b>Judy1 Search Functions</b></dt> 
<dd>The Judy1 search functions allow you to search for set or unset bits in the array. You may search inclusively or exclusively, in either forward or reverse directions. All of the search functions use a similar calling sequence. <b>Rc_int</b> is returned set to 1 for a successful search and the found <b>Index</b> is returned. <b>Rc_int</b> is returned set to 0 for an unsuccessful search, and <b>Index</b> contains no useful information. The return code <b>Rc_int</b> must be checked prior to using the returned <b>Index</b>, since a search failure is possible.</dd> 
<dt> <br/> <b>J1F(Rc_int, PJ1Array, Index);</b> // <b>Judy1First()</b></dt> 
<dd>Search (inclusive) for the first index present that is equal to or greater than the passed <b>Index</b>. (Start with <b>Index</b> = 0 to find the first index in the array.) <b>J1F()</b> is typically used to <i>begin</i> a sorted-order scan of the indexes present in a Judy1 array.</dd> 
<dt> <br/> <b>J1N(Rc_int, PJ1Array, Index);</b> // <b>Judy1Next()</b></dt> 
<dd>Search (exclusive) for the next index present that is greater than the passed <b>Index</b>. <b>J1N()</b> is typically used to <i>continue</i> a sorted-order scan of the indexes present in a Judy1 array, or to locate a &quot;neighbor&quot; of a given index.</dd> 
<dt> <br/> <b>J1L(Rc_int, PJ1Array, Index);</b> // <b>Judy1Last()</b></dt> 
<dd>Search (inclusive) for the last index present that is equal to or less than the passed <b>Index</b>. (Start with <b>Index</b> = -1, that is, all ones, to find the last index in the array.) <b>J1L()</b> is typically used to <i>begin</i> a reverse-sorted-order scan of the indexes present in a Judy1 array.</dd> 
<dt> <br/> <b>J1P(Rc_int, PJ1Array, Index);</b> // <b>Judy1Prev()</b></dt> 
<dd>Search (exclusive) for the previous index present that is less than the passed <b>Index</b>. <b>J1P()</b> is typically used to <i>continue</i> a reverse-sorted-order scan of the indexes present in a Judy1 array, or to locate a &quot;neighbor&quot; of a given index.</dd> 
<dt> <br/> <b>J1FE(Rc_int, PJ1Array, Index);</b> // <b>Judy1FirstEmpty()</b></dt> 
<dd>Search (inclusive) for the first absent index that is equal to or greater than the passed <b>Index</b>. (Start with <b>Index</b> = 0 to find the first index absent in the array.)</dd> 
<dt> <br/> <b>J1NE(Rc_int, PJ1Array, Index);</b> // <b>Judy1NextEmpty()</b></dt> 
<dd>Search (exclusive) for the next absent index that is greater than the passed <b>Index</b>.</dd> 
<dt> <br/> <b>J1LE(Rc_int, PJ1Array, Index);</b> // <b>Judy1LastEmpty()</b></dt> 
<dd>Search (inclusive) for the last absent index that is equal to or less than the passed <b>Index</b>. (Start with <b>Index</b> = -1 to find the last index absent in the array.)</dd> 
<dt> <br/> <b>J1PE(Rc_int, PJ1Array, Index);</b> // <b>Judy1PrevEmpty()</b></dt> 
<dd>Search (exclusive) for the previous absent index that is less than the passed <b>Index</b>.</dd>
</dl> <h2><b>ERRORS:</b> See: <i>Judy_3.htm#ERRORS</i></h2> <h2><b>EXAMPLE</b></h2>
<p>In the following example, errors in the <b>J1S()</b> or <b>J1U()</b> calls go to a user-defined procedure, process_malloc_failure. This is not needed when you use the default <b>JUDYERROR()</b> macro, since the default causes your program to exit on all failures, including <i>malloc()</i> failure.</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;Judy.h&gt;</pre>
<pre>int main()                       // Example program of Judy1 macro APIs
{
   Word_t Index;                 // index (or key)
   Word_t Rcount;                // count of indexes (or bits set)
   Word_t Rc_word;               // full word return value
   int    Rc_int;                // boolean values returned (0 or 1)</pre>
<pre>   Pvoid_t PJ1Array = (Pvoid_t) NULL; // initialize Judy1 array</pre>
<pre>   Index = 123456;
   J1S(Rc_int, J1Array, Index);  // set bit at 123456
   if (Rc_int == JERR) goto process_malloc_failure;
   if (Rc_int == 1) printf(&quot;OK - bit successfully set at %lu\n&quot;, Index);
   if (Rc_int == 0) printf(&quot;BUG - bit already set at %lu\n&quot;, Index);</pre>
<pre>   Index = 654321;
   J1T(Rc_int, J1Array, Index);  // test if bit set at 654321
   if (Rc_int == 1) printf(&quot;BUG - set bit at %lu\n&quot;, Index);
   if (Rc_int == 0) printf(&quot;OK - bit not set at %lu\n&quot;, Index);</pre>
<pre>   J1C(Rcount, J1Array, 0, -1);  // count all bits set in array
   printf(&quot;%lu bits set in Judy1 array\n&quot;, Rcount);</pre>
<pre>   Index = 0;
   J1F(Rc_int, J1Array, Index);  // find first bit set in array
   if (Rc_int == 1) printf(&quot;OK - first bit set is at %lu\n&quot;, Index);
   if (Rc_int == 0) printf(&quot;BUG - no bits set in array\n&quot;);</pre>
<pre>   J1MU(Rc_word, J1Array);       // how much memory was used?
   printf(&quot;%lu Indexes used %lu bytes of memory\n&quot;, Rcount, Rc_word);</pre>
<pre>   Index = 123456;
   J1U(Rc_int, J1Array, Index);  // unset bit at 123456
   if (Rc_int == JERR) goto process_malloc_failure;
   if (Rc_int == 1) printf(&quot;OK - bit successfully unset at %lu\n&quot;, Index);
   if (Rc_int == 0) printf(&quot;BUG - bit was not set at %lu\n&quot;, Index);</pre>
<pre>   return(0);
}</pre> <h2>AUTHOR</h2>
<p>Judy was invented by Doug Baskins and implemented -Packard.</p> <h2>SEE ALSO</h2>
<p><i>Judy</i>(3), <i>JudyL</i>(3), <i>JudySL</i>(3), <i>JudyHS</i>(3), <br/> <i>malloc()</i>, <br/> the Judy website, <i>http://judy.sourceforge.net</i>, for more information and Application Notes.</p>
