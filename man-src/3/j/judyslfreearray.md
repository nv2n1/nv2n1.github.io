---
title: "JudySLFreeArray(3)"
name: "judyslfreearray"
section: "3"
letter: "j"
url: "/docs/linux/man/3-judyslfreearray/"
description: "JudySL – C library for creating and accessing a dynamic array, using a null-terminated string as an index (associative array)"
---

<p>JudySL – C library for creating and accessing a dynamic array, using a null-terminated string as an index (associative array)</p> <h2>SYNOPSIS</h2>
<pre><code>PPvoid_t JudySLIns(      PPvoid_t PPJSLArray, const uint8_t * Index, PJError_t PJError);
int      JudySLDel(      PPvoid_t PPJSLArray, const uint8_t * Index, PJError_t PJError);
PPvoid_t JudySLGet(      Pcvoid_t  PJSLArray, const uint8_t * Index, PJError_t PJError);
Word_t   JudySLFreeArray(PPvoid_t PPJSLArray, PJError_t PJError);
PPvoid_t JudySLFirst(    Pcvoid_t  PJSLArray,       uint8_t * Index, PJError_t PJError);
PPvoid_t JudySLNext(     Pcvoid_t  PJSLArray,       uint8_t * Index, PJError_t PJError);
PPvoid_t JudySLLast(     Pcvoid_t  PJSLArray,       uint8_t * Index, PJError_t PJError);
PPvoid_t JudySLPrev(     Pcvoid_t  PJSLArray,       uint8_t * Index, PJError_t PJError);</code></pre><h2>DESCRIPTION</h2>
<p>A macro equivalent exists for each function call. Because the macro forms are sometimes faster and have a simpler error handling interface than the equivalent functions, they are the preferred way of calling the JudySL functions. See <i>JudySL</i>(3) for more information. The function call definitions are included here for completeness.</p>
<p>One of the difficulties in using the JudySL function calls lies in determining whether to pass a pointer or the address of a pointer. Since the functions that modify the JudySL array must also modify the pointer to the JudySL array, you must pass the address of the pointer rather than the pointer itself. This often leads to hard-to-debug programmatic errors. In practice, the macros allow the compiler to catch programming errors when pointers instead of addresses of pointers are passed.</p>
<p>The JudySL function calls have an additional parameter beyond those specified in the macro calls. This parameter is either a pointer to an error structure, or <b>NULL</b> (in which case the detailed error information is not returned).</p>
<p>In the following descriptions, the functions are described in terms of how the macros use them (only in the case of <b>#define JUDYERROR_NOTEST 1</b>). This is the suggested use of the macros after your program has been fully debugged. When the <b>JUDYERROR_NOTEST</b> macro is not specified, an error structure is declared to store error information returned from the JudySL functions when an error occurs.</p>
<p>Notice the placement of the <b>&amp;</b> in the different functions.</p>
<dl> 
<dt> <br/> <b>JudySLIns(&amp;PJSLArray, Index, &amp;JError)</b></dt> 

<dd> <pre>#define JSLI(PValue, PJSLArray, Index) \
   PValue = JudyLIns(&amp;PJSLArray, Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudySLDel(&amp;PJSLArray, Index, &amp;JError)</b></dt> 

<dd> <pre>#define JSLD(Rc_int, PJSLArray, Index) \
   Rc_int = JudySLDel(&amp;PJSLArray, Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudySLGet(PJSLArray, Index, &amp;JError)</b></dt> 

<dd> <pre>#define JSLG(PValue, PJSLArray, Index) \
   PValue = JudySLIns(PJSLArray, Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudySLFreeArray(&amp;PJSLArray, &amp;JError)</b></dt> 

<dd> <pre>#define JSLFA(Rc_word, PJSLArray) \
   Rc_word = JudySLFreeArray(&amp;PJSLArray, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudySLFirst(PJSLArray, Index, &amp;JError)</b></dt> 

<dd> <pre>#define JSLF(PValue, PJSLArray, Index) \
   PValue = JudySLFirst(PJSLArray, Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudySLNext(PJSLArray, Index, &amp;JError)</b></dt> 

<dd> <pre>#define JSLN(PValue, PJSLArray, Index) \
   PValue = JudySLNext(PJSLArray, Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudySLLast(PJSLArray, Index, &amp;JError)</b></dt> 

<dd> <pre>#define JSLL(PValue, PJSLArray, Index) \
   PValue = JudySLLast(PJSLArray, Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudySLPrev(PJSLArray, Index, &amp;JError)</b></dt> 

<dd> <pre>#define JSLP(PValue, PJSLArray, Index) \
   PValue = JudySLPrev(PJSLArray, Index, PJE0)</pre> </dd></dl>
<p>Definitions for all the Judy functions, the types <b>Pvoid_t</b>, <b>Pcvoid_t</b>, <b>PPvoid_t</b>, <b>Word_t </b>, <b>JError_t</b>, and <b>PJError_t</b>, the constants <b>NULL</b>, <b>JU_ERRNO_*</b>, <b>JERR</b>, <b>PPJERR</b>, and <b>PJE0</b> are provided in the <b>Judy.h</b> header file (/usr/include/Judy.h). <b>Note</b>: Callers should define JudySL arrays as type <b>Pvoid_t</b>, which can be passed by value to functions that take <b>Pcvoid_t</b> (constant <b>Pvoid_t</b>), and also by address to functions that take <b>PPvoid_t</b>.</p>
<p>The return type from most <b>JudySL</b> functions is <b>PPvoid_t</b> so that the values stored in the array can be pointers to other objects, which is a typical usage, or cast to a <b>Word_t *</b> when a pointer to a value is required instead of a pointer to a pointer.</p> <h2>AUTHOR</h2>
<p>Judy was invented by Doug Baskins and implemented -Packard.</p> <h2>SEE ALSO</h2>
<p><i>Judy</i>(3), <i>Judy1</i>(3), <i>JudyL</i>(3), <i>JudySL</i>(3), <i>JudyHS</i>(3), <br/> <i>malloc()</i>, <br/> the Judy website, <i>http://judy.sourceforge.net</i>, for more information and Application Notes.</p>
