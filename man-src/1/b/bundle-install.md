---
title: "bundle-install(1)"
name: "bundle-install"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-install/"
description: "bundle-install – Install the dependencies specified in your Gemfile"
---

<p><b>bundle-install</b> - Install the dependencies specified in your Gemfile</p> <h2>SYNOPSIS</h2>
<pre><code>bundle install [--cooldown=NUMBER] [--force] [--full-index] [--gemfile=GEMFILE] [--jobs=NUMBER] [--local] [--lockfile=LOCKFILE] [--no-cache] [--no-lock] [--prefer-local] [--quiet] [--retry=NUMBER] [--standalone[=GROUP[ GROUP...]]] [--trust-policy=TRUST-POLICY] [--target-rbconfig=TARGET-RBCONFIG]</code></pre><h2>DESCRIPTION</h2>
<p>Install the gems specified in your Gemfile(5). If this is the first time you run bundle install (and a <b>Gemfile.lock</b> does not exist), Bundler will fetch all remote sources, resolve dependencies and install all needed gems.</p>
<p>If a <b>Gemfile.lock</b> does exist, and you have not updated your Gemfile(5), Bundler will fetch all remote sources, but use the dependencies specified in the <b>Gemfile.lock</b> instead of resolving dependencies.</p>
<p>If a <b>Gemfile.lock</b> does exist, and you have updated your Gemfile(5), Bundler will use the dependencies in the <b>Gemfile.lock</b> for all gems that you did not update, but will re-resolve the dependencies of gems that you did update. You can find more information about this update process below under <i>CONSERVATIVE UPDATING</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--cooldown=&lt;number&gt;</b></dt> 
<dd>Only consider gem versions published at least <i>number</i> days ago when resolving. Pass <b>0</b> to disable cooldown for this run, overriding any per-source or global configuration. See <b>cooldown</b> in bundle-config(1) for details on the precedence between the CLI flag, Bundler config, and Gemfile per-source settings.</dd> 
<dt><b>--force</b>, <b>--redownload</b></dt> 
<dd>Force reinstalling every gem, even if already installed.</dd> 
<dt><b>--full-index</b></dt> 
<dd>Bundler will not call Rubygems' API endpoint (default) but download and cache a (currently big) index file of all gems. Performance can be improved for large bundles that seldom change by enabling this option.</dd> 
<dt><b>--gemfile=GEMFILE</b></dt> 
<dd>The location of the Gemfile(5) which Bundler should use. This defaults to a Gemfile(5) in the current working directory. In general, Bundler will assume that the location of the Gemfile(5) is also the project's root and will try to find <b>Gemfile.lock</b> and <b>vendor/cache</b> relative to this location.</dd> 
<dt><b>--jobs=&lt;number&gt;</b>, <b>-j=&lt;number&gt;</b></dt> 
<dd>The maximum number of parallel download and install jobs. The default is the number of available processors.</dd> 
<dt><b>--local</b></dt> 
<dd>Do not attempt to connect to <b>rubygems.org</b>. Instead, Bundler will use the gems already present in Rubygems' cache or in <b>vendor/cache</b>. Note that if an appropriate platform-specific gem exists on <b>rubygems.org</b> it will not be found.</dd> 
<dt><b>--lockfile=LOCKFILE</b></dt> 
<dd>The location of the lockfile which Bundler should use. This defaults to the Gemfile location with <b>.lock</b> appended.</dd> 
<dt><b>--prefer-local</b></dt> 
<dd>Force using locally installed gems, or gems already present in Rubygems' cache or in <b>vendor/cache</b>, when resolving, even if newer versions are available remotely. Only attempt to connect to <b>rubygems.org</b> for gems that are not present locally.</dd> 
<dt><b>--no-cache</b></dt> 
<dd>Do not update the cache in <b>vendor/cache</b> with the newly bundled gems. This does not remove any gems in the cache but keeps the newly bundled gems from being cached during the install.</dd> 
<dt><b>--no-lock</b></dt> 
<dd>Do not create a lockfile. Useful if you want to install dependencies but not lock versions of gems. Recommended for library development, and other situations where the code is expected to work with a range of dependency versions.</dd>
<dd>This has the same effect as using <b>lockfile false</b> in the Gemfile. See gemfile(5) for more information.</dd></dl>
<dl> 
<dt><b>--quiet</b></dt> 
<dd>Do not print progress information to the standard output.</dd> 
<dt><b>--retry=[&lt;number&gt;]</b></dt> 
<dd>Retry failed network or git requests for <i>number</i> times.</dd> 
<dt><b>--standalone[=&lt;list&gt;]</b></dt> 
<dd>Makes a bundle that can work without depending on Rubygems or Bundler at runtime. A space separated list of groups to install can be specified. Bundler creates a directory named <b>bundle</b> and installs the bundle there. It also generates a <b>bundle/bundler/setup.rb</b> file to replace Bundler's own setup in the manner required.</dd> 
<dt><b>--trust-policy=TRUST-POLICY</b></dt> 
<dd>Apply the Rubygems security policy <i>policy</i>, where policy is one of <b>HighSecurity</b>, <b>MediumSecurity</b>, <b>LowSecurity</b>, <b>AlmostNoSecurity</b>, or <b>NoSecurity</b>. For more details, please see the Rubygems signing documentation linked below in <i>SEE ALSO</i>.</dd> 
<dt><b>--target-rbconfig=TARGET-RBCONFIG</b></dt> 
<dd>Path to rbconfig.rb for the deployment target platform.</dd>
</dl> <h2>DEPLOYMENT MODE</h2>
<p>Bundler's defaults are optimized for development. To switch to defaults optimized for deployment and for CI, use the <b>deployment</b> setting. Do not activate deployment mode on development machines, as it will cause an error when the Gemfile(5) is modified.</p>
<dl> 
<dt>1.</dt> 
<dd>A <b>Gemfile.lock</b> is required.</dd> 
 
