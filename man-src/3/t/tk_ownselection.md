---
title: "tk_ownselection(3)"
name: "tk_ownselection"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_ownselection/"
description: "Tk_OwnSelection – make a window the owner of the primary selection"
---

<p>Tk_OwnSelection – make a window the owner of the primary selection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_OwnSelection(tkwin, selection, proc, clientData)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Window that is to become new selection owner.</dd> 
<dt>Atom <i>selection</i> (in)</dt> 
<dd>The name of the selection to be owned, such as XA_PRIMARY.</dd> 
<dt>Tk_LostSelProc <i>*proc</i> (in)</dt> 
<dd>Procedure to invoke when <i>tkwin</i> loses selection ownership later.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>Arbitrary one-word value to pass to <i>proc</i>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_OwnSelection</b> arranges for <i>tkwin</i> to become the new owner of the selection specified by the atom <i>selection</i>. After this call completes, future requests for the selection will be directed to handlers created for <i>tkwin</i> using <b>Tk_CreateSelHandler</b>. When <i>tkwin</i> eventually loses the selection ownership, <i>proc</i> will be invoked so that the window can clean itself up (e.g. by unhighlighting the selection). <i>Proc</i> should have arguments and result that match the type <b>Tk_LostSelProc</b>:</p> <pre>typedef void <b>Tk_LostSelProc</b>(
        ClientData <i>clientData</i>);</pre><p>The <i>clientData</i> parameter to <i>proc</i> is a copy of the <i>clientData</i> argument given to <b>Tk_OwnSelection</b>, and is usually a pointer to a data structure containing application-specific information about <i>tkwin</i>.</p><h2>KEYWORDS</h2>
<p>own, selection owner</p>
