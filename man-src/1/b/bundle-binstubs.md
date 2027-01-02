---
title: "bundle-binstubs(1)"
name: "bundle-binstubs"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-binstubs/"
description: "bundle-binstubs – Install the binstubs of the listed gems"
---

<p><b>bundle-binstubs</b> - Install the binstubs of the listed gems</p> <h2>SYNOPSIS</h2>
<pre><code>bundle binstubs GEM_NAME [--force] [--standalone] [--all-platforms]</code></pre><h2>DESCRIPTION</h2>
<p>Binstubs are scripts that wrap around executables. Bundler creates a small Ruby file (a binstub) that loads Bundler, runs the command, and puts it into <b>bin/</b>. Binstubs are a shortcut-or alternative- to always using <b>bundle exec</b>. This gives you a file that can be run directly, and one that will always run the correct gem version used by the application.</p>
<p>For example, if you run <b>bundle binstubs rspec-core</b>, Bundler will create the file <b>bin/rspec</b>. That file will contain enough code to load Bundler, tell it to load the bundled gems, and then run rspec.</p>
<p>This command generates binstubs for executables in <b>GEM_NAME</b>. Binstubs are put into <b>bin</b>, or the directory specified by <b>bin</b> setting if it has been configured. Calling binstubs with [GEM [GEM]] will create binstubs for all given gems.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--force</b></dt> 
<dd>Overwrite existing binstubs if they exist.</dd> 
<dt><b>--standalone</b></dt> 
<dd>Makes binstubs that can work without depending on Rubygems or Bundler at runtime.</dd> 
<dt><b>--shebang=SHEBANG</b></dt> 
<dd>Specify a different shebang executable name than the default (default 'ruby')</dd> 
<dt><b>--all</b></dt> 
<dd>Create binstubs for all gems in the bundle.</dd> 
<dt><b>--all-platforms</b></dt> 
<dd>Install binstubs for all platforms.  </dd>
</dl>