<dd>To ensure that the same versions of the gems you developed with and tested with are also used in deployments, a <b>Gemfile.lock</b> is required.</dd> 
 
<dd>This is mainly to ensure that you remember to check your <b>Gemfile.lock</b> into version control.</dd> 
<dt>2.</dt> 
<dd>The <b>Gemfile.lock</b> must be up to date</dd> 
 
<dd>In development, you can modify your Gemfile(5) and re-run <b>bundle install</b> to <i>conservatively update</i> your <b>Gemfile.lock</b> snapshot.</dd> 
 
<dd>In deployment, your <b>Gemfile.lock</b> should be up-to-date with changes made in your Gemfile(5).</dd> 
<dt>3.</dt> 
<dd>Gems are installed to <b>vendor/bundle</b> not your default system location</dd> 
 
<dd>In development, it's convenient to share the gems used in your application with other applications and other scripts that run on the system.</dd> 
 
<dd>In deployment, isolation is a more important default. In addition, the user deploying the application may not have permission to install gems to the system, or the web server may not have permission to read them.</dd> 
 
<dd>As a result, when <b>deployment</b> is configured, <b>bundle install</b> installs gems to the <b>vendor/bundle</b> directory in the application. This may be overridden using the <b>path</b> setting.</dd> 
 

</dl> <h2>INSTALLING GROUPS</h2>
<p>By default, <b>bundle install</b> will install all gems in all groups in your Gemfile(5), except those declared for a different platform.</p>
<p>However, you can explicitly tell Bundler to skip installing certain groups with the <b>without</b> setting. This setting takes a space-separated list of groups.</p>
<p>While the <b>without</b> setting will skip <i>installing</i> the gems in the specified groups, <b>bundle install</b> will still <i>download</i> those gems and use them to resolve the dependencies of every gem in your Gemfile(5).</p>
<p>This is so that installing a different set of groups on another machine (such as a production server) will not change the gems and versions that you have already developed and tested against.</p>
<p><b>Bundler offers a rock-solid guarantee that the third-party code you are running in development and testing is also the third-party code you are running in production. You can choose to exclude some of that code in different environments, but you will never be caught flat-footed by different versions of third-party code being used in different environments.</b></p>
<p>For a simple illustration, consider the following Gemfile(5):</p>
<dl> 
 
<dd> <pre>source 'https://rubygems.org'
gem 'sinatra'
group :production do
  gem 'rack-perftools-profiler'
end</pre> </dd> 
 

