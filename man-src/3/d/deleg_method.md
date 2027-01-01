---
title: "deleg_method(3)"
name: "deleg_method"
section: "3"
letter: "d"
url: "/docs/linux/man/3-deleg_method/"
description: "deleg_method – Creation of comm delegates (snit methods)"
---

<p>deleg_method – Creation of comm delegates (snit methods)</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require snit ?1.1?</p><p>package require interp::delegate::method ?0.3?</p><p>::interp::delegate::method ?-async? name arguments comm id</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a single command for use within <b>snit</b> type definition (i.e. actually a <b>snit::macro</b>) for the convenient creation of methods which delegate the actual work to a remote location via a &quot;channel&quot; created by the package <b>comm</b>.</p> <h2>API</h2>
<dl> 
<dt><b>::interp::delegate::method</b> ?<b>-async</b>? <i>name</i> <i>arguments</i> <i>comm</i> <i>id</i></dt> 
<dd>This commands creates a method which is named by <i>name</i>. All invokations of this method will delegate the actual work to the remote location identified by the comm channel <i>comm</i> and the endpoint <i>id</i>. <p>The name of the remote method invoked by the delegator is identical to the name of the method itself.</p> <p>Normally the generated method marshalls the <i>arguments</i>, and returns the result from the remote method as its own result. If however the option <b>-async</b> was specified then the generated method will not wait for a result and return immediately.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>interp</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>comm, delegation, interpreter, method, snit</p> <h2>CATEGORY</h2>
<p>Programming tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2006 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
