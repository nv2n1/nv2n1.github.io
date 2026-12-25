---

title: "make-first-existing-target(1)"
name: "make-first-existing-target"
section: "1"
letter: "m"
url: "/docs/linux/man/1-make-first-existing-target/"
description: "make-first-existing-target – runs make on one of several targets"
---

<p>make-first-existing-target – runs make on one of several targets</p> <h2>SYNOPSIS</h2>
<pre><code>make-first-existing-target [-c cmd] target1 [target2 ...] --
    [make-options]</code></pre><h2>DESCRIPTION</h2>
<p>The design of <i><a href="/docs/linux/man/1-make/">make</a></i>(1) causes difficulty when you know that a Makefile probably has one of several standardized target names, and want build machinery to run exactly one of them, propagating any errors. <i><a href="/docs/linux/man/1-make/">make</a></i>(1) will exit 2 if a target does not exist, but an existing target may also exit 2 due to some other failure. Makefiles cannot be reliably parsed to find targets by anything less Turing-complete than make, and make itself does not provide a way to enumerate the targets in a Makefile. It may not even be possible to enumerate the targets in a Makefile without executing part of it. (Proof of this is left as an exercise for the reader.)</p>
<p>This program avoids the problems described above, by attempting to call each specified target in turn, until it observes make actually doing something for one of them.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-c cmd</dt> 
<dd>This can be used to specify the make command to run. Default is &quot;make&quot;.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is 0 if at least one target existed and was successfully run, and nonzero otherwise.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joey@kitenet.net&gt;</p> <h2>LICENSE</h2>
<p>Same as GNU make.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-make/">make</a></i>(1)</p>
