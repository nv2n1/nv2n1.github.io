---
title: "tcllib_throw(3)"
name: "tcllib_throw"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcllib_throw/"
description: "throw – throw – Throw an error exception with a message"
---

<p>throw – throw - Throw an error exception with a message</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require throw ?1.1?</p><p>::throw error_code error_message</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a forward-compatibility implementation of Tcl 8.6's <b>throw</b> command (TIP 329), for Tcl 8.5. The code was directly pulled from Tcl 8.6 revision ?, when try/finally was implemented as Tcl procedure instead of in C.</p>
<dl> 
<dt><b>::throw</b> <i>error_code</i> <i>error_message</i></dt> 
<dd>throw is merely a reordering of the arguments of the error command. It throws an error with the indicated error code and error message.</dd>
</dl> <h2>EXAMPLES</h2> <pre><b>throw</b> {MYERROR CODE} &quot;My error message&quot;
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>try</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>error(3tcl)</p> <h2>KEYWORDS</h2>
<p>error, return, throw</p> <h2>CATEGORY</h2>
<p>Utility</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2015 Miguel Martínez López, BSD licensed
</pre>
