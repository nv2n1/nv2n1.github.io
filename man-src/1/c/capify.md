---
title: "capify(1)"
name: "capify"
section: "1"
letter: "c"
url: "/docs/linux/man/1-capify/"
description: "cap – tool to perform capistrano tasks"
---

<p>cap – tool to perform capistrano tasks</p> <h2>SYNOPSIS</h2>
<pre><code>cap &lt;command&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>cap — cap is an utility to invoke capistrano tasks. Capistrano is a utility and framework for executing commands in parallel on multiple remote machines, via SSH. It uses a simple DSL (borrowed in part from Rake, http://rake.rubyforge.org/) that allows you to define _tasks_, which may be applied to machines in certain roles. It also supports tunneling connections via some gateway machine to allow operations to be performed behind VPN's and firewalls.</p>
<p>Capistrano was originally designed to simplify and automate deployment of web applications to distributed environments, and originally came bundled with a set of tasks designed for deploying Rails applications. The deployment tasks are now (as of Capistrano 2.0) opt-in and require clients to explicitly put &quot;load 'deploy'&quot; in their recipes.</p>
<p>Capistrano is a self-documenting program by giving you an extensive help listing for each command. If you think that this manual page is outdated, simply running</p>
<dl> 
<dt>cap -h</dt> 

</dl> <h2>ASSUMPTIONS</h2>
<p>Capistrano is &quot;opinionated software&quot;, which means it has very firm ideas about how things ought to be done, and tries to force those ideas on you. Some of the assumptions behind these opinions are:</p>
<p> <br/> * You are using SSH to access the remote servers. <br/> * You either have the same password to all target machines, or you have public keys in place to allow passwordless access to them.</p>
<p>Do not expect these assumptions to change.</p> <h2>OPTIONS</h2>
<p>Capistrano is extensible configurable, and it has the following configuration options:</p>
<dl> 
<dt><b>-e</b> <b>--explain TAKS</b> </dt> 
<dd>Displays help (if available) for the task.</dd> 
<dt><b>-F</b> <b>--default-config</b> </dt> 
<dd>Always use default config, even with -f.</dd> 
<dt><b>-f</b> <b>--file FILE</b> </dt> 
<dd>A recipe file to load. May be given more than once.</dd> 
<dt><b>-H</b> <b>--long-help</b> </dt> 
<dd>Explain these options.</dd> 
<dt><b>-h</b> <b>--help</b> </dt> 
<dd>Display this help message.</dd> 
<dt><b>-p</b> <b>--password</b> </dt> 
<dd>Immediately prompt for the password.</dd> 
<dt><b>-q</b> <b>--quiet</b> </dt> 
<dd>Make the output as quiet as possible.</dd> 
<dt><b>-S</b> <b>--set-before NAME=VALUE</b> </dt> 
<dd>Set a variable before the recipes are loaded.</dd> 
<dt><b>-s</b> <b>--set NAME=VALUE</b> </dt> 
<dd>Set a variable after the recipes are loaded.</dd> 
<dt><b>-T</b> <b>--taks</b> </dt> 
<dd>List all tasks in the loaded recipe files.</dd> 
<dt><b>-V</b> <b>--version</b> </dt> 
<dd>Display the Capistrano version, and exit.</dd> 
<dt><b>-v</b> <b>--verbose</b> </dt> 
<dd>Be more verbose. May be given more than once.</dd> 
<dt><b>-X</b> <b>--skip-system-config</b> </dt> 
<dd>Don't load the system config file (capistrano.conf)</dd> 
<dt><b>-x</b> <b>--skip-user-config</b> </dt> 
<dd>Don't load the user config file (.caprc)</dd>
</dl> <h2>SEE ALSO</h2>
<p>capify (1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Leandro Nunes dos Santos leandronunes@colivre.coop.br for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
