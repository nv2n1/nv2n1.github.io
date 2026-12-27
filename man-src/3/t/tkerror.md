---
title: "tkerror(3)"
name: "tkerror"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tkerror/"
description: "tkerror – Command invoked to process background errors"
---

<p>tkerror – Command invoked to process background errors</p> <h2>SYNOPSIS</h2>
<p>tkerror message</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Note: as of Tk 4.1 the <b>tkerror</b> command has been renamed to <b>bgerror</b> because the event loop (which is what usually invokes it) is now part of Tcl. For backward compatibility the <b>bgerror</b> provided by the current Tk version still tries to call <b>tkerror</b> if there is one (or an auto loadable one), so old script defining that error handler should still work, but you should anyhow modify your scripts to use <b>bgerror</b> instead of <b>tkerror</b> because that support for the old name might vanish in the near future. If that call fails, <b>bgerror</b> posts a dialog showing the error and offering to see the stack trace to the user. If you want your own error management you should directly override <b>bgerror</b> instead of <b>tkerror</b>. Documentation for <b>bgerror</b> is available as part of Tcl's documentation.</p> <h2>KEYWORDS</h2>
<p>background error, reporting</p>
