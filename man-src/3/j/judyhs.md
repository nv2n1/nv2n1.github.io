---
title: "JudyHS(3)"
name: "judyhs"
section: "3"
letter: "j"
url: "/docs/linux/man/3-judyhs/"
description: "JudyHS – C library for creating and accessing a dynamic array, using an array-of-bytes of Length as an Index and a word as a Value."
---

<p>JudyHS – C library for creating and accessing a dynamic array, using an array-of-bytes of <b>Length</b> as an <b>Index</b> and a word as a <b>Value</b>.</p> <h2>SYNOPSIS</h2>
<pre><code>cc [flags] sourcefiles -lJudy
#include &lt;Judy.h&gt;
Word_t  * PValue;                           // JudyHS array element
int       Rc_int;                           // return flag
Word_t    Rc_word;                          // full word return value
Pvoid_t   PJHSArray = (Pvoid_t) NULL;       // initialize JudyHS array
uint8_t * Index;                            // array-of-bytes pointer
Word_t    Length;                           // number of bytes in Index
JHSI( PValue,  PJHSArray, Index, Length);   // JudyHSIns()
JHSD( Rc_int,  PJHSArray, Index, Length);   // JudyHSDel()
JHSG( PValue,  PJHSArray, Index, Length);   // JudyHSGet()
JHSFA(Rc_word, PJHSArray);                  // JudyHSFreeArray()</code></pre><h2>DESCRIPTION</h2>
<p>A JudyHS array is the equivalent of an array of word-sized value/pointers. An <b>Index</b> is a pointer to an array-of-bytes of specified length: <b>Length</b>. Rather than using a null terminated string, this difference from <i>JudySL</i>(3) allows strings to contain all bits (specifically the null character). This new addition (May 2004) to Judy arrays is a hybird using the best capabilities of hashing and Judy methods. <b>JudyHS</b> does not have a poor performance case where knowledge of the hash algorithm can be used to degrade the performance.</p>
<p>Since JudyHS is based on a hash method, <b>Indexes</b> are not stored in any particular order. Therefore the JudyHSFirst(), JudyHSNext(), JudyHSPrev() and JudyHSLast() neighbor search functions are not practical. The <b>Length</b> of each array-of-bytes can be from 0 to the limits of <i>malloc()</i> (about 2GB).</p>
<p>The hallmark of <b>JudyHS</b> is speed with scalability, but memory efficiency is excellent. The speed is very competitive with the best hashing methods. The memory efficiency is similar to a linked list of the same <b>Indexes</b> and <b>Values</b>. <b>JudyHS</b> is designed to scale from 0 to billions of <b>Indexes</b>.</p>
<p>A JudyHS array is allocated with a <b>NULL</b> pointer</p>

<pre>Pvoid_t PJHSArray = (Pvoid_t) NULL;</pre>
<p>Because the macro forms of the API have a simpler error handling interface than the equivalent <i>functions</i>, they are the preferred way to use JudyHS.</p> <h2><b>JHSI(PValue,</b> <b>PJHSArray,</b> <b>Index,</b> <b>Length)</b> // <b>JudyHSIns()</b></h2>
<p>Given a pointer to a JudyHS array (<b>PJHSArray</b>), insert an <b>Index</b> string of length: <b>Length</b> and a <b>Value</b> into the JudyHS array: <b>PJHSArray</b>. If the <b>Index</b> is successfully inserted, the <b>Value</b> is initialized to 0. If the <b>Index</b> was already present, the <b>Value</b> is not modified.</p>
<p>Return <b>PValue</b> pointing to <b>Value</b>. Your program should use this pointer to read or modify the <b>Value</b>, for example:</p>

