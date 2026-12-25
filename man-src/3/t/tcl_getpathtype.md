---
title: "tcl_getpathtype(3)"
name: "tcl_getpathtype"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_getpathtype/"
description: "Tcl_SplitPath, Tcl_JoinPath, Tcl_GetPathType – manipulate platform-dependent file paths"
---

<p>Tcl_SplitPath, Tcl_JoinPath, Tcl_GetPathType – manipulate platform-dependent file paths</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_SplitPath(path, argcPtr, argvPtr)
char *
Tcl_JoinPath(argc, argv, resultPtr)
Tcl_PathType
Tcl_GetPathType(path)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char <i>*path</i> (in)</dt> 
<dd>File path in a form appropriate for the current platform (see the <b>filename</b> manual entry for acceptable forms for path names).</dd> 
<dt>int <i>*argcPtr</i> (out)</dt> 
<dd>Filled in with number of path elements in <i>path</i>.</dd> 
<dt>const char <i>***argvPtr</i> (out)</dt> 
<dd><i>*argvPtr</i> will be filled in with the address of an array of pointers to the strings that are the extracted elements of <i>path</i>. There will be <i>*argcPtr</i> valid entries in the array, followed by a NULL entry.</dd> 
<dt>int <i>argc</i> (in)</dt> 
<dd>Number of elements in <i>argv</i>.</dd> 
<dt>const char *const <i>*argv</i> (in)</dt> 
<dd>Array of path elements to merge together into a single path.</dd> 
<dt>Tcl_DString <i>*resultPtr</i> (in/out)</dt> 
<dd>A pointer to an initialized <b>Tcl_DString</b> to which the result of <b>Tcl_JoinPath</b> will be appended.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures have been superseded by the Tcl-value-aware procedures in the <b>FileSystem</b> man page, which are more efficient.</p>
<p>These procedures may be used to disassemble and reassemble file paths in a platform independent manner: they provide C-level access to the same functionality as the <b>file split</b>, <b>file join</b>, and <b>file pathtype</b> commands.</p>
<p><b>Tcl_SplitPath</b> breaks a path into its constituent elements, returning an array of pointers to the elements using <i>argcPtr</i> and <i>argvPtr</i>. The area of memory pointed to by <i>*argvPtr</i> is dynamically allocated; in addition to the array of pointers, it also holds copies of all the path elements. It is the caller's responsibility to free all of this storage. For example, suppose that you have called <b>Tcl_SplitPath</b> with the following code:</p>
 <pre>int argc;
char *path;
char **argv;
...
Tcl_SplitPath(string, &amp;argc, &amp;argv);</pre> <p>Then you should eventually free the storage with a call like the following:</p>
 <pre>Tcl_Free((char *) argv);</pre> <p><b>Tcl_JoinPath</b> is the inverse of <b>Tcl_SplitPath</b>: it takes a collection of path elements given by <i>argc</i> and <i>argv</i> and generates a result string that is a properly constructed path. The result string is appended to <i>resultPtr</i>. <i>ResultPtr</i> must refer to an initialized <b>Tcl_DString</b>.</p>
<p>If the result of <b>Tcl_SplitPath</b> is passed to <b>Tcl_JoinPath</b>, the result will refer to the same location, but may not be in the same form. This is because <b>Tcl_SplitPath</b> and <b>Tcl_JoinPath</b> eliminate duplicate path separators and return a normalized form for each platform.</p>
<p><b>Tcl_GetPathType</b> returns the type of the specified <i>path</i>, where <b>Tcl_PathType</b> is one of <b>TCL_PATH_ABSOLUTE</b>, <b>TCL_PATH_RELATIVE</b>, or <b>TCL_PATH_VOLUME_RELATIVE</b>. See the <b>filename</b> manual entry for a description of the path types for each platform.</p>
 <h2>KEYWORDS</h2>
<p>file, filename, join, path, split, type</p>
