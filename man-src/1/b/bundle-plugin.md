---
title: "bundle-plugin(1)"
name: "bundle-plugin"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-plugin/"
description: "bundle-plugin – Manage Bundler plugins"
---

<p><b>bundle-plugin</b> - Manage Bundler plugins</p> <h2>SYNOPSIS</h2>
<pre><code>bundle plugin install PLUGINS [--source=SOURCE] [--version=VERSION] [--git=GIT] [--branch=BRANCH|--ref=REF] [--path=PATH]
bundle plugin uninstall PLUGINS [--all]
bundle plugin list
bundle plugin help [COMMAND]</code></pre><h2>DESCRIPTION</h2>
<p>You can install, uninstall, and list plugin(s) with this command to extend functionalities of Bundler.</p> <h2>SUB-COMMANDS</h2> <h3>install</h3>
<p>Install the given plugin(s).</p>
<p>For example, <b>bundle plugin install bundler-graph</b> will install bundler-graph gem from globally configured sources (defaults to RubyGems.org). Note that the global source specified in Gemfile is ignored.</p>
<p><b>OPTIONS</b></p>
<dl> 
<dt><b>--source=SOURCE</b></dt> 
<dd>Install the plugin gem from a specific source, rather than from globally configured sources.</dd>
<dd>Example: <b>bundle plugin install bundler-graph --source https://example.com</b></dd></dl>
<dl> 
<dt><b>--version=VERSION</b></dt> 
<dd>Specify a version of the plugin gem to install via <b>--version</b>.</dd>
<dd>Example: <b>bundle plugin install bundler-graph --version 0.2.1</b></dd></dl>
<dl> 
<dt><b>--git=GIT</b></dt> 
<dd>Install the plugin gem from a Git repository. You can use standard Git URLs like:</dd>
<dd><b>ssh://[user@]host.xz[:port]/path/to/repo.git</b> <br/> <b>http[s]://host.xz[:port]/path/to/repo.git</b> <br/> <b>/path/to/repo</b> <br/> <b>file:///path/to/repo</b></dd> 
 
<dd>Example: <b>bundle plugin install bundler-graph --git https://github.com/rubygems/bundler-graph</b></dd></dl>
<dl> 
<dt><b>--branch=BRANCH</b></dt> 
<dd>When you specify <b>--git</b>, you can use <b>--branch</b> to use.</dd> 
<dt><b>--ref=REF</b></dt> 
<dd>When you specify <b>--git</b>, you can use <b>--ref</b> to specify any tag, or commit hash (revision) to use.</dd> 
<dt><b>--path=PATH</b></dt> 
<dd>Install the plugin gem from a local path.</dd>
<dd>Example: <b>bundle plugin install bundler-graph --path ../bundler-graph</b></dd></dl> <h3>uninstall</h3>
<p>Uninstall the plugin(s) specified in PLUGINS.</p>
<p><b>OPTIONS</b></p>
<dl> 
<dt><b>--all</b></dt> 
<dd>Uninstall all the installed plugins. If no plugin is installed, then it does nothing.</dd>
</dl> <h3>list</h3>
<p>List the installed plugins and available commands.</p>
<p>No options.</p> <h3>help</h3>
<p>Describe subcommands or one specific subcommand.</p>
<p>No options.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>How to write a Bundler plugin <i>https://guides.rubygems.org/bundler_plugins/</i></dd>
</dl>