<pre>Value = *PValue;
*PValue = 1234;</pre>
<p><b>Note</b>: <b>JHSI()</b> and <b>JHSD</b> can reorganize the JudyHS array. Therefore, pointers returned from previous <b>JudyHS</b> calls become invalid and must be re-acquired (using <b>JHSG()</b>).</p> <h2><b>JHSD(Rc_int,</b> <b>PJHSArray,</b> <b>Index,</b> <b>Length)</b> // <b>JudyHSDel()</b></h2>
<p>Given a pointer to a JudyHS array (<b>PJHSArray</b>), delete the specified <b>Index</b> along with the <b>Value</b> from the JudyHS array.</p>
<p>Return <b>Rc_int</b> set to 1 if successfully removed from the array. Return <b>Rc_int</b> set to 0 if <b>Index</b> was not present.</p> <h2><b>JHSG(PValue,</b> <b>PJHSArray,</b> <b>Index,</b> <b>Length)</b> // <b>JudyHSGet()</b></h2>
<p>Given a pointer to a JudyHS array (<b>PJHSArray</b>), find <b>Value</b> associated with <b>Index</b>.</p>
<p>Return <b>PValue</b> pointing to <b>Index</b>'s <b>Value</b>. Return <b>PValue</b> set to <b>NULL</b> if the <b>Index</b> was not present.</p> <h2><b>JHSFA(Rc_word,</b> <b>PJHSArray)</b> // <b>JudyHSFreeArray()</b></h2>
<p>Given a pointer to a JudyHS array (<b>PJHSArray</b>), free the entire array.</p>
<p>Return <b>Rc_word</b> set to the number of bytes freed and <b>PJHSArray</b> set to NULL.</p> <h2><b>ERRORS:</b> See: <i>Judy_3.htm#ERRORS</i></h2> <h2>EXAMPLES</h2>
<p>Show how to program with the JudyHS macros. This program will print duplicate lines and their line number from <i>stdin</i>.</p>

<pre>#include &lt;unistd.h&gt;
#include &lt;stdio.h&gt;
#include &lt;string.h&gt;
#include &lt;Judy.h&gt;</pre>
<pre>//  Compiled:
//  cc -O PrintDupLines.c -lJudy -o PrintDupLines</pre>
<pre>#define MAXLINE 1000000                 /* max fgets length of line */
uint8_t   Index[MAXLINE];               // string to check</pre>
<pre>int     // Usage:  PrintDupLines &lt; file
main()
{
    Pvoid_t   PJArray = (PWord_t)NULL;  // Judy array.
    PWord_t   PValue;                   // Judy array element pointer.
    Word_t    Bytes;                    // size of JudyHS array.
    Word_t    LineNumb = 0;             // current line number
    Word_t    Dups = 0;                 // number of duplicate lines</pre>
<pre>    while (fgets(Index, MAXLINE, stdin) != (char *)NULL)
    {
        LineNumb++;                     // line number</pre>
<pre>        // store string into array
        JHSI(PValue, PJArray, Index, strlen(Index)); 
        if (PValue == PJERR)            // See ERRORS section
        {
            fprintf(stderr, &quot;Out of memory -- exit\n&quot;);
            exit(1);
        }
        if (*PValue != 0)               // check if duplicate
        {
            Dups++;
            printf(&quot;Duplicate lines %lu:%lu:%s&quot;, *PValue, LineNumb, Index);
        }
        else
        {
            *PValue = LineNumb;         // store Line number
        }
    }
    printf(&quot;%lu Duplicates, free JudyHS array of %lu Lines\n&quot;, 
                    Dups, LineNumb - Dups);
    JHSFA(Bytes, PJArray);              // free JudyHS array
    printf(&quot;JudyHSFreeArray() free'ed %lu bytes of memory\n&quot;, Bytes);
    return (0);
}</pre> <h2>AUTHOR</h2>
<p>JudyHS was invented and implemented by Doug Baskins after retiring -Packard.</p> <h2>SEE ALSO</h2>
<p><i>Judy</i>(3), <i>Judy1</i>(3), <i>JudyL</i>(3), <i>JudySL</i>(3), <br/> <i>malloc()</i>, <br/> the Judy website, <i>http://judy.sourceforge.net</i>, for further information and Application Notes.</p>
