---
title: "stInterruptAction(3)"
name: "stinterruptaction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stinterruptaction/"
description: "stCatchSigs, stInterruptAction, stQuitAction, stTermAction, stCleanup, stExit – signal handling"
---

<p>stCatchSigs, stInterruptAction, stQuitAction, stTermAction, stCleanup, stExit – signal handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;config.h&gt;
#include &lt;sttk.h&gt;
void stCatchSigs (void);
Sfunc_t (*stInterruptAction)();
Sfunc_t (*stQuitAction)();
Sfunc_t (*stTermAction)();
void stCleanup (void);
void stExit (int exitCode);</code></pre><h2>DESCRIPTION</h2>
<p><i>stCatchSigs</i> activates a number of interrupt handlers, defined internally in the ShapeTools toolkit library. Interrupt handlers are defined for the signals SIGINT, SIGQUIT, SIGFPE, SIGBUS, SIGSEGV, and SIGTERM. All interrupt handlers, except the one for SIGINT, cause program termination after having done some cleanup work. The cleanup consists of removing all temporary files by calling stRmRegisteredFiles(3).</p>
<p>Some of the signal handlers are capable to execute functions defined by the application, while handling the interrupt. This mechanism is activated by assigning a functions address to the appropriate variable. The following is a complete List.</p>
<dl> 
<dt>Signal</dt> 
<dd>Variable</dd> 
<dt>SIGINT</dt> 
<dd><i>stInterruptAction</i></dd> 
<dt>SIGQUIT</dt> 
<dd><i>stQuitAction</i></dd> 
<dt>SIGTERM</dt> 
<dd><i>stTermAction</i></dd>
</dl>
<p><i>stCleanup</i> calls stRmRegisteredFiles(3) to remove all temporary files and the AtFS function <a href="/docs/linux/man/3-af_cleanup/">af_cleanup</a>(3) that orders AtFS's affairs.</p>
<p><i>stExit</i> does the same as stCleanup and additionally end the program execution returning <i>exitCode</i>.</p> <h2>SEE ALSO</h2>
<p>signal (3), stRmRegisteredFiles(3), <a href="/docs/linux/man/3-af_cleanup/">af_cleanup</a>(3).</p>
