---
title: "Proc::Killfam(3)"
name: "proc-killfam"
section: "3"
letter: "p"
url: "/docs/linux/man/3-proc-killfam/"
description: "Proc::Killfam – kill a list of pids, and all their sub-children"
---

<p>Proc::Killfam – kill a list of pids, and all their sub-children</p> <h2>SYNOPSIS</h2>
<pre><code> use Proc::Killfam;
 killfam $signal, @pids;</code></pre><h2>DESCRIPTION</h2>
<p><b>killfam</b> accepts the same arguments as the Perl builtin <b>kill</b> command, but, additionally, recursively searches the process table for children and kills them as well.</p> <h2>EXAMPLE</h2>
<p><b>killfam 'TERM', ($pid1, </b><b>$pid2</b><b>, </b><b>@more_pids</b><b>)</b>;</p> <h2>KEYWORDS</h2>
<p>kill, signal</p>
