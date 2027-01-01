---
title: "Tclxcmd_Init(3)"
name: "tclxcmd_init"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tclxcmd_init/"
description: "Tclx_Init, Tclxcmd_Init, TclX_Main, Tkx_Init, TkX_Main – Extended Tcl initialization."
---

<p>Tclx_Init, Tclxcmd_Init, TclX_Main, Tkx_Init, TkX_Main – Extended Tcl initialization.</p> <h2>SYNOPSIS</h2>
<pre><code>-ltclx -ltcl
#include "tclExtend.h"
int
Tclx_Init (Tcl_Interp *interp);
int
Tclxcmd_Init (Tcl_Interp *interp);
int
void
TclX_Main (int               argc,
           char            **argv,
           Tcl_AppInitProc  *appInitProc);
int
Tkx_Init (Tcl_Interp *interp);
void
TkX_Main (int               argc,
          char            **argv,
          Tcl_AppInitProc  *appInitProc);
void
TclX_SetAppInfo (int   defaultValues,
                 char *appName,
                 char *appLongName,
                 char *appVersion,
                 int   appPatchlevel);</code></pre><h2>DESCRIPTION</h2>
<p>These functions are used to initialize Extended Tcl and applications based on Extended Tcl. This manual page also discusses various issues and approaches of integrating TclX into other applications.</p> <h3>Tclx_Init</h3>
<p>Initializes Extended Tcl, adding the extended command set to the interpreter. This is called from <b>Tcl_AppInit</b>. This function must be called after the <b>Tcl_Init</b> function. In addition to the standard command set, it enables use of tlib packages libraries and makes the standard TclX library available.</p>

<p>Parameters</p>
<p><b>o </b><i>interp</i> - A pointer to the interpreter to add the commands to.</p>
<p>Returns:</p>
<p><b>TCL_OK</b> if all is ok, <b>TCL_ERROR</b> if an error occurred.</p> <h3>Tclxcmd_Init</h3>
<p>Add the TclX command set to the interpreter, with the exception of the TclX library management commands. This is normally called by <b>Tclx_Init</b> and should only be used if you don't want the TclX library handling.</p>
<p>Parameters</p>
<p><b>o </b><i>interp</i> - A pointer to the interpreter to add the commands to.</p>
<p>Returns:</p>
<p><b>TCL_OK</b> if all is ok, <b>TCL_ERROR</b> if an error occurred.</p> <h3>TclX_Main</h3>
<p>This function parses the command line according to the TclX shell specification (Unix shell compatible). It creates an interpreter and calls the specified function <b>appInitProc</b> to initialize any application specific commands. It then either evaluates the command of script specified on the command line or enters an interactive command loop. This procedure never returns, it exits the process when it's done. Using the TclX shell also gives you SIGINT handling in interactive shells.</p> <h3>Tkx_Init</h3>
<p>Initializes Extended Tcl Tk environment. This is called from <b>Tcl_AppInit</b> after the <b>Tk_Init</b> function.</p>
<p>Parameters</p>
<p><b>o </b><i>interp</i> - A pointer to the interpreter to add the commands to.</p>
<p>Returns:</p>
<p><b>TCL_OK</b> if all is ok, <b>TCL_ERROR</b> if an error occurred.</p> <h3>TkX_Main</h3>
<p>This function parses the command line according to the wish shell specification. It creates an interpreter and calls the specified function <b>appInitProc</b> to initialize any application specific commands. It then either evaluates the command of script specified on the command line or enters an interactive command loop. This procedure never returns, it exits the process when it's done. Using the TclX wish shell gives you SIGINT handling in interactive shells, otherwise it is identical to standard wish.</p> <h3>TclX_SetAppInfo</h3>
<p>Store the application information returned by infox.</p>
<p>Parameters</p>
<p><b>o </b><i>defaultValues</i> - If true, then the values are assigned only if they are not already defined (defaulted). If false, the values are always set.
<br/>
<b>o </b><i>appName</i> - Application symbolic name.
<br/>
<b>o </b><i>appLongName</i> - Long, natural language application name.
<br/>
<b>o </b><i>appVersion</i> - Version number of the application.
<br/>
<b>o </b><i>appPatchlevel</i> - Patch level of the application. If less than zero, don't change.</p>
<p>String pointers are saved without copying, don't release the memory. If the arguments are NULL, don't change the values.</p> <h2>DYNAMIC LOADING OF TCLX</h2>
<p>TclX can be dynamically loaded on systems that support shared libraries and the load command. This can be done using either the <b>load</b> or the <b>package require</b> commands. If <b>package require</b> is to be used, a <b>pkgIndex,tcl</b> must be constructed. The <b>pkg_mkIndex</b> does not generate a pkgIndex.tcl file that works with TclX. Instead a command similar to</p>

<p>package ifneeded Tclx 7.5.0 &quot;load $dir/libtclx.so&quot;</p>
<p>should be placed in the directory containing the TclX shared library. A prototype <b>pkgIndex,tcl</b> file is build by TclX and is installed in the run time directory under the name <b>pkgIndex,proto</b>. This file can't be used as-is, but should be renamed and copied or combined with an existing <b>pkgIndex,tcl</b> in the directory containing the shared library.</p>
<p>There is no need to dynamically load <b>libtkx.so</b>, since it only contains support for <b>wishx</b>.</p>

 <h2>INTEGRATING TCLX WITH OTHER EXTENSIONS AND APPLICATIONS</h2>
<p>The main aspects to integrating TclX with into an application is to decide if the application is based on the standard Tcl/Tk shells or the TclX shells. If the standard shells are desired, then all that is necessary is to call <b>Tclx_Init</b> after <b>Tcl_Init</b> and <br/> <b>Tkx_Init</b> after <b>Tk_Init</b>. This functionality may also be dynamically loaded.</p>
<p>To get the TclX shell in a Tcl only application, with the <b>tcl</b> command functionality, call <b>TclX_Main</b> from the <b>main</b> function instead of <b>Tcl_Main</b>. This shell has arguments conforming to other Unix shells and SIGINT signal handling when interactive,.</p>
<p>To get the Tclx shell in a Tk application, with the <b>wishx</b> command functionality, call <b>TkX_Main</b> from the <b>main</b> function instead of <b>Tk_Main</b>. This shell has SIGINT signal handling when interactive,</p>
