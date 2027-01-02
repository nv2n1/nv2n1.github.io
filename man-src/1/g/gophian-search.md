---
title: "gophian-search(1)"
name: "gophian-search"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gophian-search/"
description: "gophian-search – Search Debian Go packages by name and import path"
---

<p>gophian-search – Search Debian Go packages by name and import path</p> <h2>SYNOPSIS</h2>
<pre><code>gophian search &lt;QUERY&gt; [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Search for and list Debian packages with the given package name or Go import path. This subcommand makes use of the <b>XS-Go-Import-Path</b> field specified Debian source packages for Go programs and libraries, and can only find packages with this field specified.</p> <h2>ARGUMENTS</h2>
<p><b>QUERY</b> - Debian package name or Go import path.</p> <h2>OPTIONS</h2>
<p><b>--help</b> - Show help message and exit.</p>
