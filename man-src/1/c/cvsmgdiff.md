---
title: "cvsmgdiff(1)"
name: "cvsmgdiff"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cvsmgdiff/"
description: "cvsmgdiff – uses mgdiff to display differences between any two cvs revisions."
---

<p>cvsmgdiff – uses mgdiff to display differences between any two cvs revisions.</p> <h2>SYNOPSIS</h2>
<pre><code>cvsmgdiff [-v⎪-h⎪-g gui⎪-r rev1 [-r rev2]] file ...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the cvsmgdiff program. This manual page was written for the Debian GNU/Linux distribution (but may be used by others), because the original program does not have a manual page.</p>
<p>This script lets you recursively diff the CVS directories you have checked out. To use, just pass in an optional revision levels and an optional file directory name. This script then will show you the differences you're interested in.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Print version information successfully</dd> 
<dt><b>-h</b></dt> 
<dd>Print help information</dd> 
<dt><b>-g</b> <i>gui</i></dt> 
<dd>Use the program <i>gui</i> as the user interface (default: <i>/usr/bin/mgdiff</i>)</dd> 
<dt><b>-r</b> <i>revision</i></dt> 
<dd>Specify the CVS revision to view. If just one <b>-r</b> option is given, view differences between that revision and the current file in the CVS working directory. If two <b>-r</b> options are given, compare those two revisions with each other.</dd>
</dl> <h2>AUTHOR</h2>
<p>cvsmgdiff appears to have been written by Paul Serice. This manual page was written by Ian Zimmerman &lt;itz@speakeasy.org&gt; for the Debian GNU/Linux project, but may be used by others. It was written with the assistance of <i><a href="/docs/linux/man/1-pod2man/">pod2man</a></i>(1).</p>
