---
title: "tcl_nrcreatecommand(3)"
name: "tcl_nrcreatecommand"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_nrcreatecommand/"
description: "Tcl_NRCreateCommand, Tcl_NRCallObjProc, Tcl_NREvalObj, Tcl_NREvalObjv, Tcl_NRCmdSwap, Tcl_NRExprObj, Tcl_NRAddCallback – Non-Recursive (stackless) evaluation of Tcl scripts."
---

<p>Tcl_NRCreateCommand, Tcl_NRCallObjProc, Tcl_NREvalObj, Tcl_NREvalObjv, Tcl_NRCmdSwap, Tcl_NRExprObj, Tcl_NRAddCallback – Non-Recursive (stackless) evaluation of Tcl scripts.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_Command
Tcl_NRCreateCommand(interp, cmdName, proc, nreProc, clientData,
                    deleteProc)
int
Tcl_NRCallObjProc(interp, nreProc, clientData, objc, objv)
int
Tcl_NREvalObj(interp, objPtr, flags)
int
Tcl_NREvalObjv(interp, objc, objv, flags)
int
Tcl_NRCmdSwap(interp, cmd, objc, objv, flags)
int
Tcl_NRExprObj(interp, objPtr, resultPtr)
void
Tcl_NRAddCallback(interp, postProcPtr, data0, data1, data2, data3)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>The relevant Interpreter.</dd> 
<dt>const char <i>*cmdName</i> (in)</dt> 
<dd>Name of the command to create.</dd> 
<dt>Tcl_ObjCmdProc <i>*proc</i> (in)</dt> 
<dd>Called in order to evaluate a command. Is often just a small wrapper that uses <b>Tcl_NRCallObjProc</b> to call <i>nreProc</i> using a new trampoline. Behaves in the same way as the <i>proc</i> argument to <b><a href="/docs/linux/man/3-tcl_createobjcommand/">Tcl_CreateObjCommand</a></b>(3tcl) (<i>q.v.</i>).</dd> 
<dt>Tcl_ObjCmdProc <i>*nreProc</i> (in)</dt> 
<dd>Called instead of <i>proc</i> when a trampoline is already in use.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>Arbitrary one-word value passed to <i>proc</i>, <i>nreProc</i>, <i>deleteProc</i> and <i>objProc</i>.</dd> 
<dt>Tcl_CmdDeleteProc <i>*deleteProc</i> (in/out)</dt> 
<dd>Called before <i>cmdName</i> is deleted from the interpreter, allowing for command-specific cleanup. May be NULL.</dd> 
<dt>int <i>objc</i> (in)</dt> 
<dd>Number of items in <i>objv</i>.</dd> 
<dt>Tcl_Obj <i>**objv</i> (in)</dt> 
<dd>Words in the command.</dd> 
<dt>Tcl_Obj <i>*objPtr</i> (in)</dt> 
<dd>A script or expression to evaluate.</dd> 
<dt>int <i>flags</i> (in)</dt> 
<dd>As described for <i>Tcl_EvalObjv</i>.</dd> 
<dt>Tcl_Command <i>cmd</i> (in)</dt> 
<dd>Token to use instead of one derived from the first word of <i>objv</i> in order to evaluate a command.</dd> 
<dt>Tcl_Obj <i>*resultPtr</i> (out)</dt> 
<dd>Pointer to an unshared Tcl_Obj where the result of the evaluation is stored if the return code is TCL_OK.</dd> 
<dt>Tcl_NRPostProc <i>*postProcPtr</i> (in)</dt> 
<dd>A function to push.</dd> 
<dt>ClientData <i>data0</i> (in)</dt> 
 
<dt>ClientData <i>data1</i> (in)</dt> 
 
<dt>ClientData <i>data2</i> (in)</dt> 
 
<dt>ClientData <i>data3</i> (in)</dt> 
<dd><i>data0</i> through <i>data3</i> are four one-word values that will be passed to the function designated by <i>postProcPtr</i> when it is invoked.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These functions provide an interface to the function stack that an interpreter iterates through to evaluate commands. The routine behind a command is implemented by an initial function and any additional functions that the routine pushes onto the stack as it progresses. The interpreter itself pushes functions onto the stack to react to the end of a routine and to exercise other forms of control such as switching between in-progress stacks and the evaluation of other scripts at additional levels without adding frames to the C stack. To execute a routine, the initial function for the routine is called and then a small bit of code called a <i>trampoline</i> iteratively takes functions off the stack and calls them, using the value of the last call as the value of the routine.</p>
<p><b>Tcl_NRCallObjProc</b> calls <i>nreProc</i> using a new trampoline.</p>
<p><b>Tcl_NRCreateCommand</b>, an alternative to <b>Tcl_CreateObjCommand</b>, resolves <i>cmdName</i>, which may contain namespace qualifiers, relative to the current namespace, creates a command by that name, and returns a token for the command which may be used in subsequent calls to <b>Tcl_GetCommandName</b>. Except for a few cases noted below any existing command by the same name is first deleted. If <i>interp</i> is in the process of being deleted <b>Tcl_NRCreateCommand</b> does not create any command, does not delete any command, and returns NULL.</p>
<p><b>Tcl_NREvalObj</b> pushes a function that is like <b>Tcl_EvalObjEx</b> but consumes no space on the C stack.</p>
<p><b>Tcl_NREvalObjv</b> pushes a function that is like <b>Tcl_EvalObjv</b> but consumes no space on the C stack.</p>
<p><b>Tcl_NRCmdSwap</b> is like <b>Tcl_NREvalObjv</b>, but uses <i>cmd</i>, a token previously returned by <b>Tcl_CreateObjCommand</b> or <b>Tcl_GetCommandFromObj</b>, instead of resolving the first word of <i>objv</i>.</p>
<p><b>Tcl_NRExprObj</b> pushes a function that evaluates <i>objPtr</i> as an expression in the same manner as <b>Tcl_ExprObj</b> but without consuming space on the C stack.</p>
<p>All of the functions return <b>TCL_OK</b> if the evaluation of the script, command, or expression has been scheduled successfully. Otherwise (for example if the command name cannot be resolved), they return <b>TCL_ERROR</b> and store a message as the interpreter's result.</p>
<p><b>Tcl_NRAddCallback</b> pushes <i>postProcPtr</i>. The signature for <b>Tcl_NRPostProc</b> is:</p>
 <pre>typedef int
