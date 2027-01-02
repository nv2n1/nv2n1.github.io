---
title: "JudyHSFreeArray(3)"
name: "judyhsfreearray"
section: "3"
letter: "j"
url: "/docs/linux/man/3-judyhsfreearray/"
description: "JudyHS – C library for creating and accessing a dynamic array, using an array-of-bytes of a length: Length as an Index and a word as a Value."
---

<p>JudyHS – C library for creating and accessing a dynamic array, using an array-of-bytes of a length: <b>Length</b> as an <b>Index</b> and a word as a <b>Value</b>.</p> <h2>SYNOPSIS</h2>
<pre><code>PPvoid_t JudyHSIns(PPvoid_t PPJHS, void *Index, Word_t Length, PJError_t PJError);
int      JudyHSDel(PPvoid_t PPJHS, void *Index, Word_t Length, PJError_t PJError);
PPvoid_t JudyHSGet(Pcvoid_t  PJHS, void *Index, Word_t Length, PJError_t PJError);
Word_t   JudyHSFreeArray(PPvoid_t PPJHS, PJError_t PJError);</code></pre><h2>DESCRIPTION</h2>
<p>A macro equivalent exists for each function call. Because the macro forms are sometimes faster and have a simpler error handling interface than the equivalent functions, they are the preferred way of calling the JudyHS functions. See <i>JudyHS</i>(3) for more information. The function call definitions are included here for completeness.</p>
<p>One of the difficulties in using the JudyHS function calls lies in determining whether to pass a pointer or the address of a pointer. Since the functions that modify the JudyHS array must also modify the pointer to the JudyHS array, you must pass the address of the pointer rather than the pointer itself. This often leads to hard-to-debug programmatic errors. In practice, the macros allow the compiler to catch programming errors when pointers instead of addresses of pointers are passed.</p>
<p>The JudyHS function calls have an additional parameter beyond those specified in the macro calls. This parameter is either a pointer to an error structure, or <b>NULL</b> (in which case the error information is not returned -- only <b>PJERR</b> in the return parameter).</p>
<p>In the following descriptions, the functions are described in terms of how the macros use them. This is the suggested use of the macros after your program has been fully debugged. When the <b>JUDYERROR_NOTEST</b> macro is not specified, an error structure is declared to store error information returned from the JudyHS functions when an error occurs.</p>
<p>Notice the placement of the <b>&amp;</b> in the different functions.</p>
<dl> 
<dt> <br/> <b>JudyHSIns(&amp;PJHS, Index, Length, &amp;JError)</b></dt> 

<dd> <pre>#define JHSI(PValue, PJHS, Index) \
   PValue = JudyLIns(&amp;PJHS, Index, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudyHSDel(&amp;PJHS, Index, Length, &amp;JError)</b></dt> 

<dd> <pre>#define JHSD(Rc_int, PJHS, Index, Length) \
   Rc_int = JudyHSDel(&amp;PJHS, Index, Length, PJE0)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudyHSGet(PJHS, Index, Length)</b></dt> 

<dd> <pre>#define JHSG(PValue, PJHS, Index, Length) \
   PValue = JudyHSIns(PJHS, Index, Length)</pre> </dd></dl>
<dl> 
<dt> <br/> <b>JudyHSFreeArray(&amp;PJHS, &amp;JError)</b></dt> 

<dd> <pre>#define JHSFA(Rc_word, PJHS) \
   Rc_word = JudyHSFreeArray(&amp;PJHS, PJE0)</pre> </dd></dl>
<p>Definitions for all the Judy functions, the types <b>Pvoid_t</b>, <b>Pcvoid_t</b>, <b>PPvoid_t</b>, <b>Word_t </b>, <b>JError_t</b>, and <b>PJError_t</b>, the constants <b>NULL</b>, <b>JU_ERRNO_*</b>, <b>JERR</b>, <b>PPJERR</b>, and <b>PJE0</b> are provided in the <b>Judy.h</b> header file (/usr/include/Judy.h). <b>Note</b>: Callers should define JudyHS arrays as type <b>Pvoid_t</b>, which can be passed by value to functions that take <b>Pcvoid_t</b> (constant <b>Pvoid_t</b>), and also by address to functions that take <b>PPvoid_t</b>.</p>
<p>The return type from most <b>JudyHS</b> functions is <b>PPvoid_t</b> so that the values stored in the array can be pointers to other objects, which is a typical usage, or cast to a <b>Word_t *</b> when a pointer to a value is required instead of a pointer to a pointer.</p> <h2>AUTHOR</h2>
<p>JudyHS was invented and implemented by Doug Baskins after retiring -Packard.</p> <h2>SEE ALSO</h2>
<p><i>Judy</i>(3), <i>Judy1</i>(3), <i>JudyL</i>(3), <i>JudySL</i>(3), <i>JudyHS</i>(3), <br/> <i>malloc()</i>, <br/> the Judy website, <i>http://judy.sourceforge.net</i>, for more information and Application Notes.</p>
