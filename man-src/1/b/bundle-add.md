---
title: "bundle-add(1)"
name: "bundle-add"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-add/"
description: "bundle-add – Add gem to the Gemfile and run bundle install"
---

<p><b>bundle-add</b> - Add gem to the Gemfile and run bundle install</p> <h2>SYNOPSIS</h2>
<pre><code>bundle add GEM_NAME [--group=GROUP] [--version=VERSION] [--source=SOURCE] [--path=PATH] [--git=GIT|--github=GITHUB] [--branch=BRANCH] [--ref=REF] [--cooldown=NUMBER] [--quiet] [--skip-install] [--strict|--optimistic]</code></pre><h2>DESCRIPTION</h2>
<p>Adds the named gem to the [<b>Gemfile(5)</b>][Gemfile(5)] and run <b>bundle install</b>. <b>bundle install</b> can be avoided by using the flag <b>--skip-install</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version=VERSION</b>, <b>-v=VERSION</b></dt> 
<dd>Specify version requirements(s) for the added gem.</dd> 
<dt><b>--group=GROUP</b>, <b>-g=GROUP</b></dt> 
<dd>Specify the group(s) for the added gem. Multiple groups should be separated by commas.</dd> 
<dt><b>--source=SOURCE</b>, <b>-s=SOURCE</b></dt> 
<dd>Specify the source for the added gem.</dd> 
<dt><b>--require=REQUIRE</b>, <b>-r=REQUIRE</b></dt> 
<dd>Adds require path to gem. Provide false, or a path as a string.</dd> 
<dt><b>--path=PATH</b></dt> 
<dd>Specify the file system path for the added gem.</dd> 
<dt><b>--git=GIT</b></dt> 
<dd>Specify the git source for the added gem.</dd> 
<dt><b>--github=GITHUB</b></dt> 
<dd>Specify the github source for the added gem.</dd> 
<dt><b>--branch=BRANCH</b></dt> 
<dd>Specify the git branch for the added gem.</dd> 
<dt><b>--ref=REF</b></dt> 
<dd>Specify the git ref for the added gem.</dd> 
<dt><b>--glob=GLOB</b></dt> 
<dd>Specify the location of a dependency's .gemspec, expanded within Ruby (single quotes recommended).</dd> 
<dt><b>--quiet</b></dt> 
<dd>Do not print progress information to the standard output.</dd> 
<dt><b>--skip-install</b></dt> 
<dd>Adds the gem to the Gemfile but does not install it.</dd> 
<dt><b>--optimistic</b></dt> 
<dd>Adds optimistic declaration of version.</dd> 
<dt><b>--strict</b></dt> 
<dd>Adds strict declaration of version.</dd> 
<dt><b>--cooldown=&lt;number&gt;</b></dt> 
<dd>Only consider gem versions published at least <i>number</i> days ago when resolving. Pass <b>0</b> to disable cooldown for this run. See <b>cooldown</b> in bundle-config(1) for precedence rules.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>1.</dt> 
<dd>You can add the <b>rails</b> gem to the Gemfile without any version restriction. The source of the gem will be the global source.</dd> 
 
<dd><b>bundle add rails</b></dd> 
<dt>2.</dt> 
<dd>You can add the <b>rails</b> gem with version greater than 1.1 (not including 1.1) and less than 3.0.</dd> 
 
<dd><b>bundle add rails --version &quot;&gt; 1.1, &lt; 3.0&quot;</b></dd> 
<dt>3.</dt> 
<dd>You can use the <b>https://gems.example.com</b> custom source and assign the gem to a group.</dd> 
 
<dd><b>bundle add rails --version &quot;~&gt; 5.0.0&quot; --source &quot;https://gems.example.com&quot; --group &quot;development&quot;</b></dd> 
<dt>4.</dt> 
<dd>The following adds the <b>gem</b> entry to the Gemfile without installing the gem. You can install gems later via <b>bundle install</b>.</dd> 
 
<dd><b>bundle add rails --skip-install</b></dd> 
<dt>5.</dt> 
<dd>You can assign the gem to more than one group.</dd> 
 
<dd><b>bundle add rails --group &quot;development, test&quot;</b></dd> 
 

</dl> <h2>SEE ALSO</h2>
<p>Gemfile(5) <i>https://guides.rubygems.org/gemfile/</i>, bundle-remove(1) <i>bundle-remove.1.html</i></p>
