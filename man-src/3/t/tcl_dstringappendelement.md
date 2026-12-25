---
title: "tcl_dstringappendelement(3)"
name: "tcl_dstringappendelement"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_dstringappendelement/"
description: "Tcl_DStringInit, Tcl_DStringAppend, Tcl_DStringAppendElement, Tcl_DStringStartSublist, Tcl_DStringEndSublist, Tcl_DStringLength, Tcl_DStringValue, Tcl_DStringSetLength, Tcl_DStringTrunc, Tcl_DStringFree, Tcl_DStringResult, Tcl_DStringGetResult – manipulate dynamic strings"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_DStringInit, Tcl_DStringAppend, Tcl_DStringAppendElement, Tcl_DStringStartSublist, Tcl_DStringEndSublist, Tcl_DStringLength, Tcl_DStringValue, Tcl_DStringSetLength, Tcl_DStringTrunc, Tcl_DStringFree, Tcl_DStringResult, Tcl_DStringGetResult - manipulate dynamic strings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_DStringInit(dsPtr)
char *
Tcl_DStringAppend(dsPtr, bytes, length)
char *
Tcl_DStringAppendElement(dsPtr, element)
Tcl_DStringStartSublist(dsPtr)
Tcl_DStringEndSublist(dsPtr)
int
Tcl_DStringLength(dsPtr)
char *
Tcl_DStringValue(dsPtr)
Tcl_DStringSetLength(dsPtr, newLength)
Tcl_DStringTrunc(dsPtr, newLength)
Tcl_DStringFree(dsPtr)
Tcl_DStringResult(interp, dsPtr)
Tcl_DStringGetResult(interp, dsPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_DString <i>*dsPtr</i> (in/out)</dt> 
<dd>Pointer to structure that is used to manage a dynamic string.</dd> 
<dt>const char <i>*bytes</i> (in)</dt> 
<dd>Pointer to characters to append to dynamic string.</dd> 
<dt>const char <i>*element</i> (in)</dt> 
<dd>Pointer to characters to append as list element to dynamic string.</dd> 
<dt>int <i>length</i> (in)</dt> 
<dd>Number of bytes from <i>bytes</i> to add to dynamic string. If -1, add all characters up to null terminating character.</dd> 
<dt>int <i>newLength</i> (in)</dt> 
<dd>New length for dynamic string, not including null terminating character.</dd> 
<dt>Tcl_Interp <i>*interp</i> (in/out)</dt> 
<dd>Interpreter whose result is to be set from or moved to the dynamic string. <pre>    </pre>  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>Dynamic strings provide a mechanism for building up arbitrarily long strings by gradually appending information. If the dynamic string is short then there will be no memory allocation overhead; as the string gets larger, additional space will be allocated as needed.</p>
<p><b>Tcl_DStringInit</b> initializes a dynamic string to zero length. The Tcl_DString structure must have been allocated by the caller. No assumptions are made about the current state of the structure; anything already in it is discarded. If the structure has been used previously, <b>Tcl_DStringFree</b> should be called first to free up any memory allocated for the old string.</p>
<p><b>Tcl_DStringAppend</b> adds new information to a dynamic string, allocating more memory for the string if needed. If <i>length</i> is less than zero then everything in <i>bytes</i> is appended to the dynamic string; otherwise <i>length</i> specifies the number of bytes to append. <b>Tcl_DStringAppend</b> returns a pointer to the characters of the new string. The string can also be retrieved from the <i>string</i> field of the Tcl_DString structure.</p>
<p><b>Tcl_DStringAppendElement</b> is similar to <b>Tcl_DStringAppend</b> except that it does not take a <i>length</i> argument (it appends all of <i>element</i>) and it converts the string to a proper list element before appending. <b>Tcl_DStringAppendElement</b> adds a separator space before the new list element unless the new list element is the first in a list or sub-list (i.e. either the current string is empty, or it contains the single character “{”, or the last two characters of the current string are “ {”). <b>Tcl_DStringAppendElement</b> returns a pointer to the characters of the new string.</p>
<p><b>Tcl_DStringStartSublist</b> and <b>Tcl_DStringEndSublist</b> can be used to create nested lists. To append a list element that is itself a sublist, first call <b>Tcl_DStringStartSublist</b>, then call <b>Tcl_DStringAppendElement</b> for each of the elements in the sublist, then call <b>Tcl_DStringEndSublist</b> to end the sublist. <b>Tcl_DStringStartSublist</b> appends a space character if needed, followed by an open brace; <b>Tcl_DStringEndSublist</b> appends a close brace. Lists can be nested to any depth.</p>
<p><b>Tcl_DStringLength</b> is a macro that returns the current length of a dynamic string (not including the terminating null character). <b>Tcl_DStringValue</b> is a macro that returns a pointer to the current contents of a dynamic string.</p>
<p><b>Tcl_DStringSetLength</b> changes the length of a dynamic string. If <i>newLength</i> is less than the string's current length, then the string is truncated. If <i>newLength</i> is greater than the string's current length, then the string will become longer and new space will be allocated for the string if needed. However, <b>Tcl_DStringSetLength</b> will not initialize the new space except to provide a terminating null character; it is up to the caller to fill in the new space. <b>Tcl_DStringSetLength</b> does not free up the string's storage space even if the string is truncated to zero length, so <b>Tcl_DStringFree</b> will still need to be called.</p>
<p><b>Tcl_DStringTrunc</b> changes the length of a dynamic string. This procedure is now deprecated. <b>Tcl_DStringSetLength</b> should be used instead.</p>
<p><b>Tcl_DStringFree</b> should be called when you are finished using the string. It frees up any memory that was allocated for the string and reinitializes the string's value to an empty string.</p>
<p><b>Tcl_DStringResult</b> sets the result of <i>interp</i> to the value of the dynamic string given by <i>dsPtr</i>. It does this by moving a pointer from <i>dsPtr</i> to the interpreter's result. This saves the cost of allocating new memory and copying the string. <b>Tcl_DStringResult</b> also reinitializes the dynamic string to an empty string.</p>
<p><b>Tcl_DStringGetResult</b> does the opposite of <b>Tcl_DStringResult</b>. It sets the value of <i>dsPtr</i> to the result of <i>interp</i> and it clears <i>interp</i>'s result. If possible it does this by moving a pointer rather than by copying the string.</p>
 <h2>KEYWORDS</h2>
<p>append, dynamic string, free, result</p>
