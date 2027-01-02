---
title: "bundle-outdated(1)"
name: "bundle-outdated"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-outdated/"
description: "bundle-outdated – List installed gems with newer versions available"
---

<p><b>bundle-outdated</b> - List installed gems with newer versions available</p> <h2>SYNOPSIS</h2>
<pre><code>bundle outdated [GEM] [--local] [--pre] [--source] [--filter-strict | --strict] [--update-strict] [--parseable | --porcelain] [--group=GROUP] [--groups] [--patch|--minor|--major] [--filter-major] [--filter-minor] [--filter-patch] [--only-explicit] [--cooldown=NUMBER]</code></pre><h2>DESCRIPTION</h2>
<p>Outdated lists the names and versions of gems that have a newer version available in the given source. Calling outdated with [GEM [GEM]] will only check for newer versions of the given gems. Prerelease gems are ignored by default. If your gems are up to date, Bundler will exit with a status of 0. Otherwise, it will exit 1.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--local</b></dt> 
<dd>Do not attempt to fetch gems remotely and use the gem cache instead.</dd> 
<dt><b>--pre</b></dt> 
<dd>Check for newer pre-release gems.</dd> 
<dt><b>--source=&lt;list&gt;</b></dt> 
<dd>Check against a specific source.</dd> 
<dt><b>--filter-strict</b>, <b>--strict</b></dt> 
<dd>Only list newer versions allowed by your Gemfile requirements, also respecting conservative update flags (--patch, --minor, --major).</dd> 
<dt><b>--update-strict</b></dt> 
<dd>Strict conservative resolution, do not allow any gem to be updated past latest --patch | --minor | --major.</dd> 
<dt><b>--parseable</b>, <b>--porcelain</b></dt> 
<dd>Use minimal formatting for more parseable output.</dd> 
<dt><b>--group=GROUP</b></dt> 
<dd>List gems from a specific group.</dd> 
<dt><b>--groups</b></dt> 
<dd>List gems organized by groups.</dd> 
<dt><b>--minor</b></dt> 
<dd>Prefer updating only to next minor version.</dd> 
<dt><b>--major</b></dt> 
<dd>Prefer updating to next major version (default).</dd> 
<dt><b>--patch</b></dt> 
<dd>Prefer updating only to next patch version.</dd> 
<dt><b>--filter-major</b></dt> 
<dd>Only list major newer versions.</dd> 
<dt><b>--filter-minor</b></dt> 
<dd>Only list minor newer versions.</dd> 
<dt><b>--filter-patch</b></dt> 
<dd>Only list patch newer versions.</dd> 
<dt><b>--only-explicit</b></dt> 
<dd>Only list gems specified in your Gemfile, not their dependencies.</dd> 
<dt><b>--cooldown=&lt;number&gt;</b></dt> 
<dd>Annotate (rather than hide) versions that are still inside the cooldown window of <i>number</i> days. The prose output appends &quot;in cooldown for Nd more days&quot; and the table form adds &quot;(cooldown Nd)&quot; to the Latest column. See <b>cooldown</b> in bundle-config(1).</dd>
</dl> <h2>PATCH LEVEL OPTIONS</h2>
<p>See bundle update(1) <i>bundle-update.1.html</i> for details.</p> <h2>FILTERING OUTPUT</h2>
<p>The 3 filtering options do not affect the resolution of versions, merely what versions are shown in the output.</p>
<p>If the regular output shows the following:</p>
<dl> 
 
<dd> <pre>* Gem       Current  Latest  Requested  Groups              Release Date
* faker     1.6.5    1.6.6   ~&gt; 1.4     development, test   2024-02-05
* hashie    1.2.0    3.4.6   = 1.2.0    default             2023-11-10
* headless  2.2.3    2.3.1   = 2.2.3    test                2022-08-19</pre> </dd> 
 

</dl>
<p><b>--filter-major</b> would only show:</p>
<dl> 
 
<dd> <pre>* Gem       Current  Latest  Requested  Groups   Release Date
* hashie    1.2.0    3.4.6   = 1.2.0    default  2023-11-10</pre> </dd> 
 

</dl>
<p><b>--filter-minor</b> would only show:</p>
<dl> 
 
<dd> <pre>* Gem       Current  Latest  Requested  Groups  Release Date
* headless  2.2.3    2.3.1   = 2.2.3    test    2022-08-19</pre> </dd> 
 

</dl>
<p><b>--filter-patch</b> would only show:</p>
<dl> 
 
<dd> <pre>* Gem       Current  Latest  Requested  Groups              Release Date
* faker     1.6.5    1.6.6   ~&gt; 1.4     development, test   2024-02-05</pre> </dd> 
 

</dl>
<p>Filter options can be combined. <b>--filter-minor</b> and <b>--filter-patch</b> would show:</p>
<dl> 
 
<dd> <pre>* Gem       Current  Latest  Requested  Groups              Release Date
* faker     1.6.5    1.6.6   ~&gt; 1.4     development, test   2024-02-05</pre> </dd> 
 

</dl>
<p>Combining all three <b>filter</b> options would be the same result as providing none of them.</p>
