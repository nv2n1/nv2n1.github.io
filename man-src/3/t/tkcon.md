---
title: "tkcon(3)"
name: "tkcon"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tkcon/"
description: "tkcon – Controlling TkCon console"
---

<p>tkcon – Controlling TkCon console</p> <h2>SYNOPSIS</h2>
<p>tkcon attach interpreter</p><p>tkcon buffer ?size?</p><p>tkcon bgerror ?msg errorInfo?</p><p>tkcon close or tkcon destroy</p><p>tkcon congets</p><p>tkcon console args</p><p>tkcon error</p><p>tkcon find string ?-case TCL_BOOLEAN -regexp TCL_BOOLEAN?</p><p>tkcon font ?fontname?</p><p>tkcon gets</p><p>tkcon getcommand</p><p>tkcon hide</p><p>tkcon history ?-newline?</p><p>tkcon iconify</p><p>tkcon linelength ?value?</p><p>tkcon load filename</p><p>tkcon main ?arg arg ...?</p><p>tkcon master args</p><p>tkcon new</p><p>tkcon resultfilter ?command?</p><p>tkcon save ?filename ?type??</p><p>tkcon set var ?value?</p><p>tkcon append var ?value?</p><p>tkcon lappend var ?value?</p><p>tkcon show or tkcon deiconify</p><p>tkcon slave ?slavename ?arg arg ...??</p><p>tkcon title ?title?</p><p>tkcon version</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This provides lots of useful control over a console:</p>
<dl> 
<dt><b>tkcon</b> <i>attach</i> <i>interpreter</i></dt> 
<dd>Attaches tkcon to the named interpreter. The name must be that returned by [<b>tk</b> <i>appname</i>] or a valid path to a slave interpreter. It's best to use this via the <i>Console-&gt;Attach Console</i> menu.</dd> 
<dt><b>tkcon</b> <i>buffer</i> ?<i>size</i>?</dt> 
<dd>Sets or queries the allowed size of the console text widget in lines. The text widget will automatically delete leading lines once this number has been exceeded (read: this is the scroll buffer size).</dd> 
<dt><b>tkcon</b> <i>bgerror</i> ?<i>msg</i> <i>errorInfo</i>?</dt> 
<dd>Does bgerror stuff in the tkcon master interpreter.</dd> 
<dt><b>tkcon</b> <i>close</i> or <b>tkcon</b> <i>destroy</i></dt> 
<dd>Destroys this tkcon widget.</dd> 
<dt><b>tkcon</b> <i>congets</i></dt> 
<dd>Behaves like the traditional Tcl gets, but instead of using stdin, it uses the tkcon console window. By default, tkcon replaces the standard gets with this command. This behavior can be controlled by altering the <b>::tkcon::OPT(gets)</b> parameter at startup. This should not be called directly - instead rely on the overloaded gets, which has support for the optional varName parameter.</dd> 
<dt><b>tkcon</b> <i>console</i> <i>args</i></dt> 
<dd>Passes the args to the tkcon text widget (the console).</dd> 
<dt><b>tkcon</b> <i>error</i></dt> 
<dd>Pops up a dialog that gives the user a full trace of the last error received in the tkcon console.</dd> 
<dt><b>tkcon</b> <i>find</i> <i>string</i> ?<i>-case</i> <i>TCL_BOOLEAN</i> <i>-regexp</i> <i>TCL_BOOLEAN</i>?</dt> 
<dd>Highlights all instances of string in the console. If the string is empty, it clears any previous highlighting.</dd> 
<dt><b>tkcon</b> <i>font</i> ?<i>fontname</i>?</dt> 
<dd>Sets or returns the font used by tkcon text widgets.</dd> 
<dt><b>tkcon</b> <i>gets</i></dt> 
<dd>Behaves like the traditional Tcl gets, but instead of needing stdin, it pops a dialog box up for the user. The overloaded gets has support for the optional varName parameter.</dd> 
<dt><b>tkcon</b> <i>getcommand</i></dt> 
<dd>A variation of the congets method that requires a full command to be input before returning.</dd> 
<dt><b>tkcon</b> <i>hide</i></dt> 
<dd>Withdraw the tkcon display from the screen (make sure you have a way to get it back).</dd> 
<dt><b>tkcon</b> <i>history</i> ?<i>-newline</i>?</dt> 
<dd>Displays the tkcon history in sourceable form. If <i>-newline</i> is specified, it separates each command by an extra newline.</dd> 
<dt><b>tkcon</b> <i>iconify</i></dt> 
<dd>Iconifies the tkcon display.</dd> 
<dt><b>tkcon</b> <i>linelength</i> ?<i>value</i>?</dt> 
<dd>Sets or displays the number that specifies the limit of long result lines. True result is still captured in $_ (and 'puts $_' works).</dd> 
<dt><b>tkcon</b> <i>load</i> <i>filename</i></dt> 
<dd>Sources named file into the slave interpreter. If no filename is given, it will attempt to call <b>tk_getOpenFile</b> to pop up the file select box.</dd> 
<dt><b>tkcon</b> <i>main</i> ?<i>arg</i> <i>arg</i> <i>...</i>?</dt> 
<dd>Passes the args to the main tkcon interpreter to be evaluated and returns the result.</dd> 
<dt><b>tkcon</b> <i>master</i> <i>args</i></dt> 
<dd>Passes the args to the master interpreter to be evaluated and returns the result.</dd> 
<dt><b>tkcon</b> <i>new</i></dt> 
<dd>Creates a new tkcon widget.</dd> 
<dt><b>tkcon</b> <i>resultfilter</i> ?<i>command</i>?</dt> 
<dd>Specify a command to process the results before outputting it to the console window. The command receives one argument (the result string) and the string returned is placed in the console.</dd> 
<dt><b>tkcon</b> <i>save</i> ?<i>filename</i> ?<i>type</i>??</dt> 
<dd>Saves the console buffer to the given filename. If no filename is given, it will attempt to call <b>tk_getSaveFile</b> to pop up the file select box. If no type is given, a dialog will ask you to specify what portion of the text you want to save.</dd> 
<dt><b>tkcon</b> <i>set</i> <i>var</i> ?<i>value</i>?</dt> 
<dd>Queries or sets a master interpreter variable.</dd> 
<dt><b>tkcon</b> <i>append</i> <i>var</i> ?<i>value</i>?</dt> 
<dd>Like set, but uses append on the variable.</dd> 
<dt><b>tkcon</b> <i>lappend</i> <i>var</i> ?<i>value</i>?</dt> 
<dd>Like set, but uses lappend on the variable.</dd> 
<dt><b>tkcon</b> <i>show</i> or <b>tkcon</b> <i>deiconify</i></dt> 
<dd>Redisplays tkcon on the screen.</dd> 
<dt><b>tkcon</b> <i>slave</i> ?<i>slavename</i> ?<i>arg arg ...</i>??</dt> 
<dd>If called with no args, it returns the name of all the tkcon interpreters. Otherwise given an interp name it passes the args to the named interpreter to be evaluated and returns the result. If no args are passed, then it returns the [<b>tk</b> <i>appname</i>] of that interpreter.</dd> 
<dt><b>tkcon</b> <i>title</i> ?<i>title</i>?</dt> 
<dd>Sets or returns the title for tkcon.</dd> 
<dt><b>tkcon</b> <i>version</i></dt> 
<dd>Returns of version of tkcon.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dump</b>(3tk), <b>observe</b>(3tk), <b>tkcon</b>(1), <b>tkcon</b>(3tk), <b>tkconrc</b>(5)</p> <h2>KEYWORDS</h2>
<p>Tk, console, debug</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) Jeffrey Hobbs &lt;jeff at hobbs.org&gt;
</pre>
