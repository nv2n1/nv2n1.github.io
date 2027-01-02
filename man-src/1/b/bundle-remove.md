---
title: "bundle-remove(1)"
name: "bundle-remove"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-remove/"
description: "bundle-remove – Removes gems from the Gemfile"
---

<p><b>bundle-remove</b> - Removes gems from the Gemfile</p> <h2>SYNOPSIS</h2>
<pre><code>`bundle remove [GEM [GEM ...]]</code></pre><h2>DESCRIPTION</h2>
<p>Removes the given gems from the Gemfile while ensuring that the resulting Gemfile is still valid. If a gem cannot be removed, a warning is printed. If a gem is already absent from the Gemfile, and error is raised.</p>
<p>Example:</p>
<p>bundle remove rails</p>
<p>bundle remove rails rack</p>
