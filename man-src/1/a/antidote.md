---
title: "antidote(1)"
name: "antidote"
section: "1"
letter: "a"
url: "/docs/linux/man/1-antidote/"
description: "antidote – the cure to slow zsh plugin management"
---

<p>antidote – the cure to slow zsh plugin management</p> <h2>SYNOPSIS</h2>
<pre><code>antidote [-v | --version] [-h | --help] [--diagnostics] &lt;command&gt; [&lt;args&gt; ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>antidote</b> is a Zsh plugin manager made from the ground up thinking about performance.</p>
<p>It is fast because it can do things concurrently, and generates an ultra-fast static plugin file that you can easily load from your Zsh config.</p>
<p>It is written natively in Zsh, is well tested, and picks up where Antigen and Antibody left off.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show context-sensitive help for antidote.</p>
<p><b>-v, --version</b></p>
<p>Show currently installed antidote version.</p>
<p><b>--diagnostics</b></p>
<p>Show antidote and system diagnostics.</p> <h2>COMMANDS</h2>
<p><b>help</b></p>
<p>Show documentation</p>
<p><b>load</b></p>
<p>Statically source all bundles from the plugins file</p>
<p><b>bundle</b></p>
<p>Clone bundle(s) and generate the static load script</p>
<p><b>install</b></p>
<p>Clone a new bundle and add it to your plugins file</p>
<p><b>update</b></p>
<p>Update antidote and its cloned bundles</p>
<p><b>purge</b></p>
<p>Remove a cloned bundle</p>
<p><b>home</b></p>
<p>Print where antidote is cloning bundles</p>
<p><b>list</b></p>
<p>List cloned bundles</p>
<p><b>path</b></p>
<p>Print the path of a cloned bundle</p>
<p><b>snapshot</b></p>
<p>Save, restore, or list bundle snapshots</p>
<p><b>init</b></p>
<p>Initialize the shell for dynamic bundles</p> <h2>EXAMPLES</h2> <h3>A Simple Config</h3>
<p>Create a .zsh_plugins.txt file with a list of the plugins you want:</p>
 <pre># ${ZDOTDIR:-$HOME}/.zsh_plugins.txt
zsh-users/zsh-syntax-highlighting
zsh-users/zsh-history-substring-search
zsh-users/zsh-autosuggestions</pre> <p>Now, simply load your newly created static plugins file in your .zshrc.</p>
 <pre># ${ZDOTDIR:-$HOME}/.zshrc
source /path/to/antidote/antidote.zsh
antidote load</pre> <h3>A More Advanced Config</h3>
<p>Your .zsh_plugins.txt file supports annotations. Annotations tell antidote how to do things like load plugins from alternate paths. This lets you use plugins from popular frameworks like Oh-My-Zsh:</p>
 <pre># ${ZDOTDIR:-$HOME}/.zsh_plugins.txt
ohmyzsh/ohmyzsh path:lib
ohmyzsh/ohmyzsh path:plugins/git
ohmyzsh/ohmyzsh path:plugins/magic-enter
etc...</pre> <h3>Dynamic Bundling</h3>
<p>Users familiar with legacy plugin managers like Antigen might prefer to use dynamic bundling. With dynamic bundling you avoid having separate plugin files. To use dynamic bundling, we need to change how <b>antidote bundle</b> handles your plugins. We do this by sourcing the output from <b>antidote init</b>.</p>
<p>Each <b>antidote bundle</b> line caches its generated load script in a file under <b>antidote home</b>, so after the first run new shells load the cache instead of regenerating. Set zstyle ':antidote:dynamic' zcompile 'yes' to zcompile those cache files. The cache refreshes automatically when antidote or your config changes, when ':antidote:*' zstyles change, or after <b>antidote purge</b> or <b>antidote update</b>.</p>
<p>An example config might look like this:</p>
 <pre>source /path/to/antidote/antidote.zsh
source &lt;(antidote init)
antidote bundle zsh-users/zsh-autosuggestions
antidote bundle ohmyzsh/ohmyzsh path:lib
antidote bundle ohmyzsh/ohmyzsh path:plugins/git</pre> <p>Instead of calling <b>antidote bundle</b> over and over, you might prefer to load bundles with a HEREDOC.</p>
 <pre>source /path/to/antidote/antidote.zsh
source &lt;(antidote init)
antidote bundle &lt;&lt;EOBUNDLES
    zsh-users/zsh-syntax-highlighting         # regular plugins
    ohmyzsh/ohmyzsh path:lib                  # directories
    ohmyzsh/ohmyzsh path:plugins/magic-enter  # frameworks
    https://github.com/zsh-users/zsh-history-substring-search  # URLs
EOBUNDLES</pre> <h3>Installation</h3>
<p>To install antidote you can clone it with git:</p>
 <pre>git clone --depth=1 https://github.com/mattmc3/antidote.git ${ZDOTDIR:-$HOME}/.antidote</pre> <p>Then, simply add the following snippet to your .zshrc:</p>
 <pre>source ${ZDOTDIR:-$HOME}/.antidote/antidote.zsh
antidote load</pre> <h2>CUSTOMIZATION</h2>
<p>The location where antidote clones repositories can be customized by setting $ANTIDOTE_HOME:</p>
 <pre>ANTIDOTE_HOME=/path/to/my/repos</pre> <p>The bundle directory naming style in ANTIDOTE_HOME can be controlled with the following zstyle:</p>
 <pre>zstyle ':antidote:bundle' path-style full     # github.com/owner/repo (default)
zstyle ':antidote:bundle' path-style short    # owner/repo
zstyle ':antidote:bundle' path-style escaped  # https-COLON--SLASH--SLASH-github.com-SLASH-owner-SLASH-repo</pre> <p>Bundles are cloned shallow so the first run is fast, then deepened by a background fetch that nothing waits on. To hold a bundle at its shallow clone and skip that fetch:</p>
 <pre>zstyle ':antidote:bundle:*' shallow yes                       # every bundle
zstyle ':antidote:bundle:foo/bar' shallow yes                 # just one</pre> <p>The default is no. Setting min-age on a bundle overrides it, since searching history for a commit old enough needs the full clone. See <b>antidote-bundle</b>(1).</p>
<p>The default bundle file is ${ZDOTDIR:-$HOME}/.zsh_plugins.txt. This can be overridden with the following zstyle:</p>
 <pre>zstyle ':antidote:bundle' file /path/to/my/bundle_file.txt</pre> <p>The default static file is ${ZDOTDIR:-$HOME}/.zsh_plugins.zsh. This can be overridden with the following zstyle:</p>
 <pre>zstyle ':antidote:static' file /path/to/my/static_file.zsh</pre> <p>The default options used by romkatv/zsh-defer can be changed with the following zstyle:</p>
 <pre>zstyle ':antidote:bundle:*' defer-options '-a'
zstyle ':antidote:bundle:foo/bar' defer-options '-p'</pre> <p>Bundles can be held back from freshly pushed commits with the following zstyle, which takes a number of days:</p>
 <pre>zstyle ':antidote:bundle:*' min-age 7
zstyle ':antidote:bundle:zsh-users/zsh-autosuggestions' min-age 30</pre> <p>It defaults to unset, and holding bundles back costs a full-history clone. A plugin with no commit that old is still installed at its latest commit, so min-age never blocks a new plugin. Since commit dates are set by whoever writes the commit, min-age is a cushion rather than a guarantee. See <b>antidote-bundle</b> for the details, and use pin: when you need a commit fixed for certain.</p>
<p>Bundles can be Zsh compiled with the following zstyle:</p>
 <pre>zstyle ':antidote:bundle:*' zcompile 'yes'</pre> <p>Or, if you only want to zcompile specific bundles, you can set those individually:</p>
 <pre>zstyle ':antidote:bundle:*' zcompile 'yes'
zstyle ':antidote:bundle:zsh-users/zsh-syntax-highlighting' zcompile 'no'</pre> <p>The static file can be Zsh compiled with the following zstyle:</p>
 <pre>zstyle ':antidote:static' zcompile 'yes'</pre> <p>Or, to Zsh compile everything, static file and all bundles:</p>
 <pre>zstyle ':antidote:*' zcompile 'yes'</pre> <p>By default, antidote appends to the end of your $fpath. This is highly recommended, however if you really want to change that behavior, there’s a zstyle for that:</p>
 <pre>zstyle ':antidote:fpath' rule 'prepend'</pre> <p>By default, antidote uses romkatv/zsh-defer for deferred plugins. If there’s a fork you’d prefer to use, you can specify that with this zstyle:</p>
 <pre>zstyle ':antidote:defer' bundle 'getantidote/zsh-defer'</pre> <h2>CONTROLLING OUTPUT</h2>
<p>Output in antidote can be customized as well.</p>
<p>Colorization of certain output is supported in antidote. A terminal is taken as color capable when terminfo says it has at least 8 colors, when <b>COLORTERM</b> says truecolor or 24bit, or when <b>TERM</b> names a color or rxvt terminal. Output also has to be going to a terminal rather than a pipe or a file.</p>
<p>To override that detection, use the usual variables, most explicit first:</p>
<p><b>NO_COLOR</b></p>
<p>Set 'NO_COLOR=1' to disable color in output.</p>
<p><b>FORCE_COLOR</b></p>
<p>Set 'FORCE_COLOR=1' to force color, or '0' to disable it.</p>
<p><b>CLICOLOR_FORCE</b></p>
<p>Set 'CLICOLOR_FORCE=1' to force color even when output is not a terminal.</p>
<p><b>CLICOLOR</b></p>
<p>Set 'CLICOLOR=0' to opt out of color. A force variable still wins over it.</p>
<p>Additionally, JSON Lines (JSONL) output is supported for certain commands such as 'antidote list'. If you need JSONL support, look for this flag: <b>-j, --jsonl</b>:: Output in JSONL.</p> <h2>SEE ALSO</h2>
<p>For more information, visit <i></i> &lt;https://antidote.sh&gt;</p> <h2>BUGS</h2>
<p>See GitHub Issues: <i></i> &lt;https://github.com/mattmc3/antidote/issues&gt;</p> <h2>AUTHORS</h2>
<p>•Copyright (c) 2021-2026 Matt McElheny</p>

<p>•antidote contributors: <i></i> &lt;https://github.com/mattmc3/antidote/graphs/contributors&gt;</p> <h2>LICENSE</h2>
<p>MIT</p>
