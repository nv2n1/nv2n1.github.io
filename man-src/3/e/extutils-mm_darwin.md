---
title: "ExtUtils::MM_Darwin(3)"
name: "extutils-mm_darwin"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-mm_darwin/"
description: "ExtUtils::MM_Darwin – special behaviors for OS X"
---

<p>ExtUtils::MM_Darwin – special behaviors for OS X</p> <h2>SYNOPSIS</h2>
<pre><code>    For internal MakeMaker use only</code></pre><h2>DESCRIPTION</h2>
<p>See ExtUtils::MM_Unix or ExtUtils::MM_Any for documentation on the methods overridden here.</p> <h3>Overridden Methods</h3>
<p><i>init_dist</i></p>
<p>Turn off Apple tar's tendency to copy resource forks as &quot;._foo&quot; files.</p>
<p><i>cflags</i></p>
<p>Over-ride Apple's automatic setting of -Werror</p>
