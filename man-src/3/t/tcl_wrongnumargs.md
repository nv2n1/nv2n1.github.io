---
title: "tcl_wrongnumargs(3)"
name: "tcl_wrongnumargs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_wrongnumargs/"
description: "Tcl_WrongNumArgs – generate standard error message for wrong number of arguments"
---

<p>Tcl_WrongNumArgs – generate standard error message for wrong number of arguments</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_WrongNumArgs(interp, objc, objv, message)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>interp</i> (in)</dt> 
<dd>Interpreter in which error will be reported: error message gets stored in its result value.</dd> 
<dt>int <i>objc</i> (in)</dt> 
<dd>Number of leading arguments from <i>objv</i> to include in error message.</dd> 
<dt>Tcl_Obj *const <i>objv[]</i> (in)</dt> 
<dd>Arguments to command that had the wrong number of arguments.</dd> 
<dt>const char <i>*message</i> (in)</dt> 
<dd>Additional error information to print after leading arguments from <i>objv</i>. This typically gives the acceptable syntax of the command. This argument may be NULL.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_WrongNumArgs</b> is a utility procedure that is invoked by command procedures when they discover that they have received the wrong number of arguments. <b>Tcl_WrongNumArgs</b> generates a standard error message and stores it in the result value of <i>interp</i>. The message includes the <i>objc</i> initial elements of <i>objv</i> plus <i>message</i>. For example, if <i>objv</i> consists of the values <b>foo</b> and <b>bar</b>, <i>objc</i> is 1, and <i>message</i> is “<b>fileName count</b>” then <i>interp</i>'s result value will be set to the following string:</p>
 <pre>wrong # args: should be &quot;foo fileName count&quot;</pre> <p>If <i>objc</i> is 2, the result will be set to the following string:</p>
 <pre>wrong # args: should be &quot;foo bar fileName count&quot;</pre> <p><i>Objc</i> is usually 1, but may be 2 or more for commands like <b>string</b> and the Tk widget commands, which use the first argument as a subcommand.</p>
<p>Some of the values in the <i>objv</i> array may be abbreviations for a subcommand. The command <b>Tcl_GetIndexFromObj</b> will convert the abbreviated string value into an <i>indexObject</i>. If an error occurs in the parsing of the subcommand we would like to use the full subcommand name rather than the abbreviation. If the <b>Tcl_WrongNumArgs</b> command finds any <i>indexObjects</i> in the <i>objv</i> array it will use the full subcommand name in the error message instead of the abbreviated name that was originally passed in. Using the above example, let us assume that <i>bar</i> is actually an abbreviation for <i>barfly</i> and the value is now an <i>indexObject</i> because it was passed to <b>Tcl_GetIndexFromObj</b>. In this case the error message would be:</p>
 <pre>wrong # args: should be &quot;foo barfly fileName count&quot;</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-tcl_getindexfromobj/">Tcl_GetIndexFromObj</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>command, error message, wrong number of arguments</p>
