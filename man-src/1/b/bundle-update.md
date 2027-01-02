---
title: "bundle-update(1)"
name: "bundle-update"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-update/"
description: "bundle-update – Update your gems to the latest available versions"
---

<p><b>bundle-update</b> - Update your gems to the latest available versions</p> <h2>SYNOPSIS</h2>
<pre><code>bundle update *gems [--all] [--group=NAME] [--source=NAME] [--local] [--ruby] [--bundler[=VERSION]] [--cooldown=NUMBER] [--force] [--full-index] [--gemfile=GEMFILE] [--jobs=NUMBER] [--quiet] [--patch|--minor|--major] [--pre] [--strict] [--conservative]</code></pre><h2>DESCRIPTION</h2>
<p>Update the gems specified (all gems, if <b>--all</b> flag is used), ignoring the previously installed gems specified in the <b>Gemfile.lock</b>. In general, you should use bundle <a href="/docs/linux/man/1-install/">install</a>(1) <i>bundle-install.1.html</i> to install the same exact gems and versions across machines.</p>
<p>You would use <b>bundle update</b> to explicitly update the version of a gem.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--all</b></dt> 
<dd>Update all gems specified in Gemfile.</dd> 
<dt><b>--group=&lt;list&gt;</b>, <b>-g=&lt;list&gt;</b></dt> 
<dd>Only update the gems in the specified group. For instance, you can update all gems in the development group with <b>bundle update --group development</b>. You can also call <b>bundle update rails --group test</b> to update the rails gem and all gems in the test group, for example.</dd> 
<dt><b>--source=&lt;list&gt;</b></dt> 
<dd>The name of a <b>:git</b> or <b>:path</b> source used in the Gemfile(5). For instance, with a <b>:git</b> source of <b>http://github.com/rails/rails.git</b>, you would call <b>bundle update --source rails</b></dd> 
<dt><b>--local</b></dt> 
<dd>Do not attempt to fetch gems remotely and use the gem cache instead.</dd> 
<dt><b>--ruby</b></dt> 
<dd>Update the locked version of Ruby to the current version of Ruby.</dd> 
<dt><b>--bundler[=BUNDLER]</b></dt> 
<dd>Update the locked version of bundler to the invoked bundler version.</dd> 
<dt><b>--force</b>, <b>--redownload</b></dt> 
<dd>Force reinstalling every gem, even if already installed.</dd> 
<dt><b>--full-index</b></dt> 
<dd>Fall back to using the single-file index of all gems.</dd> 
<dt><b>--gemfile=GEMFILE</b></dt> 
<dd>Use the specified gemfile instead of [<b>Gemfile(5)</b>][Gemfile(5)].</dd> 
<dt><b>--jobs=&lt;number&gt;</b>, <b>-j=&lt;number&gt;</b></dt> 
<dd>Specify the number of jobs to run in parallel. The default is the number of available processors.</dd> 
<dt><b>--retry=[&lt;number&gt;]</b></dt> 
<dd>Retry failed network or git requests for <i>number</i> times.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Only output warnings and errors.</dd> 
<dt><b>--patch</b></dt> 
<dd>Prefer updating only to next patch version.</dd> 
<dt><b>--minor</b></dt> 
<dd>Prefer updating only to next minor version.</dd> 
<dt><b>--major</b></dt> 
<dd>Prefer updating to next major version (default).</dd> 
<dt><b>--pre</b></dt> 
<dd>Always choose the highest allowed version, regardless of prerelease status.</dd> 
<dt><b>--strict</b></dt> 
<dd>Do not allow any gem to be updated past latest <b>--patch</b> | <b>--minor</b> | <b>--major</b>.</dd> 
<dt><b>--conservative</b></dt> 
<dd>Use bundle install conservative update behavior and do not allow indirect dependencies to be updated.</dd> 
<dt><b>--cooldown=&lt;number&gt;</b></dt> 
<dd>Only consider gem versions published at least <i>number</i> days ago when resolving. Pass <b>0</b> to disable cooldown for this run, overriding any per-source or global configuration. Combine with <b>--conservative</b> to minimize transitive churn when bypassing cooldown for an urgent update. See <b>cooldown</b> in bundle-config(1).</dd>
</dl> <h2>UPDATING ALL GEMS</h2>
<p>If you run <b>bundle update --all</b>, bundler will ignore any previously installed gems and resolve all dependencies again based on the latest versions of all gems available in the sources.</p>
<p>Consider the following Gemfile(5):</p>
<dl> 
 
