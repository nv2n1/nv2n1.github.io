---
title: "ascommand(1)"
name: "ascommand"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ascommand/"
description: "ascommand – send commands to AfterStep"
---

<p>ascommand – send commands to AfterStep</p> <h2>SYNOPSIS</h2>
<pre><code>ascommand [-f file] [-h] [-i] [-v] [-w id] [--] [command]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ascommand</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>ascommand</b> is a program, which sends commands to the AfterStep Window Manager.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <b>--file</b></dt> 
<dd>input commands from file (- means stdin)</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>this help</dd>
</dl>
<p><b>-i</b> <b>--interactive</b> starts interactive communication with AfterStep</p>
<dl> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>print version information</dd> 
<dt><b>-w</b> <b>--window-id</b></dt> 
<dd>window id to send to AfterStep (in hex)</dd> 
<dt><b>--</b></dt> 
<dd>end parsing of command line options</dd> 
<dt>command</dt> 
<dd>command to send to AfterStep</dd>
</dl>
<p>If <b>-f</b> - or <b>-i</b> is specified, ascommand will read commands from standard input, and print results on standard output. <b>-i</b> is noisier than <b>-f</b> -.</p> <h2>SEE ALSO</h2>
<p><b>afterstep</b>(1x).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Robert Luberda &lt;robert@debian.org&gt;, using <b><a href="/docs/linux/man/1-help2man/">help2man</a></b>(1) program, for the Debian GNU/Linux system (but may be used by others).</p>
