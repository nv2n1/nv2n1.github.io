---
title: "FvwmDebug1(1)"
name: "fvwmdebug1"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwmdebug1/"
description: "FvwmDebug – the FVWM module debugger"
---

<p>FvwmDebug – the FVWM module debugger</p> <h2>SYNOPSIS</h2>
<pre><code>FvwmDebug is spawned by fvwm, so no command line invocation will work.</code></pre><h2>DESCRIPTION</h2>
<p>The FvwmDebug captures the stream of module packets coming from fvwm, and displays them on stderr.</p>
 <h2>COPYRIGHTS</h2>
<p>The FvwmDebug program, and the concept for interfacing this module to the Window Manager, are all original work by Robert Nation</p>
<p>Copyright 1994, Robert Nation. No guarantees or warranties or anything are provided or implied in any way whatsoever. Use this program at your own risk. Permission to use this program for any purpose is given, as long as the copyright is kept intact.</p>

 <h2>INITIALIZATION</h2>
<p>During initialization, the FvwmDebug requests that fvwm dump a complete window list into its pipe. These packets are terminated with and &quot;end Send_WindowList&quot; message.</p>
 <h2>INVOCATION</h2>
<p>FvwmDebug can be invoked by inserting the line 'Module FvwmDebug' in the .fvwmrc file. This can be placed on a line by itself, if FvwmDebug is to be spawned during fvwm's initialization, or can be bound to a menu or mouse button or keystroke to invoke it later. Fvwm will search directory specified in the ModulePath configuration option to attempt to locate FvwmDebug.</p>
 <h2>CONFIGURATION OPTIONS</h2>
<p>There are no configuration options.</p>

 <h2>AUTHOR</h2>
<p>Robert Nation</p>
