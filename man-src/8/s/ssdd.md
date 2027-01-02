---
title: "ssdd(8)"
name: "ssdd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-ssdd/"
description: "ssdd – have a tracer do a bunch of PTRACE_SINGLESTEPs"
---

<p># SPDX-License-Identifier: GPL-2.0-or-later</p><h2>NAME</h2>
<p>ssdd - have a tracer do a bunch of PTRACE_SINGLESTEPs</p> <h2>SYNOPSIS</h2>
<pre><code>ssdd [-f|--forks NUM] [-h|--help] [-i|--iters NUM] [--json FILENAME]</code></pre><h2>DESCRIPTION</h2>
<p>Have a tracer do a bunch of PTRACE_SINGLESTEPs against a tracee as fast as possible. Create several of these tracer/tracee pairs and see if they can be made to interfere with each other. The tracer waits on each PTRACE_SINGLESTEP with a <a href="/docs/linux/man/2-waitpid/">waitpid</a>(2) and checks that waitpid's return values for correctness.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f, --forks=NUM</b></dt> 
<dd>number of tracer/tracee pairs to fork off. <br/> Default is 10.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display usage</dd> 
<dt><b>-i, --iters=NUM</b></dt> 
<dd>number of PTRACE_SINGLESTEP iterations to do before declaring success, for each tracer tracee pair set up. <br/> Default is 10,000. <br/> NUM must be at least 1</dd> 
<dt><b>--json=FILENAME</b></dt> 
<dd>Write final results into FILENAME, JSON formatted.</dd>
</dl> <h2>AUTHOR</h2>
<p>ssdd was written by Joe Korty &lt;joe.korty@concurrent-rt.com&gt;</p>
<p>This manual page was written by John Kacur &lt;jkacur@redhat.com&gt;</p>
