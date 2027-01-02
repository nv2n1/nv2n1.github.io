---
title: "Debbugs::Estraier(3)"
name: "debbugs-estraier"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-estraier/"
description: "Debbugs::Estraier – Routines for interfacing bugs to HyperEstraier"
---

<p>Debbugs::Estraier -- Routines for interfacing bugs to HyperEstraier</p> <h2>SYNOPSIS</h2>
<pre><code>use Debbugs::Estraier;</code></pre> <h2>BUGS</h2>
<p>None known.</p> <h3>remove_old_message</h3>
<pre>     remove_old_message($est,300000,50);
</pre>
<p>Removes all messages which are no longer in the log</p>