<b>Tcl_NRPostProc</b>(
        <b>ClientData</b> <i>data</i>[],
        <b>Tcl_Interp</b> *<i>interp</i>,
        int <i>result</i>);</pre> <p><i>data</i> is a pointer to an array containing <i>data0</i> through <i>data3</i>. <i>result</i> is the value returned by the previous function implementing part the routine.</p> <h2>EXAMPLE</h2>
<p>The following command uses <b>Tcl_EvalObjEx</b>, which consumes space on the C stack, to evalute a script:</p>
 <pre>int
<i>TheCmdOldObjProc</i>(
    ClientData clientData,
    Tcl_Interp *interp,
    int objc,
    Tcl_Obj *const objv[])
{
    int result;
    Tcl_Obj *objPtr;
    <i>... preparation ...</i>
    result = <b>Tcl_EvalObjEx</b>(interp, objPtr, 0);
    <i>... postprocessing ...</i>
    return result;
}
<b>Tcl_CreateObjCommand</b>(interp, &quot;theCommand&quot;,
        <i>TheCmdOldObjProc</i>, clientData, TheCmdDeleteProc);</pre> <p>To avoid consuming space on the C stack, <i>TheCmdOldObjProc</i> is renamed to <i>TheCmdNRObjProc</i> and the postprocessing step is split into a separate function, <i>TheCmdPostProc</i>, which is pushed onto the function stack. <i>Tcl_EvalObjEx</i> is replaced with <i>Tcl_NREvalObj</i>, which uses a trampoline instead of consuming space on the C stack. A new version of <i>TheCmdOldObjProc</i> is just a a wrapper that uses <b>Tcl_NRCallObjProc</b> to call <i>TheCmdNRObjProc</i>:</p>
 <pre>int
<i>TheCmdOldObjProc</i>(
    ClientData clientData,
    Tcl_Interp *interp,
    int objc,
    Tcl_Obj *const objv[])
{
    return <b>Tcl_NRCallObjProc</b>(interp, <i>TheCmdNRObjProc</i>,
            clientData, objc, objv);
}</pre>  <pre>int
<i>TheCmdNRObjProc</i>
    ClientData clientData,
    Tcl_Interp *interp,
    int objc,
    Tcl_Obj *const objv[])
{
    Tcl_Obj *objPtr;
    <i>... preparation ...</i>
    <b>Tcl_NRAddCallback</b>(interp, <i>TheCmdPostProc</i>,
            data0, data1, data2, data3);
    /* <i>data0 .. data3</i> are up to four one-word items to
     * pass to the postprocessing procedure */
    return <b>Tcl_NREvalObj</b>(interp, objPtr, 0);
}</pre>  <pre>int
<i>TheCmdNRPostProc</i>(
    ClientData data[],
    Tcl_Interp *interp,
    int result)
{
    /* <i>data[0] .. data[3]</i> are the four words of data
     * passed to <b>Tcl_NRAddCallback</b> */
    <i>... postprocessing ...</i>
    return result;
}</pre> <p>Any function comprising a routine can push other functions, making it possible implement looping and sequencing constructs using the function stack.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-tcl_createcommand/">Tcl_CreateCommand</a>(3tcl), <a href="/docs/linux/man/3-tcl_createobjcommand/">Tcl_CreateObjCommand</a>(3tcl), <a href="/docs/linux/man/3-tcl_evalobjex/">Tcl_EvalObjEx</a>(3tcl), <a href="/docs/linux/man/3-tcl_getcommandfromobj/">Tcl_GetCommandFromObj</a>(3tcl), <a href="/docs/linux/man/3-tcl_exprobj/">Tcl_ExprObj</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>stackless, nonrecursive, execute, command, global, value, result, script</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008 Kevin B. Kenny. Copyright © 2018 Nathan Coulter.</p>
