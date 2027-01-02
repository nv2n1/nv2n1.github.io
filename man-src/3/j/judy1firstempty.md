---
title: "Judy1FirstEmpty(3)"
name: "judy1firstempty"
section: "3"
letter: "j"
url: "/docs/linux/man/3-judy1firstempty/"
description: "Judy1 – C library for creating and accessing a dynamic array of bits, using any value of a word as an index"
---

<p>Judy1 – C library for creating and accessing a dynamic array of bits, using any value of a word as an index</p> <h2>SYNOPSIS</h2>
<pre><code>int    Judy1Set(       PPvoid_t PPJ1Array, Word_t   Index,  PJError_t PJError);
int    Judy1Unset(     PPvoid_t PPJ1Array, Word_t   Index,  PJError_t PJError);
int    Judy1Test(      Pcvoid_t  PJ1Array, Word_t   Index,  PJError_t PJError);
Word_t Judy1Count(     Pcvoid_t  PJ1Array, Word_t   Index1, Word_t    Index2, PJError_t PJError);
int    Judy1ByCount(   Pcvoid_t  PJ1Array, Word_t   Nth,    Word_t * PIndex,  PJError_t PJError);
Word_t Judy1FreeArray( PPvoid_t PPJ1Array, PJError_t PJError);
Word_t Judy1MemUsed(   Pcvoid_t  PJ1Array);
int    Judy1First(     Pcvoid_t  PJ1Array, Word_t * PIndex, PJError_t PJError);
int    Judy1Next(      Pcvoid_t  PJ1Array, Word_t * PIndex, PJError_t PJError);
int    Judy1Last(      Pcvoid_t  PJ1Array, Word_t * PIndex, PJError_t PJError);
int    Judy1Prev(      Pcvoid_t  PJ1Array, Word_t * PIndex, PJError_t PJError);
int    Judy1FirstEmpty(Pcvoid_t  PJ1Array, Word_t * PIndex, PJError_t PJError);
int    Judy1NextEmpty( Pcvoid_t  PJ1Array, Word_t * PIndex, PJError_t PJError);
int    Judy1LastEmpty( Pcvoid_t  PJ1Array, Word_t * PIndex, PJError_t PJError);
int    Judy1PrevEmpty( Pcvoid_t  PJ1Array, Word_t * PIndex, PJError_t PJError);</code></pre><h2>DESCRIPTION</h2>
<p>A macro equivalent exists for each function call. Because the macro forms are sometimes faster and have a simpler error handling interface than the equivalent functions, they are the preferred way of calling the Judy1 functions. See <i>Judy1</i>(3) for more information. The function call definitions are included here for completeness.</p>
<p>One of the difficulties in using the Judy1 function calls lies in determining whether to pass a pointer or the address of a pointer. Since the functions that modify the Judy1 array must also modify the pointer to the Judy1 array, you must pass the address of the pointer rather than the pointer itself. This often leads to hard-to-debug programmatic errors. In practice, the macros allow the compiler to catch programming errors when pointers instead of addresses of pointers are passed.</p>
<p>The Judy1 function calls have an additional parameter beyond those specified in the macro calls. This parameter is either a pointer to an error structure, or <b>NULL</b> (in which case the detailed error information is not returned).</p>
<p>In the following descriptions, the functions are described in terms of how the macros use them (only in the case of <b>#define JUDYERROR_NOTEST 1</b>). This is the suggested use of the macros after your program has been fully debugged. When the <b>JUDYERROR_NOTEST</b> macro is not specified, an error structure is declared to store error information returned from the Judy1 functions when an error occurs.</p>
<p>Notice the placement of the <b>&amp;</b> in the different functions.</p>
<dl> 
<dt> <br/> <b>Judy1Set(&amp;PJ1Array, Index, &amp;JError)</b></dt> 

<dd> <pre>#define J1S(Rc_int, PJ1Array, Index) \
   Rc_int = Judy1Set(&amp;PJ1Array, Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>Judy1Unset(&amp;PJ1Array, Index, &amp;JError)</b></dt> 

<dd> <pre>#define J1U(Rc_int, PJ1Array, Index) \
   Rc_int = Judy1Unset(&amp;PJ1Array, Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>Judy1Test(PJ1Array, Index, &amp;JError)</b></dt> 

<dd> <pre>#define J1T(Rc_int, PJ1Array, Index) \
   Rc_int = Judy1Test(PJ1Array, Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>Judy1Count(PJ1Array, Index1, Index2, &amp;JError)</b></dt> 

<dd> <pre>#define J1C(Rc_word, PJ1Array, Index1, Index2) \
   Rc_word = Judy1Count(PJ1Array, Index1, Index2, PJE0)</pre> </dd> 
 
<dd>  A return value of 0 can be an error, valid as a count, or it can indicate a special case for a fully-populated array (32-bit machines only). If necessary, the following code can be used to disambiguate this return:</dd> 
 
<dd> <pre>JError_t JError;</pre> </dd> 
 
<dd> <pre>Rc_word = Judy1Count(PJ1Array, Index1, Index2, &amp;JError);
if (Rc_word == 0)
{
    if (JU_ERRNO(&amp;JError) == JU_ERRNO_NONE)
        printf(&quot;Judy1 array population == 0\n&quot;);
    if (JU_ERRNO(&amp;JError) == JU_ERRNO_FULL)
        printf(&quot;Judy1 array population == 2^32\n&quot;);
    if (JU_ERRNO(&amp;JError) == JU_ERRNO_NULLPPARRAY)
        goto NullArray;
    if (JU_ERRNO(&amp;JError) &gt;  JU_ERRNO_NFMAX)
        goto Null_or_CorruptArray;
}</pre> </dd></dl>
<dl> 
<dt> <br/> <b>Judy1ByCount(PJ1Array, Nth, &amp;Index, &amp;JError)</b></dt> 

<dd> <pre>#define J1BC(Rc_int, PJ1Array, Nth, Index) \
   Rc_int = Judy1ByCount(PJ1Array, Nth, &amp;Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>Judy1FreeArray(&amp;PJ1Array, &amp;JError)</b></dt> 

<dd> <pre>#define J1FA(Rc_word, PJ1Array) \
   Rc_word = Judy1FreeArray(&amp;PJ1Array, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>Judy1MemUsed(PJ1Array)</b></dt> 

<dd> <pre>#define J1MU(Rc_word, PJ1Array) \
   Rc_word = Judy1MemUsed(PJ1Array)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>Judy1First(PJ1Array, &amp;Index, &amp;JError)</b></dt> 

<dd> <pre>#define J1F(Rc_int, PJ1Array, Index) \
   Rc_int = Judy1First(PJ1Array, &amp;Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>Judy1Next(PJ1Array, &amp;Index, &amp;JError)</b></dt> 

<dd> <pre>#define J1N(Rc_int, PJ1Array, Index) \
   Rc_int = Judy1Next(PJ1Array, &amp;Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>Judy1Last(PJ1Array, &amp;Index, &amp;JError)</b></dt> 

<dd> <pre>#define J1L(Rc_int, PJ1Array, Index) \
   Rc_int = Judy1Last(PJ1Array, &amp;Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>Judy1Prev(PJ1Array, &amp;Index, &amp;JError)</b></dt> 

<dd> <pre>#define J1P(Rc_int, PJ1Array, Index) \
   Rc_int = Judy1Prev(PJ1Array, &amp;Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>Judy1FirstEmpty(PJ1Array, &amp;Index, &amp;JError)</b></dt> 

<dd> <pre>#define J1FE(Rc_int, PJ1Array, Index) \
   Rc_int = Judy1FirstEmpty(PJ1Array, &amp;Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>Judy1NextEmpty(PJ1Array, &amp;Index, &amp;JError)</b></dt> 

<dd> <pre>#define J1NE(Rc_int, PJ1Array, Index) \
   Rc_int = Judy1NextEmpty(PJ1Array, &amp;Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>Judy1LastEmpty(PJ1Array, &amp;Index, &amp;JError)</b></dt> 

<dd> <pre>#define J1LE(Rc_int, PJ1Array, Index) \
   Rc_int = Judy1LastEmpty(PJ1Array, &amp;Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>Judy1PrevEmpty(PJ1Array, &amp;Index, &amp;JError)</b></dt> 

<dd> <pre>#define J1PE(Rc_int, PJ1Array, Index) \
   Rc_int = Judy1PrevEmpty(PJ1Array, &amp;Index, PJE0)</pre> </dd></dl>
<p>Definitions for all of the Judy functions, the types <b>Pvoid_t</b>, <b>Pcvoid_t</b>, <b>PPvoid_t</b>, <b>Word_t</b>, <b>JError_t</b>, and <b>PJError_t</b>, the constants <b>NULL</b>, <b>JU_ERRNO_*</b>, <b>JERR</b>, and <b>PJE0</b>, are provided in the <b>Judy.h</b> header file (/usr/include/Judy.h). <b>Note</b>: Callers should define Judy1 arrays as type <b>Pvoid_t</b>, which can be passed by value to functions that take <b>Pcvoid_t</b> (constant <b>Pvoid_t</b>), and also by address to functions that take <b>PPvoid_t</b>.</p> <h2>AUTHOR</h2>
<p>Judy was invented by Doug Baskins and implemented -Packard.</p> <h2>SEE ALSO</h2>
<p><i>Judy</i>(3), <i>JudyL</i>(3), <i>JudySL</i>(3), <i>JudyHS</i>(3), <br/> <i>malloc()</i>, <br/> the Judy website, <i>http://judy.sourceforge.net</i>, for more information and Application Notes.</p>
