---
title: "bundle-lock(1)"
name: "bundle-lock"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-lock/"
description: "bundle-lock – Creates / Updates a lockfile without installing"
---

<p><b>bundle-lock</b> - Creates / Updates a lockfile without installing</p> <h2>SYNOPSIS</h2>
<pre><code>bundle lock [--update] [--bundler[=BUNDLER]] [--local] [--print] [--lockfile=PATH] [--full-index] [--gemfile=GEMFILE] [--add-checksums] [--add-platform] [--remove-platform] [--normalize-platforms] [--patch] [--minor] [--major] [--pre] [--strict] [--conservative] [--cooldown=NUMBER]</code></pre><h2>DESCRIPTION</h2>
<p>Lock the gems specified in Gemfile.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--update[=&lt;list&gt;]</b></dt> 
<dd>Ignores the existing lockfile. Resolve then updates lockfile. Taking a list of gems or updating all gems if no list is given.</dd> 
<dt><b>--bundler[=BUNDLER]</b></dt> 
<dd>Update the locked version of bundler to the given version or the latest version if no version is given.</dd> 
<dt><b>--local</b></dt> 
<dd>Do not attempt to connect to <b>rubygems.org</b>. Instead, Bundler will use the gems already present in Rubygems' cache or in <b>vendor/cache</b>. Note that if a appropriate platform-specific gem exists on <b>rubygems.org</b> it will not be found.</dd> 
<dt><b>--print</b></dt> 
<dd>Prints the lockfile to STDOUT instead of writing to the file system.</dd> 
<dt><b>--lockfile=LOCKFILE</b></dt> 
<dd>The path where the lockfile should be written to.</dd> 
<dt><b>--full-index</b></dt> 
<dd>Fall back to using the single-file index of all gems.</dd> 
<dt><b>--gemfile=GEMFILE</b></dt> 
<dd>Use the specified gemfile instead of [<b>Gemfile(5)</b>][Gemfile(5)].</dd> 
<dt><b>--add-checksums</b></dt> 
<dd>Add checksums to the lockfile.</dd> 
<dt><b>--add-platform=&lt;list&gt;</b></dt> 
<dd>Add a new platform to the lockfile, re-resolving for the addition of that platform.</dd> 
<dt><b>--remove-platform=&lt;list&gt;</b></dt> 
<dd>Remove a platform from the lockfile.</dd> 
<dt><b>--normalize-platforms</b></dt> 
<dd>Normalize lockfile platforms.</dd> 
<dt><b>--patch</b></dt> 
<dd>If updating, prefer updating only to next patch version.</dd> 
<dt><b>--minor</b></dt> 
<dd>If updating, prefer updating only to next minor version.</dd> 
<dt><b>--major</b></dt> 
<dd>If updating, prefer updating to next major version (default).</dd> 
<dt><b>--pre</b></dt> 
<dd>If updating, always choose the highest allowed version, regardless of prerelease status.</dd> 
<dt><b>--strict</b></dt> 
<dd>If updating, do not allow any gem to be updated past latest --patch | --minor | --major.</dd> 
<dt><b>--conservative</b></dt> 
<dd>If updating, use bundle install conservative update behavior and do not allow shared dependencies to be updated.</dd> 
<dt><b>--cooldown=&lt;number&gt;</b></dt> 
<dd>Only consider gem versions published at least <i>number</i> days ago when resolving. Pass <b>0</b> to disable cooldown for this run, overriding any per-source or global configuration. See <b>cooldown</b> in bundle-config(1).</dd>
</dl> <h2>UPDATING ALL GEMS</h2>
<p>If you run <b>bundle lock</b> with <b>--update</b> option without list of gems, bundler will ignore any previously installed gems and resolve all dependencies again based on the latest versions of all gems available in the sources.</p> <h2>UPDATING A LIST OF GEMS</h2>
<p>Sometimes, you want to update a single gem in the Gemfile(5), and leave the rest of the gems that you specified locked to the versions in the <b>Gemfile.lock</b>.</p>
<p>For instance, you only want to update <b>nokogiri</b>, run <b>bundle lock --update nokogiri</b>.</p>
<p>Bundler will update <b>nokogiri</b> and any of its dependencies, but leave the rest of the gems that you specified locked to the versions in the <b>Gemfile.lock</b>.</p> <h2>SUPPORTING OTHER PLATFORMS</h2>
<p>If you want your bundle to support platforms other than the one you're running locally, you can run <b>bundle lock --add-platform PLATFORM</b> to add PLATFORM to the lockfile, force bundler to re-resolve and consider the new platform when picking gems, all without needing to have a machine that matches PLATFORM handy to install those platform-specific gems on.</p>
<p>For a full explanation of gem platforms, see <b>gem help platform</b>.</p> <h2>PATCH LEVEL OPTIONS</h2>
<p>See bundle update(1) <i>bundle-update.1.html</i> for details.</p>