<dd> <pre>source &quot;https://rubygems.org&quot;
gem &quot;rails&quot;, &quot;3.0.0.rc&quot;
gem &quot;nokogiri&quot;</pre> </dd> 
 

</dl>
<p>When you run bundle <a href="/docs/linux/man/1-install/">install</a>(1) <i>bundle-install.1.html</i> the first time, bundler will resolve all of the dependencies, all the way down, and install what you need:</p>
<dl> 
 
<dd> <pre>Fetching gem metadata from https://rubygems.org/.........
Resolving dependencies...
Installing builder 2.1.2
Installing abstract 1.0.0
Installing rack 1.2.8
Using bundler 1.7.6
Installing rake 10.4.0
Installing polyglot 0.3.5
Installing mime-types 1.25.1
Installing i18n 0.4.2
Installing mini_portile 0.6.1
Installing tzinfo 0.3.42
Installing rack-mount 0.6.14
Installing rack-test 0.5.7
Installing treetop 1.4.15
Installing thor 0.14.6
Installing activesupport 3.0.0.rc
Installing erubis 2.6.6
Installing activemodel 3.0.0.rc
Installing arel 0.4.0
Installing mail 2.2.20
Installing activeresource 3.0.0.rc
Installing actionpack 3.0.0.rc
Installing activerecord 3.0.0.rc
Installing actionmailer 3.0.0.rc
Installing railties 3.0.0.rc
Installing rails 3.0.0.rc
Installing nokogiri 1.6.5
Bundle complete! 2 Gemfile dependencies, 26 gems total.
Use `bundle show [gemname]` to see where a bundled gem is installed.</pre> </dd> 
 

</dl>
<p>As you can see, even though you have two gems in the Gemfile(5), your application needs 26 different gems in order to run. Bundler remembers the exact versions it installed in <b>Gemfile.lock</b>. The next time you run bundle <a href="/docs/linux/man/1-install/">install</a>(1) <i>bundle-install.1.html</i>, bundler skips the dependency resolution and installs the same gems as it installed last time.</p>
<p>After checking in the <b>Gemfile.lock</b> into version control and cloning it on another machine, running bundle <a href="/docs/linux/man/1-install/">install</a>(1) <i>bundle-install.1.html</i> will <i>still</i> install the gems that you installed last time. You don't need to worry that a new release of <b>erubis</b> or <b>mail</b> changes the gems you use.</p>
<p>However, from time to time, you might want to update the gems you are using to the newest versions that still match the gems in your Gemfile(5).</p>
<p>To do this, run <b>bundle update --all</b>, which will ignore the <b>Gemfile.lock</b>, and resolve all the dependencies again. Keep in mind that this process can result in a significantly different set of the 25 gems, based on the requirements of new gems that the gem authors released since the last time you ran <b>bundle update --all</b>.</p> <h2>UPDATING A LIST OF GEMS</h2>
<p>Sometimes, you want to update a single gem in the Gemfile(5), and leave the rest of the gems that you specified locked to the versions in the <b>Gemfile.lock</b>.</p>
<p>For instance, in the scenario above, imagine that <b>nokogiri</b> releases version <b>1.4.4</b>, and you want to update it <i>without</i> updating Rails and all of its dependencies. To do this, run <b>bundle update nokogiri</b>.</p>
<p>Bundler will update <b>nokogiri</b> and any of its dependencies, but leave alone Rails and its dependencies.</p> <h2>OVERLAPPING DEPENDENCIES</h2>
<p>Sometimes, multiple gems declared in your Gemfile(5) are satisfied by the same second-level dependency. For instance, consider the case of <b>thin</b> and <b>rack-perftools-profiler</b>.</p>
<dl> 
 
<dd> <pre>source &quot;https://rubygems.org&quot;
gem &quot;thin&quot;
gem &quot;rack-perftools-profiler&quot;</pre> </dd> 
 

</dl>
<p>The <b>thin</b> gem depends on <b>rack &gt;= 1.0</b>, while <b>rack-perftools-profiler</b> depends on <b>rack ~&gt; 1.0</b>. If you run bundle install, you get:</p>
<dl> 
 
