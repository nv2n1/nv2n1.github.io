---
title: "Net::CLI::Interact::Transport::Loopback(3)"
name: "net-cli-interact-transport-loopback"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cli-interact-transport-loopback/"
description: "Net::CLI::Interact::Transport::Loopback – Testable CLI connection"
---

<p>Net::CLI::Interact::Transport::Loopback – Testable CLI connection</p> <h2>DECRIPTION</h2>
<p>This module provides a wrapped instance of Perl which simply echoes back any input provided. This is used for the Net::CLI::Interact test suite.</p> <h2>INTERFACE</h2> <h3>app</h3>
<p>Defaults to the value of $^X (that is, Perl itself).</p> <h3>runtime_options</h3>
<p>Returns Perl options which turn it into a CLI emulator:</p>

<pre> -ne 'BEGIN { $| = 1 }; print $_, time, &quot;\nPROMPT&gt;\n&quot;;'
</pre>
<p>For example:</p>

<pre> some command
 some command
 1301578196
 PROMPT&gt;
</pre>
<p>In this case the output command was &quot;some command&quot; which was echoed, followed by the dummy command output (epoch seconds), followed by a &quot;prompt&quot;.</p> <h2>COMPOSITION</h2>
<p>See the following for further interface details:</p>
<dl> 
<dt>•</dt> 
<dd>Net::CLI::Interact::Transport::Base</dd>
</dl>
