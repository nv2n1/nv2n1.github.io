---

title: "guilt-guard(1)"
name: "guilt-guard"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guilt-guard/"
description: "guilt-guard – Assign guards to patches"
---

<p>guilt-guard – Assign guards to patches</p> <h2>SYNOPSIS</h2>
<pre><code>guilt guard [-l | --list | -n | --none | [&lt;patchname&gt;] [(+|-)&lt;guard&gt;...]]</code></pre><h2>DESCRIPTION</h2>
<p>Assign guards to the specified patch, or to the patch on top of the stack if no patch is given on the command line.</p>
<p>An unguarded patch is always pushed.</p>
<p>A positive guard begins with a +. A patch with a positive guard is pushed <b>only if</b> the guard is selected.</p>
<p>A negative guard begins with a -. A patch with a negative guard is always pushed, <b>unless</b> the guard is selected.</p> <h2>OPTIONS</h2>
<p>-l|--list</p>
<p>List all patches and their guards</p>
<p>-n|--none</p>
<p>Remove all guards from a patch</p> <h2>AUTHOR</h2>
<p>Written by Eric Lesh &lt;<b>eclesh@ucla.edu</b>[1]&gt;</p> <h2>DOCUMENTATION</h2>
<p>Documentation by Eric Lesh &lt;<b>eclesh@ucla.edu</b>[1]&gt;</p> <h2>GUILT</h2>
<p>Part of the <b><a href="/docs/linux/man/7-guilt/">guilt</a></b>(7) suite (Generated for Guilt v0.36)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>eclesh@ucla.edu</dd>
</dl>
<p>mailto:eclesh@ucla.edu</p>
