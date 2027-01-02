---
title: "requestbackport(1)"
name: "requestbackport"
section: "1"
letter: "r"
url: "/docs/linux/man/1-requestbackport/"
description: "requestbackport – File a backport request bug"
---

<p>requestbackport – File a backport request bug</p>
 <h2>SYNOPSIS</h2>
<pre><code>requestbackport [options] package</code></pre><h2>DESCRIPTION</h2>
<p>Determine the intermediate releases that <i>package</i> needs to be backported to, list all reverse-dependencies, and file the backporting request. <b>requestbackport</b> will include a testing checklist in the bug.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>DEST</i>, <b>--destination</b>=<i>DEST</i></dt> 
<dd>Backport to <i>DEST</i> release and necessary intermediate releases. Default: current stable release.</dd> 
<dt><b>-s</b> <i>SOURCE</i>, <b>--source</b>=<i>SOURCE</i></dt> 
<dd>Backport from <i>SOURCE</i> release. Default: current development release.</dd> 
<dt><b>-l</b> <i>INSTANCE</i>, <b>--lpinstance</b>=<i>INSTANCE</i></dt> 
<dd>Launchpad instance to connect to. Default: <b>production</b>.</dd> 
<dt><b>--no-conf</b></dt> 
<dd>Don't read config files or environment variables</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message and exit.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>backportpackage</b>(1), <b>reverse-depends</b>(1), <b>https://wiki.ubuntu.com/UbuntuBackports</b>.</p>
 <h2>AUTHORS</h2>
<p><b>requestbackport</b> and this manpage were written by Stefano Rivera &lt;stefanor@ubuntu.com&gt;.</p>
<p>Both are released under the terms of the ISC License.</p>
