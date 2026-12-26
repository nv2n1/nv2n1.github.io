---
title: "tk_setclassprocs(3)"
name: "tk_setclassprocs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_setclassprocs/"
description: "Tk_SetClassProcs – register widget specific procedures"
---

<p>Tk_SetClassProcs – register widget specific procedures</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_SetClassProcs(tkwin, procs, instanceData)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window to modify.</dd> 
<dt>const Tk_ClassProcs <i>*procs</i> (in)</dt> 
<dd>Pointer to data structure containing widget specific procedures. The data structure pointed to by <i>procs</i> must be static: Tk keeps a reference to it as long as the window exists.</dd> 
<dt>ClientData <i>instanceData</i> (in)</dt> 
<dd>Arbitrary one-word value to pass to widget callbacks.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_SetClassProcs</b> is called to register a set of procedures that are used as callbacks in different places.</p>
<p>The structure pointed to by <i>procs</i> contains the following:</p> <pre>typedef struct Tk_ClassProcs {
    unsigned int <i>size</i>;
    Tk_ClassWorldChangedProc *<i>worldChangedProc</i>;
    Tk_ClassCreateProc *<i>createProc</i>;
    Tk_ClassModalProc *<i>modalProc</i>;
} <b>Tk_ClassProcs</b>;</pre><p>The <i>size</i> field is used to simplify future expansion of the structure. It should always be set to (literally) <b>sizeof(Tk_ClassProcs)</b>.</p><p><i>worldChangedProc</i> is invoked when the system has altered in some way that requires some reaction from the widget. For example, when a font alias (see the <b>font</b> manual entry) is reconfigured, widgets configured to use that font alias must update their display accordingly. <i>worldChangedProc</i> should have arguments and results that match the type <b>Tk_ClassWorldChangedProc</b>:</p> <pre>typedef void <b>Tk_ClassWorldChangedProc</b>(
        ClientData <i>instanceData</i>);</pre><p>The <i>instanceData</i> parameter passed to the <i>worldChangedProc</i> will be identical to the <i>instanceData</i> parameter passed to <b>Tk_SetClassProcs</b>.</p><p><i>createProc</i> is used to create platform-dependent windows. It is invoked by <b>Tk_MakeWindowExist</b>. <i>createProc</i> should have arguments and results that match the type <b>Tk_ClassCreateProc</b>:</p> <pre>typedef Window <b>Tk_ClassCreateProc</b>(
        Tk_Window <i>tkwin</i>,
        Window <i>parent</i>,
        ClientData <i>instanceData</i>);</pre><p>The <i>tkwin</i> and <i>instanceData</i> parameters will be identical to the <i>tkwin</i> and <i>instanceData</i> parameters passed to <b>Tk_SetClassProcs</b>. The <i>parent</i> parameter will be the parent of the window to be created. The <i>createProc</i> should return the created window.</p><p><i>modalProc</i> is invoked after all bindings on a widget have been triggered in order to handle a modal loop. <i>modalProc</i> should have arguments and results that match the type <b>Tk_ClassModalProc</b>:</p> <pre>typedef void <b>Tk_ClassModalProc</b>(
        Tk_Window <i>tkwin</i>,
        XEvent *<i>eventPtr</i>);</pre><p>The <i>tkwin</i> parameter to <i>modalProc</i> will be identical to the <i>tkwin</i> parameter passed to <b>Tk_SetClassProcs</b>. The <i>eventPtr</i> parameter will be a pointer to an XEvent structure describing the event being processed.</p><h2>KEYWORDS</h2>
<p>callback, class</p>
