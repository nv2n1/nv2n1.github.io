---
title: "safe_loadTk(3)"
name: "safe_loadtk"
section: "3"
letter: "s"
url: "/docs/linux/man/3-safe_loadtk/"
description: "safe::loadTk – Load Tk into a safe interpreter."
---

<p>safe::loadTk – Load Tk into a safe interpreter.</p> <h2>SYNOPSIS</h2>
<p>safe::loadTk child ?-use windowId? ?-display displayName?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Safe Tk is based on Safe Tcl, which provides a mechanism that allows restricted and mediated access to auto-loading and packages for safe interpreters. Safe Tk adds the ability to configure the interpreter for safe Tk operations and load Tk into safe interpreters.</p>
<p>The <b>safe::loadTk</b> command initializes the required data structures in the named safe interpreter and then loads Tk into it. The interpreter must have been created with <b>safe::interpCreate</b> or have been initialized with <b>safe::interpInit</b>. The command returns the name of the safe interpreter. If <b>-use</b> is specified, the window identified by the specified system dependent identifier <i>windowId</i> is used to contain the “.” window of the safe interpreter; it can be any valid id, eventually referencing a window belonging to another application. As a convenience, if the window you plan to use is a Tk Window of the application you can use the window name (e.g., “<b>.x.y</b>”) instead of its window Id (e.g., from <b>winfo id</b> <b>.x.y</b>). When <b>-use</b> is not specified, a new toplevel window is created for the “.” window of the safe interpreter. On X11 if you want the embedded window to use another display than the default one, specify it with <b>-display</b>. See the <b>SECURITY ISSUES</b> section below for implementation details.</p> <h2>SECURITY ISSUES</h2>
<p>Please read the <b>safe</b> manual page for Tcl to learn about the basic security considerations for Safe Tcl.</p>
<p><b>safe::loadTk</b> adds the value of <b>tk_library</b> taken from the parent interpreter to the virtual access path of the safe interpreter so that auto-loading will work in the safe interpreter.</p>
<p>Tk initialization is now safe with respect to not trusting the child's state for startup. <b>safe::loadTk</b> registers the child's name so when the Tk initialization (<b>Tk_SafeInit</b>) is called and in turn calls the parent's <b>safe::InitTk</b> it will return the desired <b>argv</b> equivalent (<b>-use</b> <i>windowId</i>, correct <b>-display</b>, etc.)</p>
<p>When <b>-use</b> is not used, the new toplevel created is specially decorated so the user is always aware that the user interface presented comes from a potentially unsafe code and can easily delete the corresponding interpreter.</p>
<p>On X11, conflicting <b>-use</b> and <b>-display</b> are likely to generate a fatal X error.</p> <h2>SEE ALSO</h2>
<p>safe(3tcl), interp(3tcl), library(3tcl), load(3tcl), package(3tcl), source(3tcl), unknown(3tcl)</p> <h2>KEYWORDS</h2>
<p>alias, auto-loading, auto_mkindex, load, parent interpreter, safe interpreter, child interpreter, source</p>