<dd> <pre>Fetching source index for https://rubygems.org/
Installing daemons (1.1.0)
Installing eventmachine (0.12.10) with native extensions
Installing open4 (1.0.1)
Installing perftools.rb (0.4.7) with native extensions
Installing rack (1.2.1)
Installing rack-perftools_profiler (0.0.2)
Installing thin (1.2.7) with native extensions
Using bundler (1.0.0.rc.3)</pre> </dd> 
 

</dl>
<p>In this case, the two gems have their own set of dependencies, but they share <b>rack</b> in common. If you run <b>bundle update thin</b>, bundler will update <b>daemons</b>, <b>eventmachine</b> and <b>rack</b>, which are dependencies of <b>thin</b>, but not <b>open4</b> or <b>perftools.rb</b>, which are dependencies of <b>rack-perftools_profiler</b>. Note that <b>bundle update thin</b> will update <b>rack</b> even though it's <i>also</i> a dependency of <b>rack-perftools_profiler</b>.</p>
<p>In short, by default, when you update a gem using <b>bundle update</b>, bundler will update all dependencies of that gem, including those that are also dependencies of another gem.</p>
<p>To prevent updating indirect dependencies, prior to version 1.14 the only option was the <b>CONSERVATIVE UPDATING</b> behavior in bundle <a href="/docs/linux/man/1-install/">install</a>(1) <i>bundle-install.1.html</i>:</p>
<p>In this scenario, updating the <b>thin</b> version manually in the Gemfile(5), and then running bundle <a href="/docs/linux/man/1-install/">install</a>(1) <i>bundle-install.1.html</i> will only update <b>daemons</b> and <b>eventmachine</b>, but not <b>rack</b>. For more information, see the <b>CONSERVATIVE UPDATING</b> section of bundle <a href="/docs/linux/man/1-install/">install</a>(1) <i>bundle-install.1.html</i>.</p>
<p>Starting with 1.14, specifying the <b>--conservative</b> option will also prevent indirect dependencies from being updated.</p> <h2>PATCH LEVEL OPTIONS</h2>
<p>Version 1.14 introduced 4 patch-level options that will influence how gem versions are resolved. One of the following options can be used: <b>--patch</b>, <b>--minor</b> or <b>--major</b>. <b>--strict</b> can be added to further influence resolution.</p>
<dl> 
<dt><b>--patch</b></dt> 
<dd>Prefer updating only to next patch version.</dd> 
<dt><b>--minor</b></dt> 
<dd>Prefer updating only to next minor version.</dd> 
<dt><b>--major</b></dt> 
<dd>Prefer updating to next major version (default).</dd> 
<dt><b>--strict</b></dt> 
<dd>Do not allow any gem to be updated past latest <b>--patch</b> | <b>--minor</b> | <b>--major</b>.</dd>
</dl>
<p>When Bundler is resolving what versions to use to satisfy declared requirements in the Gemfile or in parent gems, it looks up all available versions, filters out any versions that don't satisfy the requirement, and then, by default, sorts them from newest to oldest, considering them in that order.</p>
<p>Providing one of the patch level options (e.g. <b>--patch</b>) changes the sort order of the satisfying versions, causing Bundler to consider the latest <b>--patch</b> or <b>--minor</b> version available before other versions. Note that versions outside the stated patch level could still be resolved to if necessary to find a suitable dependency graph.</p>
<p>For example, if gem 'foo' is locked at 1.0.2, with no gem requirement defined in the Gemfile, and versions 1.0.3, 1.0.4, 1.1.0, 1.1.1, 2.0.0 all exist, the default order of preference by default (<b>--major</b>) will be &quot;2.0.0, 1.1.1, 1.1.0, 1.0.4, 1.0.3, 1.0.2&quot;.</p>
<p>If the <b>--patch</b> option is used, the order of preference will change to &quot;1.0.4, 1.0.3, 1.0.2, 1.1.1, 1.1.0, 2.0.0&quot;.</p>
<p>If the <b>--minor</b> option is used, the order of preference will change to &quot;1.1.1, 1.1.0, 1.0.4, 1.0.3, 1.0.2, 2.0.0&quot;.</p>
<p>Combining the <b>--strict</b> option with any of the patch level options will remove any versions beyond the scope of the patch level option, to ensure that no gem is updated that far.</p>
<p>To continue the previous example, if both <b>--patch</b> and <b>--strict</b> options are used, the available versions for resolution would be &quot;1.0.4, 1.0.3, 1.0.2&quot;. If <b>--minor</b> and <b>--strict</b> are used, it would be &quot;1.1.1, 1.1.0, 1.0.4, 1.0.3, 1.0.2&quot;.</p>
<p>Gem requirements as defined in the Gemfile will still be the first determining factor for what versions are available. If the gem requirement for <b>foo</b> in the Gemfile is '~&gt; 1.0', that will accomplish the same thing as providing the <b>--minor</b> and <b>--strict</b> options.</p> <h2>PATCH LEVEL EXAMPLES</h2>
<p>Given the following gem specifications:</p>
<dl> 
 
