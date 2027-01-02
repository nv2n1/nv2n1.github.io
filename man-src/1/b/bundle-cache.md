---
title: "bundle-cache(1)"
name: "bundle-cache"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-cache/"
description: "bundle-cache – Package your needed .gem files into your application"
---

<p><b>bundle-cache</b> - Package your needed <b>.gem</b> files into your application</p> <h2>SYNOPSIS</h2>
<p>bundle cache [OPTIONS]</p><p>alias: package, pack</p><h2>DESCRIPTION</h2>
<p>Copy all of the <b>.gem</b> files needed to run the application into the <b>vendor/cache</b> directory. In the future, when running <b>bundle <a href="/docs/linux/man/1-install/">install</a>(1)</b> <i>bundle-install.1.html</i>, use the gems in the cache in preference to the ones on <b>rubygems.org</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--all-platforms</b></dt> 
<dd>Include gems for all platforms present in the lockfile, not only the current one.</dd> 
<dt><b>--cache-path=CACHE-PATH</b></dt> 
<dd>Specify a different cache path than the default (vendor/cache).</dd> 
<dt><b>--cooldown=&lt;number&gt;</b></dt> 
<dd>Only consider gem versions published at least <i>number</i> days ago when resolving before caching. Pass <b>0</b> to disable cooldown for this run, overriding any per-source or global configuration. See <b>cooldown</b> in bundle-config(1).</dd> 
<dt><b>--gemfile=GEMFILE</b></dt> 
<dd>Use the specified gemfile instead of Gemfile.</dd> 
<dt><b>--no-install</b></dt> 
<dd>Don't install the gems, only update the cache.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Only output warnings and errors.</dd>
</dl> <h2>GIT AND PATH GEMS</h2>
<p>The <b>bundle cache</b> command can also package <b>:git</b> and <b>:path</b> dependencies besides .gem files. This can be disabled setting <b>cache_all</b> to false.</p> <h2>SUPPORT FOR MULTIPLE PLATFORMS</h2>
<p>When using gems that have different packages for different platforms, Bundler supports caching of gems for other platforms where the Gemfile has been resolved (i.e. present in the lockfile) in <b>vendor/cache</b>. This needs to be enabled via the <b>--all-platforms</b> option. This setting will be remembered in your local bundler configuration.</p> <h2>REMOTE FETCHING</h2>
<p>By default, if you run <b>bundle <a href="/docs/linux/man/1-install/">install</a>(1)</b> <i>bundle-install.1.html</i> after running bundle cache(1) <i>bundle-cache.1.html</i>, bundler will still connect to <b>rubygems.org</b> to check whether a platform-specific gem exists for any of the gems in <b>vendor/cache</b>.</p>
<p>For instance, consider this Gemfile(5):</p>
<dl> 
 
<dd> <pre>source &quot;https://rubygems.org&quot;
gem &quot;nokogiri&quot;</pre> </dd> 
 

</dl>
<p>If you run <b>bundle cache</b> under C Ruby, bundler will retrieve the version of <b>nokogiri</b> for the <b>&quot;ruby&quot;</b> platform. If you deploy to JRuby and run <b>bundle install</b>, bundler is forced to check to see whether a <b>&quot;java&quot;</b> platformed <b>nokogiri</b> exists.</p>
<p>Even though the <b>nokogiri</b> gem for the Ruby platform is <i>technically</i> acceptable on JRuby, it has a C extension that does not run on JRuby. As a result, bundler will, by default, still connect to <b>rubygems.org</b> to check whether it has a version of one of your gems more specific to your platform.</p>
<p>This problem is also not limited to the <b>&quot;java&quot;</b> platform. A similar (common) problem can happen when developing on Windows and deploying to Linux, or even when developing on OSX and deploying to Linux.</p>
<p>If you know for sure that the gems packaged in <b>vendor/cache</b> are appropriate for the platform you are on, you can run <b>bundle install --local</b> to skip checking for more appropriate gems, and use the ones in <b>vendor/cache</b>.</p>
<p>One way to be sure that you have the right platformed versions of all your gems is to run <b>bundle cache</b> on an identical machine and check in the gems. For instance, you can run <b>bundle cache</b> on an identical staging box during your staging process, and check in the <b>vendor/cache</b> before deploying to production.</p>
<p>By default, bundle cache(1) <i>bundle-cache.1.html</i> fetches and also installs the gems to the default location. To package the dependencies to <b>vendor/cache</b> without installing them to the local install location, you can run <b>bundle cache --no-install</b>.</p> <h2>HISTORY</h2>
<p>In Bundler 2.1, <b>cache</b> took in the functionalities of <b>package</b> and now <b>package</b> and <b>pack</b> are aliases of <b>cache</b>.</p>
