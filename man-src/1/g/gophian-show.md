---
title: "gophian-show(1)"
name: "gophian-show"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gophian-show/"
description: "gophian-show – Show Debian Go package by name or import path"
---

<p>gophian-show – Show Debian Go package by name or import path</p> <h2>SYNOPSIS</h2>
<pre><code>gophian show &lt;QUERY&gt; [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Show Debian package information for the given package name or Go import path. This subcommand makes use of the <b>XS-Go-Import-Path</b> field specified Debian source packages for Go programs and libraries, and can only find packages with this field specified.</p> <h2>ARGUMENTS</h2>
<p><b>QUERY</b> - Debian package name or Go import path.</p> <h2>OPTIONS</h2>
<p><b>--help</b> - Show help message and exit.</p> <h2>SEE ALSO</h2>
<p><i>gophian-search</i>(1)</p>
