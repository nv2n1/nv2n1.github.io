---
title: "bundler(1)"
name: "bundler"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundler/"
description: "bundle – Ruby Dependency Management"
---

<p><b>bundle</b> - Ruby Dependency Management</p> <h2>SYNOPSIS</h2>
<pre><code>bundle COMMAND [--no-color] [--verbose] [ARGS]</code></pre><h2>DESCRIPTION</h2>
<p>Bundler manages an <b>application's dependencies</b> through its entire life across many machines systematically and repeatably.</p>
<p>See the RubyGems guides <i>https://guides.rubygems.org/</i> for information on getting started, and Gemfile(5) for more information on the <b>Gemfile</b> format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--no-color</b></dt> 
<dd>Print all output without color</dd> 
<dt><b>--retry</b>, <b>-r</b></dt> 
<dd>Specify the number of times you wish to attempt network commands</dd> 
<dt><b>--verbose</b>, <b>-V</b></dt> 
<dd>Print out additional logging information</dd>
</dl> <h2>BUNDLE COMMANDS</h2>
<p>We divide <b>bundle</b> subcommands into primary commands and utilities:</p> <h2>PRIMARY COMMANDS</h2>
<dl> 
<dt><b>bundle <a href="/docs/linux/man/1-install/">install</a>(1)</b> <i>bundle-install.1.html</i></dt> 
<dd>Install the gems specified by the <b>Gemfile</b> or <b>Gemfile.lock</b></dd> 
<dt><b>bundle update(1)</b> <i>bundle-update.1.html</i></dt> 
<dd>Update dependencies to their latest versions</dd> 
<dt><b>bundle cache(1)</b> <i>bundle-cache.1.html</i></dt> 
<dd>Package the .gem files required by your application into the <b>vendor/cache</b> directory (aliases: <b>bundle package</b>, <b>bundle pack</b>)</dd> 
<dt><b>bundle <a href="/docs/linux/man/1-exec/">exec</a>(1)</b> <i>bundle-exec.1.html</i></dt> 
<dd>Execute a script in the current bundle</dd> 
<dt><b>bundle config(1)</b> <i>bundle-config.1.html</i></dt> 
<dd>Specify and read configuration options for Bundler</dd> 
<dt><b>bundle <a href="/docs/linux/man/1-help/">help</a>(1)</b> <i>bundle-help.1.html</i></dt> 
<dd>Display detailed help for each subcommand</dd>
</dl> <h2>UTILITIES</h2>
<dl> 
<dt><b>bundle add(1)</b> <i>bundle-add.1.html</i></dt> 
<dd>Add the named gem to the Gemfile and run <b>bundle install</b></dd> 
<dt><b>bundle binstubs(1)</b> <i>bundle-binstubs.1.html</i></dt> 
<dd>Generate binstubs for executables in a gem</dd> 
<dt><b>bundle check(1)</b> <i>bundle-check.1.html</i></dt> 
<dd>Determine whether the requirements for your application are installed and available to Bundler</dd> 
<dt><b>bundle <a href="/docs/linux/man/1-show/">show</a>(1)</b> <i>bundle-show.1.html</i></dt> 
<dd>Show the source location of a particular gem in the bundle</dd> 
<dt><b>bundle <a href="/docs/linux/man/1-info/">info</a>(1)</b> <i>bundle-info.1.html</i></dt> 
<dd>Show information for the given gem in your bundle</dd> 
<dt><b>bundle list(1)</b> <i>bundle-list.1.html</i></dt> 
<dd>List all the gems in the bundle</dd> 
<dt><b>bundle licenses(1)</b> <i>bundle-licenses.1.html</i></dt> 
<dd>Print the license of all gems in the bundle</dd> 
<dt><b>bundle fund(1)</b> <i>bundle-fund.1.html</i></dt> 
<dd>Lists information about gems seeking funding assistance</dd> 
<dt><b>bundle outdated(1)</b> <i>bundle-outdated.1.html</i></dt> 
<dd>Show all of the outdated gems in the current bundle</dd> 
<dt><b>bundle <a href="/docs/linux/man/1-console/">console</a>(1)</b> (deprecated)</dt> 
<dd>Start an IRB session in the current bundle</dd> 
<dt><b>bundle <a href="/docs/linux/man/1-open/">open</a>(1)</b> <i>bundle-open.1.html</i></dt> 
<dd>Open an installed gem in the editor</dd> 
<dt><b>bundle lock(1)</b> <i>bundle-lock.1.html</i></dt> 
<dd>Generate a lockfile for your dependencies</dd> 
<dt><b>bundle <a href="/docs/linux/man/1-init/">init</a>(1)</b> <i>bundle-init.1.html</i></dt> 
<dd>Generate a simple <b>Gemfile</b>, placed in the current directory</dd> 
<dt><b>bundle <a href="/docs/linux/man/1-gem/">gem</a>(1)</b> <i>bundle-gem.1.html</i></dt> 
<dd>Create a simple gem, suitable for development with Bundler</dd> 
<dt><b>bundle platform(1)</b> <i>bundle-platform.1.html</i></dt> 
<dd>Display platform compatibility information</dd> 
<dt><b>bundle clean(1)</b> <i>bundle-clean.1.html</i></dt> 
<dd>Clean up unused gems in your Bundler directory</dd> 
<dt><b>bundle pristine(1)</b> <i>bundle-pristine.1.html</i></dt> 
<dd>Restores installed gems to their pristine condition</dd> 
<dt><b>bundle doctor(1)</b> <i>bundle-doctor.1.html</i></dt> 
<dd>Display warnings about common problems</dd> 
<dt><b>bundle <a href="/docs/linux/man/1-env/">env</a>(1)</b> <i>bundle-env.1.html</i></dt> 
<dd>Print information about the environment Bundler is running under</dd> 
<dt><b>bundle issue(1)</b> <i>bundle-issue.1.html</i></dt> 
<dd>Get help reporting Bundler issues</dd> 
<dt><b>bundle remove(1)</b> <i>bundle-remove.1.html</i></dt> 
<dd>Removes gems from the Gemfile</dd> 
<dt><b>bundle plugin(1)</b> <i>bundle-plugin.1.html</i></dt> 
<dd>Manage Bundler plugins</dd> 
<dt><b>bundle version(1)</b> <i>bundle-version.1.html</i></dt> 
<dd>Prints Bundler version information</dd>
</dl> <h2>PLUGINS</h2>
<p>When running a command that isn't listed in PRIMARY COMMANDS or UTILITIES, Bundler will try to find an executable on your path named <b>bundler-&lt;command&gt;</b> and execute it, passing down any extra arguments to it.</p>
