---
title: "tcl_findsymbol(3)"
name: "tcl_findsymbol"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_findsymbol/"
description: "Tcl_LoadFile, Tcl_FindSymbol – platform-independent dynamic library loading"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_LoadFile, Tcl_FindSymbol - platform-independent dynamic library loading</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_LoadFile(interp, pathPtr, symbols, flags, procPtrs, loadHandlePtr)
void *
Tcl_FindSymbol(interp, loadHandle, symbol)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter to use for reporting error messages.</dd> 
<dt>Tcl_Obj <i>*pathPtr</i> (in)</dt> 
<dd>The name of the file to load. If it is a single name, the library search path of the current environment will be used to resolve it.</dd> 
<dt>const char *const <i>symbols[]</i> (in)</dt> 
<dd>Array of names of symbols to be resolved during the load of the library, or NULL if no symbols are to be resolved. If an array is given, the last entry in the array must be NULL.</dd> 
<dt>int <i>flags</i> (in)</dt> 
<dd>The value should normally be 0, but <i>TCL_LOAD_GLOBAL</i> or <i>TCL_LOAD_LAZY</i> or a combination of those two is allowed as well.</dd> 
<dt>void <i>*procPtrs</i> (out)</dt> 
<dd>Points to an array that will hold the addresses of the functions described in the <i>symbols</i> argument. Should be NULL if no symbols are to be resolved.</dd> 
<dt>Tcl_LoadHandle <i>*loadHandlePtr</i> (out)</dt> 
<dd>Points to a variable that will hold the handle to the abstract token describing the library that has been loaded.</dd> 
<dt>Tcl_LoadHandle <i>loadHandle</i> (in)</dt> 
<dd>Abstract token describing the library to look up a symbol in.</dd> 
<dt>const char <i>*symbol</i> (in)</dt> 
<dd>The name of the symbol to look up. <pre>    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_LoadFile</b> loads a file from the filesystem (including potentially any virtual filesystem that has been installed) and provides a handle to it that may be used in further operations. The <i>symbols</i> array, if non-NULL, supplies a set of names of symbols (typically functions) that must be resolved from the library and which will be stored in the array indicated by <i>procPtrs</i>. If any of the symbols is not resolved, the loading of the file will fail with an error message left in the interpreter (if that is non-NULL). The result of <b>Tcl_LoadFile</b> is a standard Tcl error code. The library may be unloaded with <b>Tcl_FSUnloadFile</b>.</p>
<p><b>Tcl_FindSymbol</b> locates a symbol in a loaded library and returns it. If the symbol cannot be found, it returns NULL and sets an error message in the given <i>interp</i> (if that is non-NULL). Note that it is unsafe to use this operation on a handle that has been passed to <b>Tcl_FSUnloadFile</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-tcl_fsloadfile/">Tcl_FSLoadFile</a>(3tcl), <a href="/docs/linux/man/3-tcl_fsunloadfile/">Tcl_FSUnloadFile</a>(3tcl), load(3tcl), unload(3tcl)</p> <h2>KEYWORDS</h2>
<p>binary code, loading, shared library</p>
