---
title: "valtype_common(3)"
name: "valtype_common"
section: "3"
letter: "v"
url: "/docs/linux/man/3-valtype_common/"
description: "valtype::common – Validation, common code"
---

<p>valtype::common – Validation, common code</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require valtype::common ?1.1?</p><p>valtype::common::reject code text</p><p>valtype::common::badchar code ?text?</p><p>valtype::common::badcheck code ?text?</p><p>valtype::common::badlength code lengths ?text?</p><p>valtype::common::badprefix code prefixes ?text?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package implements a number of common commands used by the validation types in this module. These commands essentially encapsulate the throwing of validation errors, ensuring that a proper <b>-errorcode</b> is used. See section <b>Error Codes</b>.</p> <h2>API</h2>
<dl> 
<dt><b>valtype::common::reject</b> <i>code</i> <i>text</i></dt> 
<dd>The core command of this package it throws an <b>INVALID</b> error with the specified <i>text</i>. The first argument is a list of codes extending the <b>INVALID</b> with detail information.</dd> 
<dt><b>valtype::common::badchar</b> <i>code</i> ?<i>text</i>?</dt> 
<dd>This command throws an <b>INVALID CHAR</b> error with the specified <i>text</i>. The first argument is a list of codes providing details. These are inserted between the codes <b>INVALID</b> and <b>CHARACTER</b>.</dd> 
<dt><b>valtype::common::badcheck</b> <i>code</i> ?<i>text</i>?</dt> 
<dd>This command throws an <b>INVALID CHECK-DIGIT</b> error with the specified <i>text</i>, if any, extended by the standard text &quot;the check digit is incorrect&quot;. The first argument is a list of codes providing details. These are inserted between the codes <b>INVALID</b> and <b>CHECK_DIGIT</b>.</dd> 
<dt><b>valtype::common::badlength</b> <i>code</i> <i>lengths</i> ?<i>text</i>?</dt> 
<dd>This command throws an <b>INVALID LENGTH</b> error with the specified <i>text</i>, if any, extended by the standard text &quot;incorrect length, expected ... character(s)&quot;. The first argument is a list of codes providing details. These are inserted between the codes <b>INVALID</b> and <b>LENGTH</b>. The argument <i>lengths</i> is a list of the input lengths which had been expected, i.e. these are the valid lengths.</dd> 
<dt><b>valtype::common::badprefix</b> <i>code</i> <i>prefixes</i> ?<i>text</i>?</dt> 
<dd>This command throws an <b>INVALID PREFIX</b> error with the specified <i>text</i>, if any, extended by the standard text &quot;incorrect prefix, expected ...&quot;. The first argument is a list of codes providing details. These are inserted between the codes <b>INVALID</b> and <b>PREFIX</b>. The argument <i>prefixes</i> is a list of the input prefixes which had been expected, i.e. these are the valid prefixes.</dd>
</dl> <h2>ERROR CODES</h2>
<p>The errors thrown by the commands of this package all use the <b>-errorcode</b> <b>INVALID</b> to distinguish the input validation failures they represent from package internal errors.</p>
<p>To provide more detailed information about why the validation failed the <b>-errorCode</b> goes actually beyond that. First, it will contain a code detailing the type itself. This is supplied by the caller. This is then followed by values detailing the reason for the failure. The full set of <b>-errorCode</b>s which can be thrown by this package are shown below, with <b>&lt;&gt;</b> a placeholder for both the caller-supplied type-information, the type description.</p>
<dl> 
<dt>INVALID <b>&lt;&gt;</b> CHARACTER</dt> 
<dd>The input value contained one or more bad characters, i.e. characters which must not occur in the input for it to be a <b>&lt;&gt;</b>.</dd> 
<dt>INVALID <b>&lt;&gt;</b> CHECK-DIGIT</dt> 
<dd>The check digit of the input value is wrong. This usually signals a data-entry error, with digits transposed, forgotten, etc. Of course, th input may be an outright fake too.</dd> 
<dt>INVALID <b>&lt;&gt;</b> LENGTH</dt> 
<dd>The input value is of the wrong length to be a <b>&lt;&gt;</b>.</dd> 
<dt>INVALID <b>&lt;&gt;</b> PREFIX</dt> 
<dd>The input value does not start with the magic value(s) required for it to be a <b>&lt;&gt;</b>.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>valtype</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>Checking, Testing, Type checking, Validation, Value checking, isA</p> <h2>CATEGORY</h2>
<p>Validation, Type checking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2011 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
