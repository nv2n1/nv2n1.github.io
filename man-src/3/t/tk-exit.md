---
title: "Tk::exit(3)"
name: "tk-exit"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-exit/"
description: "Tk::exit – End the application"
---

<p>Tk::exit – End the application</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk qw(exit);
    ...
    B&lt;exit&gt;?(I&lt;returnCode&gt;)?;</code></pre><h2>DESCRIPTION</h2>
<p>Terminate the process, returning <i>returnCode</i> to the system as the exit status. If <i>returnCode</i> isn't specified then it defaults to 0.</p>
<p>If calling &quot;exit&quot; from code invoked via a Tk callback then this Tk version of &quot;exit&quot; cleans up more reliably than using the perl &quot;exit&quot;.</p> <h2>CAVEATS</h2>
<p>Using &quot;exit&quot; from a forked process will terminate both the child process <b>and</b> the parent process. As &quot;Tk::exit&quot; is imported by default one should use &quot;CORE::exit&quot; in the forked process instead.</p> <h2>KEYWORDS</h2>
<p>exit, process</p>
