---
title: "catch(3)"
name: "catch"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catch/"
description: "catch – Evaluate script and trap exceptional returns"
---

<p>catch – Evaluate script and trap exceptional returns</p> <h2>SYNOPSIS</h2>
<p>catch script ?resultVarName? ?optionsVarName?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>catch</b> command may be used to prevent errors from aborting command interpretation. The <b>catch</b> command calls the Tcl interpreter recursively to execute <i>script</i>, and always returns without raising an error, regardless of any errors that might occur while executing <i>script</i>.</p>
<p>If <i>script</i> raises an error, <b>catch</b> will return a non-zero integer value corresponding to the exceptional return code returned by evaluation of <i>script</i>. Tcl defines the normal return code from script evaluation to be zero (0), or <b>TCL_OK</b>. Tcl also defines four exceptional return codes: 1 (<b>TCL_ERROR</b>), 2 (<b>TCL_RETURN</b>), 3 (<b>TCL_BREAK</b>), and 4 (<b>TCL_CONTINUE</b>). Errors during evaluation of a script are indicated by a return code of <b>TCL_ERROR</b>. The other exceptional return codes are returned by the <b>return</b>, <b>break</b>, and <b>continue</b> commands and in other special situations as documented. Tcl packages can define new commands that return other integer values as return codes as well, and scripts that make use of the <b>return -code</b> command can also have return codes other than the five defined by Tcl.</p>
<p>If the <i>resultVarName</i> argument is given, then the variable it names is set to the result of the script evaluation. When the return code from the script is 1 (<b>TCL_ERROR</b>), the value stored in <i>resultVarName</i> is an error message. When the return code from the script is 0 (<b>TCL_OK</b>), the value stored in <i>resultVarName</i> is the value returned from <i>script</i>.</p>
<p>If the <i>optionsVarName</i> argument is given, then the variable it names is set to a dictionary of return options returned by evaluation of <i>script</i>. Tcl specifies two entries that are always defined in the dictionary: <b>-code</b> and <b>-level</b>. When the return code from evaluation of <i>script</i> is not <b>TCL_RETURN</b>, the value of the <b>-level</b> entry will be 0, and the value of the <b>-code</b> entry will be the same as the return code. Only when the return code is <b>TCL_RETURN</b> will the values of the <b>-level</b> and <b>-code</b> entries be something else, as further described in the documentation for the <b>return</b> command.</p>
<p>When the return code from evaluation of <i>script</i> is <b>TCL_ERROR</b>, four additional entries are defined in the dictionary of return options stored in <i>optionsVarName</i>: <b>-errorinfo</b>, <b>-errorcode</b>, <b>-errorline</b>, and <b>-errorstack</b>. The value of the <b>-errorinfo</b> entry is a formatted stack trace containing more information about the context in which the error happened. The formatted stack trace is meant to be read by a person. The value of the <b>-errorcode</b> entry is additional information about the error stored as a list. The <b>-errorcode</b> value is meant to be further processed by programs, and may not be particularly readable by people. The value of the <b>-errorline</b> entry is an integer indicating which line of <i>script</i> was being evaluated when the error occurred. The value of the <b>-errorstack</b> entry is an even-sized list made of token-parameter pairs accumulated while unwinding the stack. The token may be “<b>CALL</b>”, in which case the parameter is a list made of the proc name and arguments at the corresponding level; or it may be “<b>UP</b>”, in which case the parameter is the relative level (as in <b>uplevel</b>) of the previous <b>CALL</b>. The salient differences with respect to <b>-errorinfo</b> are that:</p>
<dl> 
<dt>[1]</dt> 
<dd>it is a machine-readable form that is amenable to processing with [<b>foreach</b> {tok prm} ...],</dd> 
<dt>[2]</dt> 
<dd>it contains the true (substituted) values passed to the functions, instead of the static text of the calling sites, and</dd> 
<dt>[3]</dt> 
<dd>it is coarser-grained, with only one element per stack frame (like procs; no separate elements for <b>foreach</b> constructs for example).</dd>
</dl>
<p>The values of the <b>-errorinfo</b> and <b>-errorcode</b> entries of the most recent error are also available as values of the global variables <b>::errorInfo</b> and <b>::errorCode</b> respectively. The value of the <b>-errorstack</b> entry surfaces as <b>info errorstack</b>.</p>
<p>Tcl packages may provide commands that set other entries in the dictionary of return options, and the <b>return</b> command may be used by scripts to set return options in addition to those defined above.</p> <h2>EXAMPLES</h2>
<p>The <b>catch</b> command may be used in an <b>if</b> to branch based on the success of a script.</p>
 <pre>if { [<b>catch</b> {open $someFile w} fid] } {
    puts stderr &quot;Could not open $someFile for writing\n$fid&quot;
    exit 1
}</pre> <p>There are more complex examples of <b>catch</b> usage in the documentation for the <b>return</b> command.</p> <h2>SEE ALSO</h2>
<p>break(3tcl), continue(3tcl), dict(3tcl), error(3tcl), errorCode(3tcl), errorInfo(3tcl), info(3tcl), return(3tcl)</p> <h2>KEYWORDS</h2>
<p>catch, error, exception</p>