<dd> <pre>foo 1.4.3, requires: ~&gt; bar 2.0
foo 1.4.4, requires: ~&gt; bar 2.0
foo 1.4.5, requires: ~&gt; bar 2.1
foo 1.5.0, requires: ~&gt; bar 2.1
foo 1.5.1, requires: ~&gt; bar 3.0
bar with versions 2.0.3, 2.0.4, 2.1.0, 2.1.1, 3.0.0</pre> </dd> 
 

</dl>
<p>Gemfile:</p>
<dl> 
 
<dd> <pre>gem 'foo'</pre> </dd> 
 

</dl>
<p>Gemfile.lock:</p>
<dl> 
 
<dd> <pre>foo (1.4.3)
  bar (~&gt; 2.0)
bar (2.0.3)</pre> </dd> 
 

</dl>
<p>Cases:</p>
<dl> 
 
<dd> <pre>#  Command Line                     Result
------------------------------------------------------------
1  bundle update --patch            'foo 1.4.5', 'bar 2.1.1'
2  bundle update --patch foo        'foo 1.4.5', 'bar 2.1.1'
3  bundle update --minor            'foo 1.5.1', 'bar 3.0.0'
4  bundle update --minor --strict   'foo 1.5.0', 'bar 2.1.1'
5  bundle update --patch --strict   'foo 1.4.4', 'bar 2.0.4'</pre> </dd> 
 

</dl>
<p>In case 1, bar is upgraded to 2.1.1, a minor version increase, because the dependency from foo 1.4.5 required it.</p>
<p>In case 2, only foo is requested to be unlocked, but bar is also allowed to move because it's not a declared dependency in the Gemfile.</p>
<p>In case 3, bar goes up a whole major release, because a minor increase is preferred now for foo, and when it goes to 1.5.1, it requires 3.0.0 of bar.</p>
<p>In case 4, foo is preferred up to a minor version, but 1.5.1 won't work because the --strict flag removes bar 3.0.0 from consideration since it's a major increment.</p>
<p>In case 5, both foo and bar have any minor or major increments removed from consideration because of the --strict flag, so the most they can move is up to 1.4.4 and 2.0.4.</p> <h2>RECOMMENDED WORKFLOW</h2>
<p>In general, when working with an application managed with bundler, you should use the following workflow:</p>
<dl> 
<dt>•</dt> 
<dd>After you create your Gemfile(5) for the first time, run</dd>
<dd>$ bundle install</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Check the resulting <b>Gemfile.lock</b> into version control</dd>
<dd>$ git add Gemfile.lock</dd></dl>
<dl> 
<dt>•</dt> 
<dd>When checking out this repository on another development machine, run</dd>
<dd>$ bundle install</dd></dl>
<dl> 
<dt>•</dt> 
<dd>When checking out this repository on a deployment machine, run</dd>
<dd>$ bundle install --deployment</dd></dl>
<dl> 
<dt>•</dt> 
<dd>After changing the Gemfile(5) to reflect a new or update dependency, run</dd>
<dd>$ bundle install</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Make sure to check the updated <b>Gemfile.lock</b> into version control</dd>
<dd>$ git add Gemfile.lock</dd></dl>
<dl> 
<dt>•</dt> 
<dd>If bundle <a href="/docs/linux/man/1-install/">install</a>(1) <i>bundle-install.1.html</i> reports a conflict, manually update the specific gems that you changed in the Gemfile(5)</dd>
<dd>$ bundle update rails thin</dd></dl>
<dl> 
<dt>•</dt> 
<dd>If you want to update all the gems to the latest possible versions that still match the gems listed in the Gemfile(5), run</dd>
<dd>$ bundle update --all</dd></dl>
