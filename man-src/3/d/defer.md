---
title: "defer(3)"
name: "defer"
section: "3"
letter: "d"
url: "/docs/linux/man/3-defer/"
description: "defer – Defered execution"
---

<p>defer – Defered execution</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require defer ?1.1?</p><p>::defer::defer ?command? ?arg1? ?arg2? ?argN...?</p><p>::defer::with variableList script</p><p>::defer::autowith script</p><p>::defer::cancel ?id...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>defer</b> commands allow a developer to schedule actions to happen as part of the current variable scope terminating. This is most useful for dealing with cleanup activities. Since the defered actions always execute, and always execute in the reverse order from which the defer statements themselves execute, the programmer can schedule the cleanup of a resource (for example, a channel) as soon as that resource is acquired. Then, later if the procedure or lambda ends, either due to an error, or an explicit return, the cleanup of that resource will always occur.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::defer::defer</b> ?<i>command</i>? ?<i>arg1</i>? ?<i>arg2</i>? ?<i>argN...</i>?</dt> 
<dd>Defers execution of some code until the current variable scope ends. Each argument is concatencated together to form the script to execute at deferal time. Multiple defer statements may be used, they are executed in the order of last-in, first-out. The return value is an identifier which can be used later with <b>defer::cancel</b></dd> 
<dt><b>::defer::with</b> <i>variableList</i> <i>script</i></dt> 
<dd>Defers execution of a script while copying the current value of some variables, whose names specified in <i>variableList</i>, into the script. The script acts like a lambda but executes at the same level as the <b>defer::with</b> call. The return value is the same as <b>::defer::defer</b></dd> 
<dt><b>::defer::autowith</b> <i>script</i></dt> 
<dd>The same as <b>::defer::with</b> but uses all local variables in the variable list.</dd> 
<dt><b>::defer::cancel</b> ?<i>id...</i>?</dt> 
<dd>Cancels the execution of a defered action. The <i>id</i> argument is the identifier returned by <b>::defer::defer</b>, <b>::defer::with</b>, or <b>::defer::autowith</b>. Any number of arguments may be supplied, and all of the IDs supplied will be cancelled.</dd>
</dl> <h2>EXAMPLES</h2> <pre>	package require defer 1
	apply {{} {
		set fd [open /dev/null]
		defer::defer close $fd
	}}
</pre> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 

</dl> <h2>AUTHORS</h2>
<p>Roy Keene</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>defer</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>cleanup, golang</p> <h2>CATEGORY</h2>
<p>Utility</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2017, Roy Keene
</pre>
