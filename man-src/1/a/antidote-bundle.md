---
title: "antidote-bundle(1)"
name: "antidote-bundle"
section: "1"
letter: "a"
url: "/docs/linux/man/1-antidote-bundle/"
description: "antidote-bundle – download a bundle and print its source line"
---

<p>antidote-bundle – download a bundle and print its source line</p> <h2>SYNOPSIS</h2>
<pre><code>antidote bundle [&lt;bundles&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p><b>antidote-bundle</b> assembles your Zsh plugins. Bundles can be git repos, or local files or directories. If a plugin is a repo, it will be cloned if necessary. The zsh code necessary to load (source) the plugin is then printed.</p>
 <pre>antidote bundle gituser/gitrepo
antidote bundle $ZSH_CUSTOM/plugins/myplugin
antidote bundle ${ZDOTDIR:-$HOME}/.zlibs/myfile.zsh</pre> <p>Bundles also support annotations. Annotations allow you have finer grained control over your plugins. Annotations are used in the form keyword:value.</p>
<p>kind</p> 
<p>•<b>zsh</b>: A zsh plugin. This is the default kind of bundle.</p>

<p>•<b>fpath</b>: Only add the plugin to your $fpath.</p>

<p>•<b>path</b>: Add the plugin to your $PATH.</p>

<p>•<b>clone</b>: Only clone a plugin, but don’t do anything else with it.</p>

<p>•<b>defer</b>: Defers loading of a plugin using romkatv/zsh-defer.</p>

<p>•<b>autoload</b>: Autoload all the files in the plugin directory as zsh functions.</p> <p>branch</p>
<p>The branch annotation allows you to change the default branch of a plugin’s repo from <b>main</b> to a branch of your choosing.</p>
<p>path</p>
<p>The path annotation allows you to use a subdirectory or file within a plugin’s structure instead of the root plugin (eg: path:plugins/subplugin).</p>
<p>conditional</p>
<p>The conditional annotation allows you to wrap an <b>if</b> statement around a plugin’s load script. Supply the name of a zero argument zsh function to conditional to perform the test (eg: conditional:is-macos).</p>
<p>pre / post</p>
<p>The pre and post annotations allow you to call a function before or after a plugin’s load script. This is helpful when configuring plugins, since the configuration functions will only run for active plugins. Supply the name of a zero argument zsh function to pre or post.</p>
<p>autoload</p>
<p>The autoload annotation allows you to autoload a zsh functions directory in addition to however the plugin was loaded as specified by kind. Supply a relative path to autoload (eg: autoload:functions).</p>
<p>pin</p>
<p>The pin annotation allows you to lock a bundle to a specific commit SHA. A full 40-character SHA is required; a short SHA is an error. A pinned bundle will be cloned at the specified commit and will be skipped during antidote update. This is useful for preventing unwanted upstream changes from affecting your environment. Use branch: for tags or branches.</p>
<p>Lines can also start with a directive. A directive occupies the first word of a line, is not a bundle itself, and affects the lines that follow it.</p>
<p>using:</p>
<p>Lets you write plugins from a monorepo or a local directory as bare names (eg: using:ohmyzsh/ohmyzsh path:plugins). Annotations you put on the directive carry over to those names, and anything a name sets for itself wins. Only one using: is active at a time, so a new one replaces the last.</p>
<p>preset:</p>
<p>Sets annotations that every later use of a bundle falls back on (eg: preset:ohmyzsh/ohmyzsh pin:&lt;sha&gt;). It isn’t a bundle itself, so nothing gets cloned.</p>
 <pre>using:ohmyzsh/ohmyzsh path:plugins
git
magic-enter</pre> <p>With a repo, using: also clones it, and path: becomes the prefix each bare name hangs off. Point it at a local directory instead and the names are resolved under that directory:</p>
 <pre>using:$ZDOTDIR/plugins
myplugin</pre> <p>A repo only gets cloned once, which means pin: and branch: have to agree everywhere you use it. Miss one and antidote tells you the pin or branch is inconsistent. Rather than repeat yourself on every line, set it once:</p>
 <pre>preset:ohmyzsh/ohmyzsh pin:4f8a1c2b9e7d3a6f5c0b8e2d7a9f4c1b6e3d8a52
ohmyzsh/ohmyzsh path:lib
ohmyzsh/ohmyzsh path:plugins/git</pre> <p>You can preset any annotation, not just pin: and branch:. Presets are the last place antidote looks, so anything on the line itself wins, and so does anything picked up from a using:. Watch path: though: on a preset: line it is simply a default path, while on a using: line it is a prefix for bare names.</p>
<p>Presets are matched on the directory a bundle clones into, so it makes no difference how you spell the repo. They reach bare names under a using: too:</p>
 <pre>preset:ohmyzsh/ohmyzsh pin:4f8a1c2b9e7d3a6f5c0b8e2d7a9f4c1b6e3d8a52
using:ohmyzsh/ohmyzsh path:plugins
git
magic-enter</pre> <p>A preset only affects the lines below it. Set one twice for the same bundle and the second replaces the first, but presets for different bundles stack up rather than replacing each other the way using: does.</p>
<p>Bundles can be kept a fixed number of days behind their upstream with the following zstyle:</p>
 <pre>zstyle ':antidote:bundle:*' min-age 7
zstyle ':antidote:bundle:foo/bar' min-age 30
zstyle ':antidote:bundle:foo/baz' min-age 0    # always take the latest commit</pre> <p>The default is unset, which is the same as 0: no delay. Use 0 to opt a single bundle out of a min-age set for every bundle by pattern. With min-age set, cloning and updating stop at the newest commit that has been upstream at least that many days, which gives a bad push time to be noticed and pulled before it reaches your shell. Clones are unshallowed up front so the dated history is available, rather than in the background as antidote normally does, which makes the clone itself slower. Pinned bundles ignore min-age, since a pin already fixes the commit.</p>
<p>A brand new plugin has no commit old enough to satisfy min-age. Rather than refuse to install it, antidote clones the plugin at its latest commit and prints a note saying so. An update in that situation is skipped instead, leaving the bundle where it is. Either way, min-age never blocks you from getting a plugin.</p>
<p>Age is measured by commit date, and commit dates are set by whoever makes the commit, not by the host that receives the push. Anyone able to push a malicious commit can also date it far enough in the past to satisfy any min-age. Treat min-age as a cushion against a mistake or an unnoticed compromise, not as a supply chain guarantee. When you need a guarantee, use pin:, which fixes the commit SHA and makes no claim about dates.</p>
<p>Bundles are cloned shallow, at a single commit, so the first run is fast, then deepened by a background fetch. Nothing waits on that fetch. To hold a bundle at its shallow clone and skip it:</p>
 <pre>zstyle ':antidote:bundle:*' shallow yes                       # every bundle
zstyle ':antidote:bundle:foo/bar' shallow yes                 # just one</pre> <p>The default is no. Pinned bundles are always left shallow, since a pin already fixes the commit. Loading, updating, pinning, and restoring a snapshot all work on a shallow bundle, and so does the commit list in the antidote update report. antidote update deepens any bundle it finds shallow unless that bundle is held shallow here, since the background fetch is best effort. Setting min-age on a bundle overrides holding it shallow: finding a commit old enough means searching history, which needs the full clone.</p>
<p>Cloned repo directory naming can be controlled with the following zstyle:</p>
 <pre>zstyle ':antidote:bundle' path-style full     # github.com/owner/repo (default)
zstyle ':antidote:bundle' path-style short    # owner/repo
zstyle ':antidote:bundle' path-style escaped  # https-COLON--SLASH--SLASH-github.com-SLASH-owner-SLASH-repo</pre> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show the help documentation.</p>
<p><b>&lt;bundles&gt;...</b></p>
<p>Zsh plugin bundles.</p> <h2>EXAMPLES</h2>
<p>Using the <b>kind:</b> annotation:</p>
 <pre># a regular plugin (kind:zsh is implied, so it's unnecessary)
antidote bundle zsh-users/zsh-history-substring-search kind:zsh</pre>  <pre># add prompt plugins to $fpath
antidote bundle sindresorhus/pure kind:fpath</pre>  <pre># add utility plugins to $PATH
antidote bundle romkatv/zsh-bench kind:path</pre>  <pre># clone a repo for use in other ways
antidote bundle mbadolato/iTerm2-Color-Schemes kind:clone</pre>  <pre># autoload a functions directory
antidote bundle sorin-ionescu/prezto path:modules/utility/functions kind:autoload</pre>  <pre># defer a plugin to speed up load times
antidote bundle olets/zsh-abbr kind:defer</pre> <p>Using the <b>branch:</b> annotation:</p>
 <pre># don't use the main branch, use develop instead
antidote bundle zsh-users/zsh-autosuggestions branch:develop</pre> <p>Using the <b>path:</b> annotation:</p>
 <pre># load oh-my-zsh
antidote bundle ohmyzsh/ohmyzsh path:lib
antidote bundle ohmyzsh/ohmyzsh path:plugins/git</pre> <p>Using the <b>pin:</b> annotation:</p>
 <pre># pin a plugin to a specific commit SHA
antidote bundle zsh-users/zsh-autosuggestions pin:4f8a1c2b9e7d3a6f5c0b8e2d7a9f4c1b6e3d8a52</pre>  <pre># pin a plugin to a specific commit SHA
antidote bundle zsh-users/zsh-syntax-highlighting pin:4f8a1c2b9e7d3a6f5c0b8e2d7a9f4c1b6e3d8a52</pre> <p>Using the <b>conditional:</b> annotation:</p>
 <pre># define a conditional function prior to loading antidote
function is_macos {
  [[ $OSTYPE == darwin* ]] || return 1
}
# conditionally load a plugin using the function you made
antidote bundle ohmyzsh/ohmyzsh path:plugins/macos conditional:is_macos</pre> <h2>BUGS</h2>
<p>See GitHub Issues: <i></i> &lt;https://github.com/mattmc3/antidote/issues&gt;</p> <h2>AUTHORS</h2>
<p>•Copyright (c) 2021-2026 Matt McElheny</p>

<p>•antidote contributors: <i></i> &lt;https://github.com/mattmc3/antidote/graphs/contributors&gt;</p> <h2>LICENSE</h2>
<p>MIT</p>
