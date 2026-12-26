---

title: "gio-querymodules(1)"
name: "gio-querymodules"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gio-querymodules/"
description: "gio-querymodules – GIO module cache creation"
---

<p>gio-querymodules - GIO module cache creation</p> <h2>SYNOPSIS</h2>
<pre><code>gio-querymodules DIRECTORY…</code></pre><h2>DESCRIPTION</h2>
<p><b>gio-querymodules</b> creates a <b>giomodule.cache</b> file in the listed directories. This file lists the implemented extension points for each module that has been found. It is used by GIO at runtime to avoid opening all modules just to find out which extension points they are implementing.</p>
<p>GIO modules are usually installed in the <b>gio/modules</b> subdirectory of libdir.</p>
