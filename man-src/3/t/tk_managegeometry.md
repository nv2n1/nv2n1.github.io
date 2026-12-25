---
title: "tk_managegeometry(3)"
name: "tk_managegeometry"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_managegeometry/"
description: "Tk_ManageGeometry – arrange to handle geometry requests for a window"
---

<p>Tk_ManageGeometry – arrange to handle geometry requests for a window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_ManageGeometry(tkwin, mgrPtr, clientData)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window to be managed.</dd> 
<dt>const Tk_GeomMgr <i>*mgrPtr</i> (in)</dt> 
<dd>Pointer to data structure containing information about the geometry manager, or NULL to indicate that <i>tkwin</i>'s geometry should not be managed anymore. The data structure pointed to by <i>mgrPtr</i> must be static: Tk keeps a reference to it as long as the window is managed.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>Arbitrary one-word value to pass to geometry manager callbacks.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_ManageGeometry</b> arranges for a particular geometry manager, described by the <i>mgrPtr</i> argument, to control the geometry of a particular content window, given by <i>tkwin</i>. If <i>tkwin</i> was previously managed by some other geometry manager, the previous manager loses control in favor of the new one. If <i>mgrPtr</i> is NULL, geometry management is cancelled for <i>tkwin</i>.</p>
<p>The structure pointed to by <i>mgrPtr</i> contains information about the geometry manager:</p> <pre>typedef struct {
    const char *<i>name</i>;
    Tk_GeomRequestProc *<i>requestProc</i>;
    Tk_GeomLostSlaveProc *<i>lostSlaveProc</i>;
} <b>Tk_GeomMgr</b>;</pre><p>The <i>name</i> field is the textual name for the geometry manager, such as <b>pack</b> or <b>place</b>; this value will be returned by the command <b>winfo manager</b>.</p><p><i>requestProc</i> is a procedure in the geometry manager that will be invoked whenever <b>Tk_GeometryRequest</b> is called by the content window to change its desired geometry. <i>requestProc</i> should have arguments and results that match the type <b>Tk_GeomRequestProc</b>:</p> <pre>typedef void <b>Tk_GeomRequestProc</b>(
        ClientData <i>clientData</i>,
        Tk_Window <i>tkwin</i>);</pre><p>The parameters to <i>requestProc</i> will be identical to the corresponding parameters passed to <b>Tk_ManageGeometry</b>. <i>clientData</i> usually points to a data structure containing application-specific information about how to manage <i>tkwin</i>'s geometry.</p><p>The <i>lostSlaveProc</i> field of <i>mgrPtr</i> points to another procedure in the geometry manager. Tk will invoke <i>lostSlaveProc</i> if some other manager calls <b>Tk_ManageGeometry</b> to claim <i>tkwin</i> away from the current geometry manager. <i>lostSlaveProc</i> is not invoked if <b>Tk_ManageGeometry</b> is called with a NULL value for <i>mgrPtr</i> (presumably the current geometry manager has made this call, so it already knows that the window is no longer managed), nor is it called if <i>mgrPtr</i> is the same as the window's current geometry manager. <i>lostSlaveProc</i> should have arguments and results that match the following prototype:</p> <pre>typedef void <b>Tk_GeomLostSlaveProc</b>(
        ClientData <i>clientData</i>,
        Tk_Window <i>tkwin</i>);</pre><p>The parameters to <i>lostSlaveProc</i> will be identical to the corresponding parameters passed to <b>Tk_ManageGeometry</b>.</p><h2>KEYWORDS</h2>
<p>callback, geometry, managed, request, unmanaged</p>
