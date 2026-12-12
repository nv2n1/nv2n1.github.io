---
title: "bundle-add2-7(1)"
name: "bundle-add2-7"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-add2-7/"
description: "bundle-add – Add gem to the Gemfile and run bundle install"
---

<p><code>bundle-add</code> &#8211; Add gem to the Gemfile and run bundle install </p>
<h2>Synopsis</h2>
<p><code>bundle add</code> <i>GEM_NAME</i> [--group=GROUP] [--version=VERSION] [--source=SOURCE] [--git=GIT] [--branch=BRANCH] [--skip-install] [--strict] [--optimistic]</p>
<h2>Description</h2>
<p>Adds the named gem to the Gemfile and run <code>bundle install</code>. <code>bundle install</code> can be avoided by using the flag <code>--skip-install</code>. </p>
<p> Example: </p>
<p> bundle add rails </p>
<p> bundle add rails --version &quot;&lt; 3.0, &gt; 1.1&quot; </p>
<p> bundle add rails --version &quot;~&gt; 5.0.0&quot; --source &quot;<a rel="nofollow" href="https://gems.example.com">https://gems.example.com</a>&quot; --group &quot;development&quot; </p>
<p> bundle add rails --skip-install </p>
<p> bundle add rails --group &quot;development, test&quot;</p>
<h2>Options</h2>
<dl>
<dt><code>--version</code>, <code>-v</code></dt>
<dd>Specify version requirements(s) for the added gem.</dd>
<dt><code>--group</code>, <code>-g</code></dt>
<dd>Specify the group(s) for the added gem. Multiple groups should be separated by commas.</dd>
<dt><code>--source</code>, , <code>-s</code></dt>
<dd>Specify the source for the added gem.</dd>
<dt><code>--git</code></dt>
<dd>Specify the git source for the added gem.</dd>
<dt><code>--branch</code></dt>
<dd>Specify the git branch for the added gem.</dd>
<dt><code>--skip-install</code></dt>
<dd>Adds the gem to the Gemfile but does not install it.</dd>
<dt><code>--optimistic</code></dt>
<dd>Adds optimistic declaration of version</dd>
<dt><code>--strict</code></dt>
<dd>Adds strict declaration of version </dd>
</dl>
