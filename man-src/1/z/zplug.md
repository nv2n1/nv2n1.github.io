---
title: "zplug(1)"
name: "zplug"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zplug/"
description: "zplug – A next-generation plugin manager for zsh"
---

<p>zplug – A next-generation plugin manager for zsh</p> <h2>SYNOPSIS</h2>
<pre><code>zplug ["username/reponame"[, tag:"value"[,...]]]
    [&lt;command&gt; [&lt;options&gt;] [&lt;package&gt;]]
The word ´package´ refers to the string in the format: "username/reponame".</code></pre><h2>DESCRIPTION</h2>
<p>zplug is a super-fast next-generation plugin manager for zsh. zplug can manage everything including: zsh plugins, UNIX commands, Gist files, GitHub Releases, local plugins and so on. Unlike antigen, zplug requires no ZSH plugin file (*.plugin.zsh). It’s such a fantabulous piece of software.</p>

<p>•Can manage everything</p>
<p>•Zsh plugins/UNIX commands on GitHub, Gitlab and Bitbucket</p>

<p>•Gist file (gist.github.com)</p>

<p>•Third-party sources e.g., oh-my-zsh and prezto plugins/themes</p>

<p>•Binary artifacts on GitHub Releases</p>

<p>•Local plugins</p>

<p>•etc. (you can add your own sources!)</p> 
<p>•Super-fast parallel installation/update</p>

<p>•Support for lazy-loading</p>

<p>•Branch/tag/commit support</p>

<p>•Post-update, post-load hooks</p>

<p>•Dependencies between packages</p>

<p>•Unlike antigen, no ZSH plugin file (*.plugin.zsh) required</p>

<p>•Interactive interface (fzf, peco, zaw, and so on)</p>

