---
title: "App::Prove::Plugin::andoc(3)"
name: "app-prove-plugin-andoc"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-prove-plugin-andoc/"
description: "App::Prove::Plugin::andoc – Select pandoc executable for tests"
---

<p>App::Prove::Plugin::andoc – Select pandoc executable for tests</p> <h2>SYNOPSIS</h2>
<pre><code>  # specify executable
  prove -Pandoc=bin/pandoc-2.1.2 ...
  # specify executable in ~/.pandoc/bin by version
  prove -Pandoc=2.1.2 ...</code></pre><h2>DESCRIPTION</h2>
<p>This plugin to prove modifies PATH to use a selected pandoc executable before running tests. See Pandoc::Release to download pandoc executables.</p> <h2>SEE ALSO</h2>
<p>Pandoc executable with package Pandoc can be specified by constructor or with environment variable &quot;PANDOC_PATH&quot;.</p>
