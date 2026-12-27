---
title: "Dpkg::Exit(3)"
name: "dpkg-exit"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-exit/"
description: "Dpkg::Exit – program exit handlers"
---

<p>Dpkg::Exit – program exit handlers</p> <h2>DESCRIPTION</h2>
<p>The Dpkg::Exit module provides support functions to run handlers on exit.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>push_exit_handler($func)</dt> 
<dd>Register a code reference into the exit function handlers stack.</dd> 
<dt><b>pop_exit_handler()</b></dt> 
<dd>Pop the last registered exit handler from the handlers stack.</dd> 
<dt><b>run_exit_handlers()</b></dt> 
<dd>Run the registered exit handlers.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 2.00 (dpkg 1.20.0)</h3>
<p>Hide variable: @handlers.</p> <h3>Version 1.01 (dpkg 1.17.2)</h3>
<p>New functions: <b>push_exit_handler()</b>, <b>pop_exit_handler()</b>, <b>run_exit_handlers()</b></p>
<p>Deprecated variable: @handlers</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
