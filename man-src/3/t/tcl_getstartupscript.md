---
title: "tcl_getstartupscript(3)"
name: "tcl_getstartupscript"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_getstartupscript/"
description: "Tcl_Main, Tcl_MainEx, Tcl_MainExW, Tcl_SetStartupScript, Tcl_GetStartupScript, Tcl_SetMainLoop – main program, startup script, and event loop definition for Tcl-based applications"
---

<p>Tcl_Main, Tcl_MainEx, Tcl_MainExW, Tcl_SetStartupScript, Tcl_GetStartupScript, Tcl_SetMainLoop – main program, startup script, and event loop definition for Tcl-based applications</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_Main(argc, argv, appInitProc)
Tcl_MainEx(argc, charargv, appInitProc, interp)
Tcl_MainExW(argc, wideargv, appInitProc, interp)
Tcl_SetStartupScript(path, encoding)
Tcl_Obj *
Tcl_GetStartupScript(encodingPtr)
Tcl_SetMainLoop(mainLoopProc)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int <i>argc</i> (in)</dt> 
<dd>Number of elements in <i>argv</i>.</dd> 
<dt>char <i>*argv[]</i> (in)</dt> 
<dd>Array of strings containing command-line arguments. On Windows, when using -DUNICODE, the parameter type changes to wchar_t *.</dd> 
<dt>char <i>*charargv[]</i> (in)</dt> 
<dd>As argv, but does not change type to wchar_t.</dd> 
<dt>char <i>*wideargv[]</i> (in)</dt> 
<dd>As argv, but type is always wchar_t.</dd> 
<dt>Tcl_AppInitProc <i>*appInitProc</i> (in)</dt> 
<dd>Address of an application-specific initialization procedure. The value for this argument is usually <b>Tcl_AppInit</b>.</dd> 
<dt>Tcl_Obj <i>*path</i> (in)</dt> 
<dd>Name of file to use as startup script, or NULL.</dd> 
<dt>const char <i>*encoding</i> (in)</dt> 
<dd>Encoding of file to use as startup script, or NULL.</dd> 
<dt>const char <i>**encodingPtr</i> (out)</dt> 
<dd>If non-NULL, location to write a copy of the (const char *) pointing to the encoding name.</dd> 
<dt>Tcl_MainLoopProc <i>*mainLoopProc</i> (in)</dt> 
<dd>Address of an application-specific event loop procedure.</dd> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Already created Tcl Interpreter.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_Main</b> can serve as the main program for Tcl-based shell applications. A “shell application” is a program like tclsh or wish that supports both interactive interpretation of Tcl and evaluation of a script contained in a file given as a command line argument. <b>Tcl_Main</b> is offered as a convenience to developers of shell applications, so they do not have to reproduce all of the code for proper initialization of the Tcl library and interactive shell operation. Other styles of embedding Tcl in an application are not supported by <b>Tcl_Main</b>. Those must be achieved by calling lower level functions in the Tcl library directly.</p>
<p>The <b>Tcl_Main</b> function has been offered by the Tcl library since release Tcl 7.4. In older releases of Tcl, the Tcl library itself defined a function <b>main</b>, but that lacks flexibility of embedding style and having a function <b>main</b> in a library (particularly a shared library) causes problems on many systems. Having <b>main</b> in the Tcl library would also make it hard to use Tcl in C++ programs, since C++ programs must have special C++ <b>main</b> functions.</p>
<p>Normally each shell application contains a small <b>main</b> function that does nothing but invoke <b>Tcl_Main</b>. <b>Tcl_Main</b> then does all the work of creating and running a <b>tclsh</b>-like application.</p>
<p><b>Tcl_Main</b> is not provided by the public interface of Tcl's stub library. Programs that call <b>Tcl_Main</b> must be linked against the standard Tcl library. Extensions (stub-enabled or not) are not intended to call <b>Tcl_Main</b>.</p>
<p><b>Tcl_Main</b> is not thread-safe. It should only be called by a single main thread of a multi-threaded application. This restriction is not a problem with normal use described above.</p>
<p><b>Tcl_Main</b> and therefore all applications based upon it, like <b>tclsh</b>, use <b>Tcl_GetStdChannel</b> to initialize the standard channels to their default values. See <b>Tcl_StandardChannels</b> for more information.</p>
<p><b>Tcl_Main</b> supports two modes of operation, depending on whether the filename and encoding of a startup script has been established. The routines <b>Tcl_SetStartupScript</b> and <b>Tcl_GetStartupScript</b> are the tools for controlling this configuration of <b>Tcl_Main</b>.</p>
<p><b>Tcl_SetStartupScript</b> registers the value <i>path</i> as the name of the file for <b>Tcl_Main</b> to evaluate as its startup script. The value <i>encoding</i> is Tcl's name for the encoding used to store the text in that file. A value of <b>NULL</b> for <i>encoding</i> is a signal to use the system encoding. A value of <b>NULL</b> for <i>path</i> erases any existing registration so that <b>Tcl_Main</b> will not evaluate any startup script.</p>
<p><b>Tcl_GetStartupScript</b> queries the registered file name and encoding set by the most recent <b>Tcl_SetStartupScript</b> call in the same thread. The stored file name is returned, and the stored encoding name is written to space pointed to by <i>encodingPtr</i>, when that is not NULL.</p>
<p>The file name and encoding values managed by the routines <b>Tcl_SetStartupScript</b> and <b>Tcl_GetStartupScript</b> are stored per-thread. Although the storage and retrieval functions of these routines work in any thread, only those calls in the same main thread as <b>Tcl_Main</b> can have any influence on it.</p>
<p>The caller of <b>Tcl_Main</b> may call <b>Tcl_SetStartupScript</b> first to establish its desired startup script. If <b>Tcl_Main</b> finds that no such startup script has been established, it consults the first few arguments in <i>argv</i>. If they match ?<b>-encoding </b><i>name</i>? <i>fileName</i>, where <i>fileName</i> does not begin with the character <i>-</i>, then <i>fileName</i> is taken to be the name of a file containing a <i>startup script</i>, and <i>name</i> is taken to be the name of the encoding of the contents of that file. <b>Tcl_Main</b> then calls <b>Tcl_SetStartupScript</b> with these values.</p>
<p><b>Tcl_Main</b> then defines in its main interpreter the Tcl variables <i>argc</i>, <i>argv</i>, <i>argv0</i>, and <i>tcl_interactive</i>, as described in the documentation for <b>tclsh</b>.</p>
<p>When it has finished its own initialization, but before it processes commands, <b>Tcl_Main</b> calls the procedure given by the <i>appInitProc</i> argument. This procedure provides a “hook” for the application to perform its own initialization of the interpreter created by <b>Tcl_Main</b>, such as defining application-specific commands. The application initialization routine might also call <b>Tcl_SetStartupScript</b> to (re-)set the file and encoding to be used as a startup script. The procedure must have an interface that matches the type <b>Tcl_AppInitProc</b>:</p>
 <pre>typedef int <b>Tcl_AppInitProc</b>(
        Tcl_Interp *<i>interp</i>);</pre> <p><i>AppInitProc</i> is almost always a pointer to <b>Tcl_AppInit</b>; for more details on this procedure, see the documentation for <b>Tcl_AppInit</b>.</p>
