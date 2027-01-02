---
title: "JudyLFirstEmpty(3)"
name: "judylfirstempty"
section: "3"
letter: "j"
url: "/docs/linux/man/3-judylfirstempty/"
description: "JudyL – C library for creating and accessing a dynamic array of words, using any value of a word as an index"
---

<p>JudyL – C library for creating and accessing a dynamic array of words, using any value of a word as an index</p> <h2>SYNOPSIS</h2>
<pre><code>PPvoid_t JudyLIns(       PPvoid_t PPJLArray, Word_t    Index, PJError_t PJError);
int      JudyLDel(       PPvoid_t PPJLArray, Word_t    Index, PJError_t PJError);
PPvoid_t JudyLGet(       Pcvoid_t  PJLArray, Word_t    Index, PJError_t PJError);
Word_t   JudyLCount(     Pcvoid_t  PJLArray, Word_t    Index1, Word_t    Index2, PJError_t PJError);
PPvoid_t JudyLByCount(   Pcvoid_t  PJLArray, Word_t    Nth,  Word_t * PIndex,  PJError_t PJError);
Word_t   JudyLFreeArray( PPvoid_t PPJLArray, PJError_t PJError);
Word_t   JudyLMemUsed(   Pcvoid_t  PJLArray);
PPvoid_t JudyLFirst(     Pcvoid_t  PJLArray, Word_t * PIndex, PJError_t PJError);
PPvoid_t JudyLNext(      Pcvoid_t  PJLArray, Word_t * PIndex, PJError_t PJError);
PPvoid_t JudyLLast(      Pcvoid_t  PJLArray, Word_t * PIndex, PJError_t PJError);
PPvoid_t JudyLPrev(      Pcvoid_t  PJLArray, Word_t * PIndex, PJError_t PJError);
int      JudyLFirstEmpty(Pcvoid_t  PJLArray, Word_t * PIndex, PJError_t PJError);
int      JudyLNextEmpty( Pcvoid_t  PJLArray, Word_t * PIndex, PJError_t PJError);
int      JudyLLastEmpty( Pcvoid_t  PJLArray, Word_t * PIndex, PJError_t PJError);
int      JudyLPrevEmpty( Pcvoid_t  PJLArray, Word_t * PIndex, PJError_t PJError);</code></pre><h2>DESCRIPTION</h2>
<p>A macro equivalent exists for each function call. Because the macro forms are sometimes faster and have a simpler error handling interface than the equivalent functions, they are the preferred way of calling the JudyL functions. See <i>JudyL</i>(3) for more information. The function call definitions are included here for completeness.</p>
<p>One of the difficulties in using the JudyL function calls lies in determining whether to pass a pointer or the address of a pointer. Since the functions that modify the JudyL array must also modify the pointer to the JudyL array, you must pass the address of the pointer rather than the pointer itself. This often leads to hard-to-debug programmatic errors. In practice, the macros allow the compiler to catch programming errors when pointers instead of addresses of pointers are passed.</p>
<p>The JudyL function calls have an additional parameter beyond those specified in the macro calls. This parameter is either a pointer to an error structure, or <b>NULL</b> (in which case the detailed error information is not returned).</p>
<p>In the following descriptions, the functions are described in terms of how the macros use them (only in the case of <b>#define JUDYERROR_NOTEST 1</b>). This is the suggested use of the macros after your program has been fully debugged. When the <b>JUDYERROR_NOTEST</b> macro is not specified, an error structure is declared to store error information returned from the JudyL functions when an error occurs.</p>
<p>Notice the placement of the <b>&amp;</b> in the different functions.</p>
<dl> 
<dt> <br/> <b>JudyLIns(&amp;PJLArray, Index, &amp;JError)</b></dt> 

<dd> <pre>#define JLI(PValue, PJLArray, Index)  \
   PValue = JudyLIns(&amp;PJLArray, Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudyLDel(&amp;PJLArray, Index, &amp;JError)</b></dt> 

<dd> <pre>#define JLD(Rc_int, PJLArray, Index)  \
   Rc_int = JudyLDel(&amp;PJLArray, Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudyLGet(PJLArray, Index, &amp;JError)</b></dt> 

<dd> <pre>#define JLG(PValue, PJLArray, Index)  \
   PValue = JudyLGet(PJLArray, Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudyLCount(PJLArray, Index1, Index2, &amp;JError)</b></dt> 

<dd> <pre>#define JLC(Rc_word, PJLArray, Index1, Index2)  \
   Rc_word = JudyLCount(PJLArray, Index1, Index2, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudyLByCount(PJLArray, Nth, &amp;Index, &amp;JError)</b></dt> 

<dd> <pre>#define JLBC(PValue, PJLArray, Nth, Index) \
   PValue = JudyLByCount(PJLArray, Nth, &amp;Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudyLFreeArray(&amp;PJLArray, &amp;JError)</b></dt> 

<dd> <pre>#define JLFA(Rc_word, PJLArray) \
   Rc_word = JudyLFreeArray(&amp;PJLArray, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudyLMemUsed(PJLArray)</b></dt> 

<dd> <pre>#define JLMU(Rc_word, PJLArray) \
   Rc_word = JudyLMemUsed(PJLArray)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudyLFirst(PJLArray, &amp;Index, &amp;JError)</b></dt> 

<dd> <pre>#define JLF(PValue, PJLArray, Index) \
   PValue = JudyLFirst(PJLArray, &amp;Index, PJEO)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudyLNext(PJLArray, &amp;Index, &amp;JError)</b></dt> 

<dd> <pre>#define JLN(PValue, PJLArray, Index) \
   PValue = JudyLNext(PJLArray, &amp;Index, PJEO)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudyLLast(PJLArray, &amp;Index, &amp;JError)</b></dt> 

<dd> <pre>#define JLL(PValue, PJLArray, Index) \
   PValue = JudyLLast(PJLArray, &amp;Index, PJEO)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudyLPrev(PJLArray, &amp;Index, &amp;JError)</b></dt> 

<dd> <pre>#define JLP(PValue, PJLArray, Index) \
   PValue = JudyLPrev(PJLArray, &amp;Index, PJEO)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudyLFirstEmpty(PJLArray, &amp;Index, &amp;JError)</b></dt> 

<dd> <pre>#define JLFE(Rc_int, PJLArray, Index) \
   Rc_int = JudyLFirstEmpty(PJLArray, &amp;Index, PJEO)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudyLNextEmpty(PJLArray, &amp;Index, &amp;JError)</b></dt> 

<dd> <pre>#define JLNE(Rc_int, PJLArray, Index) \
   Rc_int = JudyLNextEmpty(PJLArray, &amp;Index, PJEO)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudyLLastEmpty(PJLArray, &amp;Index, &amp;JError)</b></dt> 

<dd> <pre>#define JLLE(Rc_int, PJLArray, Index) \
   Rc_int = JudyLLastEmpty(PJLArray, &amp;Index, PJEO)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudyLPrevEmpty(PJLArray, &amp;Index, &amp;JError)</b></dt> 

<dd> <pre>#define JLPE(Rc_int, PJLArray, Index) \
   Rc_int = JudyLPrevEmpty(PJLArray, &amp;Index, PJEO)</pre> </dd></dl>
<p>Definitions for all the Judy functions, the types <b>Pvoid_t</b>, <b>Pcvoid_t</b>, <b>PPvoid_t</b>, <b>Word_t</b>, <b>JError_t</b>, and <b>PJError_t</b>, the constants <b>NULL</b>, <b>JU_ERRNO_*</b>, <b>JERR</b>, <b>PPJERR</b>, and <b>PJE0</b>, are provided in the <b>Judy.h</b> header file (/usr/include/Judy.h). <b>Note</b>: Callers should define JudyL arrays as type <b>Pvoid_t</b>, which can be passed by value to functions that take <b>Pcvoid_t</b> (constant <b>Pvoid_t</b>), and also by address to functions that take <b>PPvoid_t</b>.</p>
<p>The return type from most <b>JudyL</b> functions is <b>PPvoid_t</b> so that the values stored in the array can be pointers to other objects, which is a typical usage, or cast to a <b>Word_t *</b> when a pointer to a <b>Value</b> is required instead of a pointer to a pointer.</p> <h2>AUTHOR</h2>
<p>Judy was invented by Doug Baskins and implemented -Packard.</p> <h2>SEE ALSO</h2>
<p><i>Judy</i>(3), <i>Judy1</i>(3), <i>JudyL</i>(3), <i>JudySL</i>(3), <i>JudyHS</i>(3), <br/> <i>malloc()</i>, <br/> the Judy website, <i>http://judy.sourceforge.net</i>, for more information and Application Notes.</p>
