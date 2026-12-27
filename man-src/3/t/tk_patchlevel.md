---
title: "tk_patchLevel(3)"
name: "tk_patchlevel"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_patchlevel/"
description: "geometry, tk_library, tk_patchLevel, tk_strictMotif, tk_version – Variables used or set by Tk"
---

<p>geometry, tk_library, tk_patchLevel, tk_strictMotif, tk_version – Variables used or set by Tk</p>
 <h2>DESCRIPTION</h2>
<p>The following Tcl variables are either set or used by Tk at various times in its execution:</p>
<dl> 
<dt><b>tk_library</b></dt> 
<dd>This variable holds the file name for a directory containing a library of Tcl scripts related to Tk. These scripts include an initialization file that is normally processed whenever a Tk application starts up, plus other files containing procedures that implement default behaviors for widgets.</dd>
</dl> <p>The initial value of <b>tk_library</b> is set when Tk is added to an interpreter; this is done by searching several different directories until one is found that contains an appropriate Tk startup script. If the <b>TK_LIBRARY</b> environment variable exists, then the directory it names is checked first. If <b>TK_LIBRARY</b> is not set or does not refer to an appropriate directory, then Tk checks several other directories based on a compiled-in default location, the location of the Tcl library directory, the location of the binary containing the application, and the current working directory.</p>
<p>The variable can be modified by an application to switch to a different library.</p> <dl> 
<dt><b>tk_patchLevel</b></dt> 
<dd>Contains a dot-separated sequence of decimal integers giving the current patch level for Tk. The patch level is incremented for each new release or patch, and it uniquely identifies an official version of Tk.</dd>
</dl> <p>This value is normally the same as the result of “<b>package require</b> <b>Tk</b>”.</p> <dl> 
<dt><b>tk_strictMotif</b></dt> 
<dd>This variable is set to zero by default. If an application sets it to one, then Tk attempts to adhere as closely as possible to Motif look-and-feel standards. For example, active elements such as buttons and scrollbar sliders will not change color when the pointer passes over them. Modern applications should not normally set this variable.</dd> 
<dt><b>tk_version</b></dt> 
<dd>Tk sets this variable in the interpreter for each application. The variable holds the current version number of the Tk library in the form <i>major</i>.<i>minor</i>. <i>Major</i> and <i>minor</i> are integers. The major version number increases in any Tk release that includes changes that are not backward compatible (i.e. whenever existing Tk applications and scripts may have to change to work with the new release). The minor version number increases with each new release of Tk, except that it resets to zero whenever the major version number changes.</dd>
</dl> <h3>INTERNAL AND DEBUGGING VARIABLES</h3>
<p>These variables should not normally be set by user code.</p>
<dl> 
<dt><b>tk::Priv</b></dt> 
<dd>This variable is an array containing several pieces of information that are private to Tk. The elements of <b>tk::Priv</b> are used by Tk library procedures and default bindings. They should not be accessed by any code outside Tk.</dd> 
<dt><b>tk_textRedraw</b></dt> 
 
<dt><b>tk_textRelayout</b></dt> 
<dd>These variables are set by text widgets when they have debugging turned on. The values written to these variables can be used to test or debug text widget operations. These variables are mostly used by Tk's test suite.</dd>
</dl> <h2>OTHER GLOBAL VARIABLES</h2>
<p>The following variables are only guaranteed to exist in <b>wish</b> executables; the Tk library does not define them itself but many Tk environments do.</p>
<dl> 
<dt><b>geometry</b></dt> 
<dd>If set, contains the user-supplied geometry specification to use for the main Tk window.</dd>
</dl> <h2>SEE ALSO</h2>
<p>package(3tcl), tclvars(3tcl), <a href="/docs/linux/man/1-wish/">wish</a>(1)</p> <h2>KEYWORDS</h2>
<p>environment, text, variables, version</p>