</dl>
<p>In this case, <b>sinatra</b> depends on any version of Rack (<b>&gt;= 1.0</b>), while <b>rack-perftools-profiler</b> depends on 1.x (<b>~&gt; 1.0</b>).</p>
<p>When you configure <b>bundle config without production</b> in development, we look at the dependencies of <b>rack-perftools-profiler</b> as well. That way, you do not spend all your time developing against Rack 2.0, using new APIs unavailable in Rack 1.x, only to have Bundler switch to Rack 1.2 when the <b>production</b> group <i>is</i> used.</p>
<p>This should not cause any problems in practice, because we do not attempt to <b>install</b> the gems in the excluded groups, and only evaluate as part of the dependency resolution process.</p>
<p>This also means that you cannot include different versions of the same gem in different groups, because doing so would result in different sets of dependencies used in development and production. Because of the vagaries of the dependency resolution process, this usually affects more than the gems you list in your Gemfile(5), and can (surprisingly) radically change the gems you are using.</p> <h2>THE GEMFILE.LOCK</h2>
<p>When you run <b>bundle install</b>, Bundler will persist the full names and versions of all gems that you used (including dependencies of the gems specified in the Gemfile(5)) into a file called <b>Gemfile.lock</b>.</p>
<p>Bundler uses this file in all subsequent calls to <b>bundle install</b>, which guarantees that you always use the same exact code, even as your application moves across machines.</p>
<p>Because of the way dependency resolution works, even a seemingly small change (for instance, an update to a point-release of a dependency of a gem in your Gemfile(5)) can result in radically different gems being needed to satisfy all dependencies.</p>
<p>As a result, you <b>SHOULD</b> check your <b>Gemfile.lock</b> into version control, in both applications and gems. If you do not, every machine that checks out your repository (including your production server) will resolve all dependencies again, which will result in different versions of third-party code being used if <b>any</b> of the gems in the Gemfile(5) or any of their dependencies have been updated.</p>
<p>When Bundler first shipped, the <b>Gemfile.lock</b> was included in the <b>.gitignore</b> file included with generated gems. Over time, however, it became clear that this practice forces the pain of broken dependencies onto new contributors, while leaving existing contributors potentially unaware of the problem. Since <b>bundle install</b> is usually the first step towards a contribution, the pain of broken dependencies would discourage new contributors from contributing. As a result, we have revised our guidance for gem authors to now recommend checking in the lock for gems.</p> <h2>CONSERVATIVE UPDATING</h2>
<p>When you make a change to the Gemfile(5) and then run <b>bundle install</b>, Bundler will update only the gems that you modified.</p>
<p>In other words, if a gem that you <b>did not modify</b> worked before you called <b>bundle install</b>, it will continue to use the exact same versions of all dependencies as it used before the update.</p>
<p>Let's take a look at an example. Here's your original Gemfile(5):</p>
<dl> 
 
<dd> <pre>source 'https://rubygems.org'
gem 'actionpack', '2.3.8'
gem 'activemerchant'</pre> </dd> 
 

</dl>
<p>In this case, both <b>actionpack</b> and <b>activemerchant</b> depend on <b>activesupport</b>. The <b>actionpack</b> gem depends on <b>activesupport 2.3.8</b> and <b>rack ~&gt; 1.1.0</b>, while the <b>activemerchant</b> gem depends on <b>activesupport &gt;= 2.3.2</b>, <b>braintree &gt;= 2.0.0</b>, and <b>builder &gt;= 2.0.0</b>.</p>
<p>When the dependencies are first resolved, Bundler will select <b>activesupport 2.3.8</b>, which satisfies the requirements of both gems in your Gemfile(5).</p>
<p>Next, you modify your Gemfile(5) to:</p>
<dl> 
 
<dd> <pre>source 'https://rubygems.org'
gem 'actionpack', '3.0.0.rc'
gem 'activemerchant'</pre> </dd> 
 

</dl>
<p>The <b>actionpack 3.0.0.rc</b> gem has a number of new dependencies, and updates the <b>activesupport</b> dependency to <b>= 3.0.0.rc</b> and the <b>rack</b> dependency to <b>~&gt; 1.2.1</b>.</p>
<p>When you run <b>bundle install</b>, Bundler notices that you changed the <b>actionpack</b> gem, but not the <b>activemerchant</b> gem. It evaluates the gems currently being used to satisfy its requirements:</p>
<dl> 
<dt><b>activesupport 2.3.8</b></dt> 
<dd>also used to satisfy a dependency in <b>activemerchant</b>, which is not being updated</dd> 
<dt><b>rack ~&gt; 1.1.0</b></dt> 
<dd>not currently being used to satisfy another dependency</dd>
</dl>
<p>Because you did not explicitly ask to update <b>activemerchant</b>, you would not expect it to suddenly stop working after updating <b>actionpack</b>. However, satisfying the new <b>activesupport 3.0.0.rc</b> dependency of actionpack requires updating one of its dependencies.</p>
<p>Even though <b>activemerchant</b> declares a very loose dependency that theoretically matches <b>activesupport 3.0.0.rc</b>, Bundler treats gems in your Gemfile(5) that have not changed as an atomic unit together with their dependencies. In this case, the <b>activemerchant</b> dependency is treated as <b>activemerchant 1.7.1 + activesupport 2.3.8</b>, so <b>bundle install</b> will report that it cannot update <b>actionpack</b>.</p>
<p>To explicitly update <b>actionpack</b>, including its dependencies which other gems in the Gemfile(5) still depend on, run <b>bundle update actionpack</b> (see <b>bundle update(1)</b>).</p>
<p><b>Summary</b>: In general, after making a change to the Gemfile(5) , you should first try to run <b>bundle install</b>, which will guarantee that no other gem in the Gemfile(5) is impacted by the change. If that does not work, run bundle update(1) <i>bundle-update.1.html</i>.</p> <h2>SEE ALSO</h2>
<ul> <li>Gem install docs <i>https://guides.rubygems.org/rubygems-basics/#installing-gems</i></li> <li>Rubygems signing docs <i>https://guides.rubygems.org/security/</i></li>
</ul>
<dl> 
 

</dl>
