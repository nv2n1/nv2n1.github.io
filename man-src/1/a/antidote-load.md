---
title: "antidote-load(1)"
name: "antidote-load"
section: "1"
letter: "a"
url: "/docs/linux/man/1-antidote-load/"
description: "antidote-load – statically source bundles"
---

<p>antidote-load – statically source bundles</p> <h2>SYNOPSIS</h2>
<pre><code>antidote load [&lt;bundlefile&gt; [&lt;staticfile&gt;]]</code></pre><h2>DESCRIPTION</h2>
<p><b>antidote-load</b> will turn the bundle file into a static load file and then source it.</p>
<p>The default bundle file is ${ZDOTDIR:-$HOME}/.zsh_plugins.txt. This can be overridden with the following zstyle:</p>
 <pre>zstyle ':antidote:bundle' file /path/to/my/bundle_file.txt</pre> <p>The default static file is ${ZDOTDIR:-$HOME}/.zsh_plugins.zsh. This can be overridden with the following zstyle:</p>
 <pre>zstyle ':antidote:static' file /path/to/my/static_file.zsh</pre> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show the help documentation.</p>
<p><b>[&lt;bundlefile&gt;]</b></p>
<p>The plugins file to source if not using the default. Defaults to ${ZDOTDIR:-$HOME}/.zsh_plugins.txt or the zstyle setting.</p>
<p><b>[&lt;staticfile&gt;]</b></p>
<p>The static plugins file to generate if not using the default. Defaults to ${ZDOTDIR:-$HOME}/.zsh_plugins.zsh or the zstyle setting.</p> <h2>BUGS</h2>
<p>See GitHub Issues: <i></i> &lt;https://github.com/mattmc3/antidote/issues&gt;</p> <h2>AUTHORS</h2>
<p>•Copyright (c) 2021-2026 Matt McElheny</p>

<p>•antidote contributors: <i></i> &lt;https://github.com/mattmc3/antidote/graphs/contributors&gt;</p> <h2>LICENSE</h2>
<p>MIT</p>