<p>When the <i>appInitProc</i> is finished, <b>Tcl_Main</b> calls <b>Tcl_GetStartupScript</b> to determine what startup script has been requested, if any. If a startup script has been provided, <b>Tcl_Main</b> attempts to evaluate it. Otherwise, interactive mode begins with examination of the variable <i>tcl_rcFileName</i> in the main interpreter. If that variable exists and holds the name of a readable file, the contents of that file are evaluated in the main interpreter. Then interactive operations begin, with prompts and command evaluation results written to the standard output channel, and commands read from the standard input channel and then evaluated. The prompts written to the standard output channel may be customized by defining the Tcl variables <i>tcl_prompt1</i> and <i>tcl_prompt2</i> as described in the documentation for <b>tclsh</b>. The prompts and command evaluation results are written to the standard output channel only if the Tcl variable <i>tcl_interactive</i> in the main interpreter holds a non-zero integer value.</p>
<p><b>Tcl_SetMainLoop</b> allows setting an event loop procedure to be run. This allows, for example, Tk to be dynamically loaded and set its event loop. The event loop will run following the startup script. If you are in interactive mode, setting the main loop procedure will cause the prompt to become fileevent based and then the loop procedure is called. When the loop procedure returns in interactive mode, interactive operation will continue. The main loop procedure must have an interface that matches the type <b>Tcl_MainLoopProc</b>:</p>
 <pre>typedef void <b>Tcl_MainLoopProc</b>(void);</pre> <p><b>Tcl_Main</b> does not return. Normally a program based on <b>Tcl_Main</b> will terminate when the <b>exit</b> command is evaluated. In interactive mode, if an EOF or channel error is encountered on the standard input channel, then <b>Tcl_Main</b> itself will evaluate the <b>exit</b> command after the main loop procedure (if any) returns. In non-interactive mode, after <b>Tcl_Main</b> evaluates the startup script, and the main loop procedure (if any) returns, <b>Tcl_Main</b> will also evaluate the <b>exit</b> command.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tclsh/">tclsh</a>(1), <a href="/docs/linux/man/3-tcl_getstdchannel/">Tcl_GetStdChannel</a>(3tcl), <a href="/docs/linux/man/3-tcl_standardchannels/">Tcl_StandardChannels</a>(3tcl), <a href="/docs/linux/man/3-tcl_appinit/">Tcl_AppInit</a>(3tcl), exit(3tcl), encoding(3tcl)</p> <h2>KEYWORDS</h2>
<p>application-specific initialization, command-line arguments, main program</p>
