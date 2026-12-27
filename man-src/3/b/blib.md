---
title: "blib(3)"
name: "blib"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blib/"
description: "blib – Use MakeMaker's uninstalled version of a package"
---

<p>blib – Use MakeMaker's uninstalled version of a package</p> <h2>SYNOPSIS</h2>
<pre><code> perl -Mblib script [args...]
 perl -Mblib=dir script [args...]</code></pre><h2>DESCRIPTION</h2>
<p>Looks for MakeMaker-like <i>'blib'</i> directory structure starting in <i>dir</i> (or current directory) and working back up to five levels of '..'.</p>
<p>Intended for use on command line with <b>-M</b> option as a way of testing arbitrary scripts against an uninstalled version of a package.</p>
<p>However it is possible to :</p>

<pre> use blib;
 or
 use blib '..';
</pre>
<p>etc. if you really must.</p> <h2>BUGS</h2>
<p>Pollutes global name space for development only task.</p> <h2>AUTHOR</h2>
<p>Nick Ing-Simmons nik@tiuk.ti.com</p>
