---
title: "tcllib_fhome(3)"
name: "tcllib_fhome"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcllib_fhome/"
description: "file::home – file home – Return home directory of current or other user"
---

<p>file::home – file home - Return home directory of current or other user</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.x</p><p>package require fhome ?1?</p><p>file home ?user?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a forward-compatibility implementation of Tcl 9's <b>file home</b> command (TIP 602), for Tcl 8.x.</p>
<dl> 
<dt><b>file</b> <b>home</b> ?<i>user</i>?</dt> 
<dd>Without argument, return the home directory of the current user. <p>With argument, return the home directory of the specified <i>user</i>.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>file</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>CATEGORY</h2>
<p>Utility</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2024 Andreas Kupries, BSD licensed
</pre>
