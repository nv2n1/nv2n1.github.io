---
title: "bundle-list2-7(1)"
name: "bundle-list2-7"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-list2-7/"
description: "bundle-list – List all the gems in the bundle"
---

<p><code>bundle-list</code> &#8211; List all the gems in the bundle </p>
<h2>Synopsis</h2>
<p><code>bundle list</code> [--name-only] [--paths] [--without-group=GROUP] [--only-group=GROUP]</p>
<h2>Description</h2>
<p>Prints a list of all the gems in the bundle including their version. </p>
<p> Example: </p>
<p> bundle list --name-only </p>
<p> bundle list --paths </p>
<p> bundle list --without-group test </p>
<p> bundle list --only-group dev </p>
<p> bundle list --only-group dev --paths</p>
<h2>Options</h2>
<dl>
<dt><code>--name-only</code></dt>
<dd>Print only the name of each gem.</dd>
<dt><code>--paths</code></dt>
<dd>Print the path to each gem in the bundle.</dd>
<dt><code>--without-group</code></dt>
<dd>Print all gems expect from a group.</dd>
<dt><code>--only-group</code></dt>
<dd>Print gems from a particular group. </dd>
</dl>
