---
title: "Proc::Killall(3)"
name: "proc-killall"
section: "3"
letter: "p"
url: "/docs/linux/man/3-proc-killall/"
description: "killall – Kill all instances of a process by pattern matching the command-line"
---

<p>killall – Kill all instances of a process by pattern matching the command-line</p> <h2>SYNOPSIS</h2>
<pre><code>        use Proc::Killall;
        killall('HUP', 'xterm'); # SIGHUP all xterms
        killall('KILL', '^netscape$'); # SIGKILL to "netscape"</code></pre><h2>DESCRIPTION</h2>
<p>This module provides one function, killall(), which takes two parameters: a signal name or number (see kill()) and a process pattern. This pattern is matched against the process' command-line as the &quot;ps&quot; command would show it (&quot;ps&quot; is not used internally, instead a package called &quot;Proc::ProcessTable&quot; is used).</p>
<p>&quot;killall&quot; searches the process table and sends that signal to all processes which match the pattern. The return value is the number of processes that were successfully signaled. If any kills failed, the $! variable will be set based on that last one that failed (even if a successful kill happened afterward).</p> <h2>AUTHOR</h2>
<p>Written in 2000 by Aaron Sherman &lt;ajs@ajs.com&gt;</p>
<p>&quot;Proc::Killall&quot; is copyright 2000 by Aaron Sherman, and may be distributed under the same terms as Perl itself.</p> <h2>PREREQUISITES</h2>
<p>&quot;Proc::ProcessTable&quot; is required for &quot;Proc::Killall&quot; to function.</p> <h2>SEE ALSO</h2>
<p>perl, perlfunc, perlvar, Proc::ProcessTable</p>