<p>•Cache mechanism for reducing the startup time</p> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<p>Print the synopsis and a list of all available commands.</p>
<p><b>--version</b></p>
<p>Print zplug’s version.</p>
<p><b>--log</b></p>
<p>Show the error log.</p> <h2>COMMANDS</h2>
<p><b>check</b> [--verbose] [<i>package</i>]</p>
<p>Check whether there is at least one item that’s not installed. If <i>package</i> (username/reponame) is given, check if <i>package</i> is installed. If the --verbose option is given, print extra debugging information.</p>
<p><b>clean</b> [--force] [--select] [<i>package</i>]</p>
<p>Remove unused packages that are in $ZPLUG_HOME/repos after showing a yes/no prompt. If <i>package</i> is given, uninstall that particular <i>package</i>. If --force option is given, suppress the prompt and uninstall <i>package</i>. If the --select option is given, by using the filter specified in $ZPLUG_FILTER, interactively select the <i>package</i> you want to uninstall.</p>
<p><b>clear</b></p>
<p>Remove the cache file.</p>
<p><b>install</b> [<i>package</i>]</p>
<p>Install <i>package</i>.</p>
<p><b>list</b> [--verbose] [--select] [<i>package</i>]</p>
<p>List installed packages. --select do the same as what’s described above.</p>
<p><b>load</b> [--verbose]</p>
<p>Load packages. All packages registered with <i>as:plugin</i> are sourced into the current zsh process, and its parent directory is added to $fpath. In addition, all packages with <i>as:command</i> are linked to $ZPLUG_HOME/bin and the bin directory is added to $PATH. --verbose does the same as what’s described above.</p>
<p><b>info</b> &lt;package&gt;</p>
<p>Show the information such as source URL and tag values of the <i>package</i>.</p>
<p><b>status</b> [--select]</p>
<p>Fetch the newest version of the installed packages by zplug. --select does the same as what’s described above.</p>
<p><b>update</b> [--select] [--force] [<i>package</i>]</p>
<p>Update <i>package</i>. If no package is given, updates all registered packages. --select does the same as what’s described above.</p> <h2>TAGS</h2>
<p>Values <i>truthy</i> and <i>falsy</i> mean any of &quot;true, yes, on, 1&quot; and &quot;false, no, off, 0&quot;, respectively.</p>
<p><b>Table 1. zplug list of available tags</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Tag</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Value (default)</b></td> <td style="vertical-align: top;"><b>Example</b></td> </tr> <tr> <td style="vertical-align: top;"><b>as</b></td> <td style="vertical-align: top;">Whether to register the package as commands or as plugins</td> <td style="vertical-align: top;">plugin,command,theme (plugin)</td> <td style="vertical-align: top;">as:command</td> </tr> <tr> <td style="vertical-align: top;"><b>use</b></td> <td style="vertical-align: top;">Specify the pattern of the files to source (for plugin) or the relative path from the package root of the file to add to $PATH (for command) / Useful, for example, with from:gh-r you can specify use:&quot;*darwin*{amd,386}*&quot; and so on. If you want to use extended glob, see later section for setting the zstyle.</td> <td style="vertical-align: top;"><b>glob</b> (use:&quot;*.zsh&quot;)</td> <td style="vertical-align: top;">use:bin,use:&quot;*.sh&quot;, use:&quot;*darwin*&quot;</td> </tr> <tr> <td style="vertical-align: top;"><b>from</b></td> <td style="vertical-align: top;">Specify the service from which you install</td> <td style="vertical-align: top;">github,gitlab,bitbucket,gh-r,gist, oh-my-zsh,prezto,local (github)</td> <td style="vertical-align: top;">from:gh-r</td> </tr> <tr> <td style="vertical-align: top;"><b>at</b></td> <td style="vertical-align: top;">Branch, tag, or commit to use</td> <td style="vertical-align: top;"><b>revision</b> (master)</td> <td style="vertical-align: top;">at:v1.5.6</td> </tr> <tr> <td style="vertical-align: top;"><b>rename-to</b></td> <td style="vertical-align: top;">Specify the filename you want to rename to (only valid with as:command)</td> <td style="vertical-align: top;"><b>filename</b> (-)</td> <td style="vertical-align: top;">rename-to:fzf</td> </tr> <tr> <td style="vertical-align: top;"><b>dir</b></td> <td style="vertical-align: top;">Installation directory which is managed by zplug</td> <td style="vertical-align: top;"><b>READ ONLY</b></td> <td style="vertical-align: top;">dir:/path/to/user/repo</td> </tr> <tr> <td style="vertical-align: top;"><b>if</b></td> <td style="vertical-align: top;">The conditions under which to install and/or use the package</td> <td style="vertical-align: top;"><b>commands</b> (-)</td> <td style="vertical-align: top;">if:&quot;[ -d ~/.zsh ]&quot;</td> </tr> <tr> <td style="vertical-align: top;"><b>hook-build</b></td> <td style="vertical-align: top;">Commands to run after installation/update</td> <td style="vertical-align: top;"><b>commands</b> (-)</td> <td style="vertical-align: top;">hook-build:&quot;make install&quot;</td> </tr> <tr> <td style="vertical-align: top;"><b>hook-load</b></td> <td style="vertical-align: top;">Commands to run after loading</td> <td style="vertical-align: top;"><b>commands</b> (-)</td> <td style="vertical-align: top;">hook-load:&quot;echo ´Boo!´&quot;</td> </tr> <tr> <td style="vertical-align: top;"><b>frozen</b></td> <td style="vertical-align: top;">Do not update unless explicitly specified</td> <td style="vertical-align: top;">truthy,falsy (no)</td> <td style="vertical-align: top;">frozen:true</td> </tr> <tr> <td style="vertical-align: top;"><b>on</b></td> <td style="vertical-align: top;">Dependencies</td> <td style="vertical-align: top;"><b>package</b> (-)</td> <td style="vertical-align: top;">on:user/repo</td> </tr> <tr> <td style="vertical-align: top;"><b>lazy</b></td> <td style="vertical-align: top;">Lazy-load</td> <td style="vertical-align: top;"><b>truthy,falsy</b> (no)</td> <td style="vertical-align: top;">lazy:true</td> </tr> <tr> <td style="vertical-align: top;"><b>depth</b></td> <td style="vertical-align: top;">The number of commits to include in the cloned repository. 0 means the whole history.</td> <td style="vertical-align: top;">Any non-negative integer</td> <td style="vertical-align: top;">depth:10</td> </tr> <tr> <td style="vertical-align: top;"></td> <td style="vertical-align: top;"><b>defer</b></td> <td style="vertical-align: top;">Defers the loading of a package. If the value is 2 or above, zplug will source the plugin after compinit (see also #26)</td> <td style="vertical-align: top;">0..3 (0)</td> </tr> <tr> <td style="vertical-align: top;">defer:2</td> <td style="vertical-align: top;"><b>ignore</b></td> <td style="vertical-align: top;">Similar to use, but specify exception pattern of files that you don’t want to load (see also #56)</td> <td style="vertical-align: top;"><b>glob</b> (-)</td> </tr>
</table>

<p>You can register packages for zplug from the command line. If you use zplug on the command line, you can take advantage of the command line completions. When using this method, zplug writes out the package settings to $ZPLUG_LOADFILE. If you launch a new zsh process, zplug load command will automatically use this file. Note that you can also use $ZPLUG_LOADFILE to isolate your zplug package listing from your .zshrc.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>Various zplug commands use the following environment variables:</p>
<p><i>ZPLUG_HOME</i></p>
<p>Defaults to ~/.zplug. zplug will store/load plugins in this directory. The directory structure is below.</p>
 <pre>$ZPLUG_HOME
|-- bin
|   `-- some_command -&gt; ../repos/username_A/reponame1/some_command
`-- repos
    |-- username_A
    |   |-- reponame1
    |   |   |-- README.md
    |   |   `-- some_command
    |   `-- reponame2
    |       |-- README.md
    |       `-- some_plugin.zsh
    `-- username_B
        `-- reponame1</pre> <p>If you specify <i>as:command</i> when registering the package, zplug will recognize the plugin as a command and create a symbolic link of the same name (if you want to rename it, use rename-to) in $ZPLUG_HOME/bin. Because zplug adds $ZPLUG_HOME/bin to the $PATH, you can run that command from anywhere just like any other commands.</p>
<p><i>ZPLUG_THREADS</i></p>
<p>The maximum number of threads zplug should use when installing/updating. The default value is 16.</p>
<p><i>ZPLUG_PROTOCOL</i></p>
<p>Defaults to HTTPS. Valid options for $ZPLUG_PROTOCOL are HTTPS or SSH. Unless you have a specific reason, you should use the HTTPS protocol. For more information, see also Which remote URL should I use? - GitHub Help</p>
<p><i>ZPLUG_FILTER</i></p>
<p>Defaults to fzf-tmux:fzf:peco:percol:zaw. When --select option is specified in a subcommand, starting from the first element of the colon-separated list, whatever filter found will be used by zplug as the interactive filter. The ZPLUG_FILTER also accepts arguments (e.g. fzf-tmux -d &quot;10%&quot;:/path/to/peco:my peco).</p>
<p><i>ZPLUG_LOADFILE</i></p>
<p>Defaults to $ZPLUG_HOME/packages.zsh. This file is used to add packages from zplug on the command-line. This is a useful feature when you want to isolate your zplug configurations from your .zshrc. Note that you don’t need to add packages from the command line to use this feature: you can manually edit this file, and it’ll work just fine!</p>
<p><i>ZPLUG_USE_CACHE</i></p>
<p>Defaults to true. If this variable is true, zplug uses a cache file to speed up the loading process. The cache file is located at $ZPLUG_CACHE_DIR ($ZPLUG_HOME/.cache by default). If you want to clear the cache, please run zplug clear or do the following:</p>
 <pre>$ ZPLUG_USE_CACHE=false zplug load</pre> <p><i>ZPLUG_CACHE_DIR</i></p>
<p>Defaults to $ZPLUG_HOME/.cache. Specifies where to save the cache. For example, you can set this to $HOME/.cache/zplug to follow XDG Base Directory Specification</p>
<p><i>ZPLUG_REPOS</i></p>
<p>Defaults to $ZPLUG_HOME/repos. You can change where the repositories are cloned in case you want to manage them separately.</p>
<p><i>ZPLUG_SUDO_PASSWORD</i></p>
<p>Defaults to ´´. You can set sudo password for zplug’s hook-build tag. However, this variable shoud not be managed in dotfiles and so on.</p>
 <pre># your .zshrc
source ~/.zshrc_secret
zplug &quot;some/command&quot;, hook-build:&quot;make &amp;&amp; sudo make install&quot;</pre> <h2>USING ZSTYLE</h2>
<p>You can use zstyle to change the default values for each tag. The format is: zstyle &quot;:zplug:tag&quot; tag_name new_default_value. For example, if you have a lot of commands and not so many plugins, (i.e. if you find yourself specifying as:command often), you can do: zstyle &quot;:zplug:tag&quot; as command.</p>
<p>You can also specify what options to enable in sub shells. Sub shells are used when expanding glob expressions. If you want to use the <i>extended_glob</i> for example, you can do: zstyle &quot;:zplug:config:setopt&quot; only_subshell extended_glob. If you set :zplug:config:setopt same_curshell to a truthy value (i.e. true, 1, yes), zplug will enable the options enabled at the point of sourcing zplug (i.e. at the point of source $ZPLUG_HOME/init.zsh).</p> <h2>EXTERNAL COMMANDS</h2>
<p>zplug, like <i><a href="/docs/linux/man/1-git/">git</a>(1)</i>, supports external commands. These are executable scripts that reside somewhere in the PATH, named zplug-cmdname, which can be invoked with zplug cmdname. This allows you to create your own commands without modifying zplug’s internals. Instructions for creating your own commands can be found in the docs: https://github.com/zplug/zplug/blob/master/doc/zplug/External-Commands.md Check out the sample zplug-env external command for an example.</p> <h2>CONFIGURATION</h2>
<p>Add a zplug section to your .zshrc (or $ZPLUG_LOADFILE):</p>

<p>1.Register packages with the zplug command (zplug &quot;username/reponame&quot;)</p>

<p>2. zplug load to source the plugins and add its commands to your $PATH</p>
 <pre>source ~/.zplug/zplug
# Make sure you use double quotes
zplug &quot;zsh-users/zsh-history-substring-search&quot;
# Can manage a plugin as a command
# And accept glob patterns (e.g., brace, wildcard, ...)
zplug &quot;Jxck/dotfiles&quot;, as:command, use:&quot;bin/{histuniq,color}&quot;
# Can manage everything e.g., other person´s zshrc
zplug &quot;tcnksm/docker-alias&quot;, use:zshrc
# Prohibit updates to a plugin by using the &quot;frozen:&quot; tag
zplug &quot;k4rthik/git-cal&quot;, as:command, frozen:1
# Grab binaries from GitHub Releases
# and rename using the &quot;rename-to:&quot; tag
zplug &quot;junegunn/fzf-bin&quot;, \
    as:command, \
    from:gh-r, \
    rename-to:fzf, \
    use:&quot;*darwin*amd64*&quot;
# Support oh-my-zsh plugins and the like
zplug &quot;plugins/git&quot;,   from:oh-my-zsh, if:&quot;(( $+commands[git] ))&quot;
zplug &quot;themes/duellj&quot;, from:oh-my-zsh, as:theme
zplug &quot;lib/clipboard&quot;, from:oh-my-zsh, if:&quot;[[ $OSTYPE == *darwin* ]]&quot;
# Also supports prezto plugins
zplug &quot;modules/osx&quot;, from:prezto, if:&quot;[[ $OSTYPE == *darwin* ]]&quot;
zplug &quot;modules/prompt&quot;, from:prezto
# Set zstyle before zplug load
zstyle ´:prezto:module:prompt´ theme ´sorin´
# Run a command after a plugin is installed/updated
zplug &quot;tj/n&quot;, hook-build:&quot;make install&quot;
# Support checking out a specific branch/tag/commit of a plugin
zplug &quot;b4b4r07/enhancd&quot;, at:v1
zplug &quot;mollifier/anyframe&quot;, commit:4c23cb60
# Install if &quot;if:&quot; tag returns true
zplug &quot;hchbaw/opp.zsh&quot;, if:&quot;(( ${ZSH_VERSION%%.*} &lt; 5 ))&quot;
# Can manage gist file just like other plugins
zplug &quot;b4b4r07/79ee61f7c140c63d2786&quot;, \
    as:command, \
    from:gist, \
    use:get_last_pane_path.sh
# Support bitbucket
zplug &quot;b4b4r07/hello_bitbucket&quot;, \
    as:command, \
    from:bitbucket, \
    hook-build:&quot;chmod 755 *.sh&quot;, \
    use:&quot;*.sh&quot;
# Support Gitlab
zplug &quot;willemmali-sh/chegit&quot;, \
    as:command, \
    from:gitlab
# Group dependencies, emoji-cli depends on jq in this example
zplug &quot;stedolan/jq&quot;, \
    as:command, \
    from:gh-r \
    rename-to:jq, \
    on:&quot;b4b4r07/emoji-cli&quot;
# Defers the loading of a package
# e.g., zsh-syntax-highlighting must be loaded
# after executing compinit command and sourcing other plugins
zplug &quot;zsh-users/zsh-syntax-highlighting&quot;, defer:3
# Can manage local plugins
zplug &quot;~/.zsh&quot;, from:local
# Load theme file
zplug ´dracula/zsh´, as:theme
# Install plugins if there are plugins that have not been installed
if ! zplug check --verbose; then
    printf &quot;Install? [y/N]: &quot;
    if read -q; then
        echo; zplug install
    fi
fi
# Then, source plugins and add commands to $PATH
zplug load --verbose</pre> <p>Finally, use zplug install to install your plugins and reload .zshrc.</p> <h2>FURTHER DOCUMENTATION</h2>
<p>See the references in official wiki page to get started using zplug. The wiki may perhaps be overwhelming for first-time users.</p> <h2>AUTHORS</h2>
<p>zplug was originally written by Masaki Ishiyama (a.k.a @b4b4r07). Many people have contributed to it.</p> <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Masaki Ishiyama</p>
<p>MIT License</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the zplug issues</p>
