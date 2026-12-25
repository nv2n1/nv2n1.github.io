---
title: "tk_freegc(3)"
name: "tk_freegc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_freegc/"
description: "Tk_GetGC, Tk_FreeGC – maintain database of read-only graphics contexts"
---

<p>Tk_GetGC, Tk_FreeGC – maintain database of read-only graphics contexts</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
GC
Tk_GetGC(tkwin, valueMask, valuePtr)
Tk_FreeGC(display, gc)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window in which the graphics context will be used.</dd> 
<dt>unsigned long <i>valueMask</i> (in)</dt> 
<dd>Mask of bits (such as <b>GCForeground</b> or <b>GCStipple</b>) indicating which fields of <i>*valuePtr</i> are valid.</dd> 
<dt>XGCValues <i>*valuePtr</i> (in)</dt> 
<dd>Pointer to structure describing the desired values for the graphics context.</dd> 
<dt>Display <i>*display</i> (in)</dt> 
<dd>Display for which <i>gc</i> was allocated.</dd> 
<dt>GC <i>gc</i> (in)</dt> 
<dd>X identifier for graphics context that is no longer needed. Must have been allocated by <b>Tk_GetGC</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_GetGC</b> and <b>Tk_FreeGC</b> manage a collection of graphics contexts being used by an application. The procedures allow graphics contexts to be shared, thereby avoiding the server overhead that would be incurred if a separate GC were created for each use. <b>Tk_GetGC</b> takes arguments describing the desired graphics context and returns an X identifier for a GC that fits the description. The graphics context that is returned will have default values in all of the fields not specified explicitly by <i>valueMask</i> and <i>valuePtr</i>.</p>
<p><b>Tk_GetGC</b> maintains a database of all the graphics contexts it has created. Whenever possible, a call to <b>Tk_GetGC</b> will return an existing graphics context rather than creating a new one. This approach can substantially reduce server overhead, so <b>Tk_GetGC</b> should generally be used in preference to the Xlib procedure <b>XCreateGC</b>, which creates a new graphics context on each call.</p>
<p>Since the return values of <b>Tk_GetGC</b> are shared, callers should never modify the graphics contexts returned by <b>Tk_GetGC</b>. If a graphics context must be modified dynamically, then it should be created by calling <b>XCreateGC</b> instead of <b>Tk_GetGC</b>.</p>
<p>When a graphics context is no longer needed, <b>Tk_FreeGC</b> should be called to release it. There should be exactly one call to <b>Tk_FreeGC</b> for each call to <b>Tk_GetGC</b>. When a graphics context is no longer in use anywhere (i.e. it has been freed as many times as it has been gotten) <b>Tk_FreeGC</b> will release it to the X server and delete it from the database.</p> <h2>KEYWORDS</h2>
<p>graphics context</p>
