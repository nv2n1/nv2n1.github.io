---
title: "f2fslabel(8)"
name: "f2fslabel"
section: "8"
letter: "f"
url: "/docs/linux/man/8-f2fslabel/"
description: "f2fslabel – Change the label on an f2fs volume"
---

<p>f2fslabel – Change the label on an f2fs volume</p> <h2>SYNOPSIS</h2>
<pre><code>f2fslabel device [ volume-label ]</code></pre><h2>DESCRIPTION</h2>
<p><b>f2fslabel</b> will display or change the volume label on the f2fs located on <i>device.</i></p>
<p>If the optional argument <i>volume-label</i> is present, then <b>f2fslabel</b> will set the volume label to be <i>volume-label</i>.</p>
<p>Otherwise, <b>f2fslabel</b> will simply show the current label.</p> <h2>AUTHOR</h2>
<p><b>f2fslabel</b> was written by Dongwoo Lee (dwoo08.lee@samsung.com).</p> <h2>AVAILABILITY</h2>
<p><b>f2fslabel</b> is available from git://git.kernel.org/pub/scm/linux/kernel/git/jaegeuk/f2fs-tools.git.</p>
