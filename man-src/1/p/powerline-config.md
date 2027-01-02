---
title: "powerline-config(1)"
name: "powerline-config"
section: "1"
letter: "p"
url: "/docs/linux/man/1-powerline-config/"
description: "powerline-config – Script used to obtain powerline configuration."
---

<p>powerline-config – Script used to obtain powerline configuration.</p> <h2>SYNOPSIS</h2>
<pre><code>powerline-config [-pPATH]… tmux ACTION ( [-s |n )]
powerline-config [-pPATH]… shell ACTION [COMPONENT] [-sSHELL]</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>-p</b>, <b>--config-path</b> <i>PATH</i></dt> 
<dd>Path to configuration directory. If it is present then configuration files will only be sought in the provided path. May be provided multiple times to search in a list of directories.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help and exit.</dd>
</dl><h3>Arguments specific to tmux subcommand</h3> <dl> 
<dt><b><i>ACTION</i></b></dt> 
<dd>If action is <b>source</b> then version-specific tmux configuration files are sourced, if it is <b>setenv</b> then special (prefixed with <b>_POWERLINE</b>) tmux global environment variables are filled with data from powerline configuration. Action <b>setup</b> is just doing <b>setenv</b> then <b>source</b>.</dd> 
<dt><b>-s</b>, <b>--source</b></dt> 
<dd>When using <b>setup</b>: always use configuration file sourcing. By default this is determined automatically based on tmux version: this is the default for tmux 1.8 and below.</dd> 
<dt><b>-n</b>, <b>--no-source</b></dt> 
<dd>When using <b>setup</b>: in place of sourcing directly execute configuration files. That is, read each needed powerline-specific configuration file, substitute <b>$_POWERLINE_…</b> variables with appropriate values and run <b>tmux config line</b>. This is the default behaviour for tmux 1.9 and above.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help and exit.</dd>
</dl><h3>Arguments specific to shell subcommand</h3> <dl> 
<dt><b><i>ACTION</i></b></dt> 
<dd>If action is <b>command</b> then preferred powerline command is output, if it is <b>uses</b> then powerline-config script will exit with 1 if specified component is disabled and 0 otherwise.</dd> 
<dt><b><i>COMPONENT</i></b></dt> 
<dd>Only applicable for <b>uses</b> subcommand: makes <b>powerline-config</b> exit with 0 if specific component is enabled and with 1 otherwise. <b>tmux</b> component stands for tmux bindings (e.g. those that notify tmux about current directory changes), <b>prompt</b> component stands for shell prompt.</dd> 
<dt><b>-s</b>, <b>--shell</b> <i>SHELL</i></dt> 
<dd>Shell for which query is run</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help and exit.</dd>
</dl><h2>AUTHOR</h2>
<p>Written by Kim Silkebækken, Nikolay Pavlov, Kovid Goyal and contributors. The glyphs in the font patcher are created by Fabrizio Schiavi.</p> <h2>REPORTING BUGS</h2>
<p>Report powerline-config bugs to &lt;https://github.com/powerline/powerline/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b>powerline(1)</b></p>
