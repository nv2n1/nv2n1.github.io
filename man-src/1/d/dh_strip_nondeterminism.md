---
title: "dh_strip_nondeterminism(1)"
name: "dh_strip_nondeterminism"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_strip_nondeterminism/"
description: "dh_strip_nondeterminism – strip uninteresting, nondeterministic information from files"
---

<p>dh_strip_nondeterminism – strip uninteresting, nondeterministic information from files</p> <h2>SYNOPSIS</h2>
<pre><code>dh_strip_nondeterminism [debhelper options] [-Xitem]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_strip_nondeterminism</b> is a debhelper program that is responsible for stripping uninteresting, nondeterministic information, such as timestamps, from compiled files so that the build is reproducible.</p>
<p>This program examines your package build directories and works out what to strip on its own. It uses <b><a href="/docs/linux/man/1-file/">file</a></b>(1) and filenames to figure out what files should have nondeterminism stripped from them. In general it seems to make very good guesses, and will do the right thing in almost all cases.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-X</b><i>item</i>, <b>--exclude=</b><i>item</i></dt> 
<dd>Exclude files that contain <i>item</i> anywhere in their filename from being stripped. You may use this option multiple times to build up a list of things to exclude.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHORS</h2>
<p>Andrew Ayer &lt;agwa@andrewayer.name&gt; Chris Lamb &lt;lamby@debian.org&gt;</p>
