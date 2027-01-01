---
title: "lazyset(3)"
name: "lazyset"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lazyset/"
description: "lazyset – Lazy evaluation"
---

<p>lazyset – Lazy evaluation</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require lazyset ?1.1?</p><p>::lazyset::variable ?-array boolean? ?-appendArgs boolean? variableName commandPrefix</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>lazyset</b> package provides a mechanism for deferring execution of code until a specific variable or any index of an array is referenced.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::lazyset::variable</b> ?<i>-array boolean</i>? ?<i>-appendArgs boolean</i>? <i>variableName</i> <i>commandPrefix</i></dt> 
<dd>Arrange for the code specified as <i>commandPrefix</i> to be executed when the variable whose name is specified by <i>variableName</i> is read for the first time. If the optional argument <i>-array boolean</i> is specified as true, then the variable specified as <i>variableName</i> is treated as an array and attempting to read any index of the array causes that index to be set by the <i>commandPrefix</i> as they are read. If the optional argument <i>-appendArgs boolean</i> is specified as false, then the variable name and subnames are not appended to the <i>commandPrefix</i> before it is evaluated. If the argument <i>-appendArgs boolean</i> is not specified or is specified as true then 1 or 2 additional arguments are appended to the <i>commandPrefix</i>. If <i>-array boolean</i> is specified as true, then 2 arguments are appended corresponding to the name of the variable and the index, otherwise 1 argument is appended containing the name of variable. The <i>commandPrefix</i> code is run in the same scope as the variable is read.</dd>
</dl> <h2>EXAMPLES</h2> <pre>	::lazyset::variable page {apply {{name} {
		package require http
		set token [http::geturl http://www.tcl.tk/]
		set data [http::data $token]
		return $data
	}}}
	puts $page
</pre> <pre>	::lazyset::variable -array true page {apply {{name index} {
		package require http
		set token [http::geturl $index]
		set data [http::data $token]
		return $data
	}}}
	puts $page(http://www.tcl.tk/)
</pre> <pre>	::lazyset::variable -appendArgs false simple {
		return -level 0 42
	}
	puts $simple
</pre> <h2>AUTHORS</h2>
<p>Roy Keene</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>utility</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>CATEGORY</h2>
<p>Utility</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2018 Roy Keene
</pre>
