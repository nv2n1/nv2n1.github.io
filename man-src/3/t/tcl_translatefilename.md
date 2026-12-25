---
title: "tcl_translatefilename(3)"
name: "tcl_translatefilename"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_translatefilename/"
description: "Tcl_TranslateFileName – convert file name to native form and replace tilde with home directory"
---

<p>Tcl_TranslateFileName – convert file name to native form and replace tilde with home directory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
char *
Tcl_TranslateFileName(interp, name, bufferPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter in which to report an error, if any.</dd> 
<dt>const char <i>*name</i> (in)</dt> 
<dd>File name, which may start with a “~”.</dd> 
<dt>Tcl_DString <i>*bufferPtr</i> (in/out)</dt> 
<dd>If needed, this dynamic string is used to store the new file name. At the time of the call it should be uninitialized or free. The caller must eventually call <b>Tcl_DStringFree</b> to free up anything stored here.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This utility procedure translates a file name to a platform-specific form which, after being converted to the appropriate encoding, is suitable for passing to the local operating system. In particular, it converts network names into native form and does tilde substitution.</p>
<p>However, with the advent of the newer <b>Tcl_FSGetNormalizedPath</b> and <b>Tcl_FSGetNativePath</b>, there is no longer any need to use this procedure. In particular, <b>Tcl_FSGetNativePath</b> performs all the necessary translation and encoding conversion, is virtual-filesystem aware, and caches the native result for faster repeated calls. Finally <b>Tcl_FSGetNativePath</b> does not require you to free anything afterwards.</p>
<p>If <b>Tcl_TranslateFileName</b> has to do tilde substitution or translate the name then it uses the dynamic string at <i>*bufferPtr</i> to hold the new string it generates. After <b>Tcl_TranslateFileName</b> returns a non-NULL result, the caller must eventually invoke <b>Tcl_DStringFree</b> to free any information placed in <i>*bufferPtr</i>. The caller need not know whether or not <b>Tcl_TranslateFileName</b> actually used the string; <b>Tcl_TranslateFileName</b> initializes <i>*bufferPtr</i> even if it does not use it, so the call to <b>Tcl_DStringFree</b> will be safe in either case.</p>
<p>If an error occurs (e.g. because there was no user by the given name) then NULL is returned and an error message will be left in the interpreter's result. When an error occurs, <b>Tcl_TranslateFileName</b> frees the dynamic string itself so that the caller need not call <b>Tcl_DStringFree</b>.</p>
<p>The caller is responsible for making sure that the interpreter's result has its default empty value when <b>Tcl_TranslateFileName</b> is invoked.</p> <h2>SEE ALSO</h2>
<p>filename(3tcl)</p> <h2>KEYWORDS</h2>
<p>file name, home directory, tilde, translate, user</p>
