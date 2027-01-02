---
title: "antidote-install(1)"
name: "antidote-install"
section: "1"
letter: "a"
url: "/docs/linux/man/1-antidote-install/"
description: "antidote-install – install a bundle"
---

<p>antidote-install – install a bundle</p> <h2>SYNOPSIS</h2>
<pre><code>antidote install [-h|--help] [-k|--kind &lt;kind&gt;] [-p|--path &lt;path&gt;] [-a|--autoload &lt;path&gt;] [-c|--conditional &lt;func&gt;] [--pre &lt;func&gt;] [--post &lt;func&gt;] [--pin &lt;sha&gt;] [-b|--branch &lt;branch&gt;] &lt;bundle&gt; [&lt;bundlefile&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>antidote-install</b> clones a new bundle and adds it to your plugins file.</p>
<p>The default bundle file is ${ZDOTDIR:-$HOME}/.zsh_plugins.txt. This can be overridden with the following zstyle:</p>
 <pre>zstyle ':antidote:bundle' file /path/to/my/bundle_file.txt</pre> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show the help documentation.</p>
<p><b>-k, --kind &lt;kind&gt;</b></p>
<p>The kind of bundle. Valid values: autoload, fpath, path, clone, defer, zsh.</p>
<p><b>-p, --path &lt;path&gt;</b></p>
<p>A relative subpath within the bundle where the plugin is located.</p>
<p><b>-b, --branch &lt;branch&gt;</b></p>
<p>The git branch to use.</p>
<p><b>-a, --autoload &lt;path&gt;</b></p>
<p>A relative subpath within the bundle where autoload function files are located.</p>
<p><b>-c, --conditional &lt;func&gt;</b></p>
<p>A conditional function used to check whether to load the bundle.</p>
<p><b>--pre &lt;func&gt;</b></p>
<p>A function to be called prior to loading the bundle.</p>
<p><b>--post &lt;func&gt;</b></p>
<p>A function to be called after loading the bundle.</p>
<p><b>--pin &lt;sha&gt;</b></p>
<p>Pin the bundle to a specific commit SHA. Pinned bundles are skipped during antidote update.</p>
<p><b>&lt;bundle&gt;</b></p>
<p>Bundle to be installed.</p>
<p><b>[&lt;bundlefile&gt;]</b></p>
<p>Bundle file to write to if not using the default. Defaults to ${ZDOTDIR:-$HOME}/.zsh_plugins.txt or the zstyle setting.</p> <h2>EXAMPLES</h2> <pre>antidote install zsh-users/zsh-history-substring-search</pre> <h2>BUGS</h2>
<p>See GitHub Issues: <i></i> &lt;https://github.com/mattmc3/antidote/issues&gt;</p> <h2>AUTHORS</h2>
<p>•Copyright (c) 2021-2026 Matt McElheny</p>

<p>•antidote contributors: <i></i> &lt;https://github.com/mattmc3/antidote/graphs/contributors&gt;</p> <h2>LICENSE</h2>
<p>MIT</p>
