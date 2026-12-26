---
title: "tk_getselection(3)"
name: "tk_getselection"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_getselection/"
description: "Tk_GetSelection – retrieve the contents of a selection"
---

<p>Tk_GetSelection – retrieve the contents of a selection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
int
Tk_GetSelection(interp, tkwin, selection, target, proc, clientData)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter to use for reporting errors.</dd> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Window on whose behalf to retrieve the selection (determines display from which to retrieve).</dd> 
<dt>Atom <i>selection</i> (in)</dt> 
<dd>The name of the selection to be retrieved.</dd> 
<dt>Atom <i>target</i> (in)</dt> 
<dd>Form in which to retrieve selection.</dd> 
<dt>Tk_GetSelProc <i>*proc</i> (in)</dt> 
<dd>Procedure to invoke to process pieces of the selection as they are retrieved.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>Arbitrary one-word value to pass to <i>proc</i>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_GetSelection</b> retrieves the selection specified by the atom <i>selection</i> in the format specified by <i>target</i>. The selection may actually be retrieved in several pieces; as each piece is retrieved, <i>proc</i> is called to process the piece. <i>Proc</i> should have arguments and result that match the type <b>Tk_GetSelProc</b>:</p>
 <pre>typedef int <b>Tk_GetSelProc</b>(
        ClientData <i>clientData</i>,
        Tcl_Interp *<i>interp</i>,
        char *<i>portion</i>);</pre> <p>The <i>clientData</i> and <i>interp</i> parameters to <i>proc</i> will be copies of the corresponding arguments to <b>Tk_GetSelection</b>. <i>Portion</i> will be a pointer to a string containing part or all of the selection. For large selections, <i>proc</i> will be called several times with successive portions of the selection. The X Inter-Client Communication Conventions Manual allows a selection to be returned in formats other than strings, e.g. as an array of atoms or integers. If this happens, Tk converts the selection back into a string before calling <i>proc</i>. If a selection is returned as an array of atoms, Tk converts it to a string containing the atom names separated by white space. For any other format besides string, Tk converts a selection to a string containing hexadecimal values separated by white space.</p>
<p><b>Tk_GetSelection</b> returns to its caller when the selection has been completely retrieved and processed by <i>proc</i>, or when a fatal error has occurred (e.g. the selection owner did not respond promptly). <b>Tk_GetSelection</b> normally returns <b>TCL_OK</b>; if an error occurs, it returns <b>TCL_ERROR</b> and leaves an error message in interpreter <i>interp</i>'s result. <i>Proc</i> should also return either <b>TCL_OK</b> or <b>TCL_ERROR</b>. If <i>proc</i> encounters an error in dealing with the selection, it should leave an error message in the interpreter result and return <b>TCL_ERROR</b>; this will abort the selection retrieval.</p> <h2>KEYWORDS</h2>
<p>format, get, selection retrieval</p>
