---
title: "bundle-show(1)"
name: "bundle-show"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-show/"
description: "bundle-show – Shows all the gems in your bundle, or the path to a gem"
---

<p><b>bundle-show</b> - Shows all the gems in your bundle, or the path to a gem</p> <h2>SYNOPSIS</h2>
<pre><code>bundle show [GEM] [--paths]</code></pre><h2>DESCRIPTION</h2>
<p>Without the [GEM] option, <b>show</b> will print a list of the names and versions of all gems that are required by your [<b>Gemfile(5)</b>][Gemfile(5)], sorted by name.</p>
<p>Calling show with [GEM] will list the exact location of that gem on your machine.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--paths</b></dt> 
<dd>List the paths of all gems that are required by your [<b>Gemfile(5)</b>][Gemfile(5)], sorted by gem name.  </dd>
</dl>
