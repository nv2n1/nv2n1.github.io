---
title: "xpathFunc(3)"
name: "xpathfunc"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpathfunc/"
description: "::dom::xpathFunc – Scripted XPath functions"
---

<p>::dom::xpathFunc – Scripted XPath functions</p> <h2>SYNOPSIS</h2>
<pre><code>::dom::xpathFunc::funcName ctxNode pos nodeListType nodeList ?type arg type arg...?
::dom::xpathFunc::namespaceURL::funcName ctxNode pos nodeListType nodeList ?type arg type arg...?
</code></pre><h2>DESCRIPTION</h2>
<p>tDOM's XPath engine supports custom XPath functions implemented by Tcl commands. When it encounters a function call to an unknown function name without a namespace qualifier, the XPath engine looks for a Tcl command of the same name in the <b>::dom::xpathFunc</b> namespace. If it encounters an unknown namespace-qualified function call, it looks for a Tcl namespace with a name equal to the function's full namespace URI inside <b>::dom::xpathFunc</b>, and a Tcl command named for the local part of the function's name inside that namespace. If it finds such a Tcl command, it is executed with at least the following arguments, to describe the current XPath context:</p>
<dl> 
<dt>ctxNode</dt> 
<dd>The <b>domNode</b> object command of the XPath context node.</dd> 
<dt>pos</dt> 
<dd>The XPath context position, in zero-based form - that is, the return value of the standard XPath <b>position()</b> function in the context would be <b>$pos - 1</b>.</dd> 
<dt>nodeListType</dt> 
<dd>The type name for <i>nodeList</i>, as for the <b>selectNodes</b> method's <i>typeVar</i>.</dd> 
<dt>nodeList</dt> 
<dd>The list of the current worked on XPath step result (as <b>selectNodes</b> would return them) in document order. <i>ctxNode</i> will be equal to <b>[lindex $nodeList $pos]</b>.</dd>
</dl>
<p>If the function call includes any arguments, two arguments will be appended to the command's argument list for each one:</p>
<dl> 
<dt>type</dt> 
<dd>The argument's type name, as for <b>selectNodes</b>'s <i>typeVar</i>.</dd> 
<dt>val</dt> 
<dd>The argument's value, as <b>selectNodes</b> would return it in an XPath expression's result set.</dd>
</dl>
<p>The command is required to return a 1- or 2-element Tcl list to provide the result of the XPath function call. If the result list has two elements, the first is the result's XPath type name, and the second is an appropriately encoded value (note that the <i>attrnodes</i> type name is not supported):</p>
<dl> 
<dt>bool</dt> 
<dd>Tcl boolean value acceptable to <b>Tcl_GetBooleanFromObj</b>.</dd> 
<dt>number</dt> 
<dd>Tcl numeric value acceptable to <b>Tcl_GetSizeIntFromObj</b> or <b>Tcl_GetDoubleFromObj</b>.</dd> 
<dt>string</dt> 
<dd>Simple string.</dd> 
<dt>nodes</dt> 
<dd>Tcl list of <b>domNode</b> object commands.</dd> 
<dt>attrvalues</dt> 
<dd>Alias for <i>string</i>.</dd>
</dl>
<p>If the result list has only one element, it is treated as a simple string. It is an error for the result to have zero elements, more than two elements, or to be invalid as a Tcl list, and it is an error if the <i>val</i> of a two-part result does not match the requirements described above for its <i>type</i>.</p> <h2>EXAMPLES</h2>
<p>A simple workalike for the XPath 2/3 <b>fn:matches()</b> function, not otherwise available in an XPath 1.0 engine such as tDOM's:</p> <pre>proc ::dom::xpathFunc::regmatch {
    ctxNode pos nodeListType nodeList
    inputType inputVal patternType patternVal
} {
    set input [::dom::xpathFuncHelper::coerce2string $inputType $inputVal]
    set pattern [::dom::xpathFuncHelper::coerce2string $patternType $patternVal]
    return [list bool [regexp -- $pattern $input]]
}</pre> <h2>HELPER PROCS</h2>
<p>The <b>::dom::xpathFuncHelper</b> namespace contains helper procs for the convenience of scripted XPath functions:</p>
<dl> 
<dt><b>coerce2number </b><i>type</i><b> </b><i>val</i><b></b></dt> 
<dd> Given a <i>type</i> and <i>val</i> as provided to scripted XPath functions in their argument lists, convert the <i>val</i> to a number in a manner appropriate for its <i>type</i>:</dd>
</dl> <dl> 
<dt>empty</dt> 
<dd>Always zero.</dd> 
<dt>number</dt> 
<dd>Unchanged.</dd> 
<dt>string</dt> 
<dd>Unchanged. (Note that no error is raised if <i>val</i> is not numeric.)</dd> 
<dt>attrvalues</dt> 
<dd><i>value</i>'s first element.</dd> 
<dt>nodes</dt> 
<dd>The result of the <b>number()</b> XPath function called on the first node in the list.</dd> 
<dt>attrnodes</dt> 
<dd>The value of the single attribute assumed to be in <i>value</i>. Note that no error is raised if this value is non-numeric.</dd>
</dl> <dl> 
<dt><b>coerce2string </b><i>type</i><b> </b><i>val</i><b></b></dt> 
<dd> As for <b>coerce2number</b>, but convert <i>val</i> to a pure string:</dd>
</dl> <dl> 
<dt>empty</dt> 
<dd>The empty string.</dd> 
<dt>number</dt> 
<dd>Unchanged.</dd> 
<dt>string</dt> 
<dd>Unchanged.</dd> 
<dt>attrvalues</dt> 
<dd><i>value</i>'s first element.</dd> 
<dt>nodes</dt> 
<dd>The result of the <b>string()</b> XPath function called on the first node in the list.</dd> 
<dt>attrnodes</dt> 
<dd>The value of the single attribute assumed to be in <i>value</i>.</dd>
</dl> <h2>LIMITS</h2>
<p>Custom XPath function names are limited to 200 characters, including any namespace URI and the <b>::</b> Tcl namespace separator between it and the local part. Function calls may have a maximum of 22 arguments (the argument values itself may be large nodesets). If you really need more this limits may be adjusted by build time defines. Tcl commands created with the deprecated <b>Tcl_CreateCommand</b> interface cannot be used as scripted XPath functions.</p>
<p>You <b>must not</b> alter any of the DOM trees from which nodes are provided to a scripted XPath function as argument (this is true for the ctxNode argument as well as for the nodes in the nodeList argument). Use them strictly read-only. Ignoring this advice may have any unpredictable results including segmentation faults or security problems.</p> <h2>KEYWORDS</h2>
<p>XPath</p>
