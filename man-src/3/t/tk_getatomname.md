---
title: "tk_getatomname(3)"
name: "tk_getatomname"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_getatomname/"
description: "Tk_InternAtom, Tk_GetAtomName – manage cache of X atoms"
---

<p>Tk_InternAtom, Tk_GetAtomName – manage cache of X atoms</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Atom
Tk_InternAtom(tkwin, name)
const char *
Tk_GetAtomName(tkwin, atom)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window. Used to map atom or name relative to a particular display.</dd> 
<dt>const char <i>*name</i> (in)</dt> 
<dd>String name for which atom is desired.</dd> 
<dt>Atom <i>atom</i> (in)</dt> 
<dd>Atom for which corresponding string name is desired.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures are similar to the Xlib procedures <b>XInternAtom</b> and <b>XGetAtomName</b>. <b>Tk_InternAtom</b> returns the atom identifier associated with string given by <i>name</i>; the atom identifier is only valid for the display associated with <i>tkwin</i>. <b>Tk_GetAtomName</b> returns the string associated with <i>atom</i> on <i>tkwin</i>'s display. The string returned by <b>Tk_GetAtomName</b> is in Tk's storage: the caller need not free this space when finished with the string, and the caller should not modify the contents of the returned string. If there is no atom <i>atom</i> on <i>tkwin</i>'s display, then <b>Tk_GetAtomName</b> returns the string “?bad atom?”.</p>
<p>Tk caches the information returned by <b>Tk_InternAtom</b> and <b>Tk_GetAtomName</b> so that future calls for the same information can be serviced from the cache without contacting the server. Thus <b>Tk_InternAtom</b> and <b>Tk_GetAtomName</b> are generally much faster than their Xlib counterparts, and they should be used in place of the Xlib procedures.</p> <h2>KEYWORDS</h2>
<p>atom, cache, display</p>
