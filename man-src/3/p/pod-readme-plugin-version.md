---
title: "Pod::Readme::Plugin::version(3)"
name: "pod-readme-plugin-version"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-readme-plugin-version/"
description: "Pod::Readme::Plugin::version – Include version in README"
---

<p>Pod::Readme::Plugin::version – Include version in README</p> <h2>SYNOPSIS</h2>
<pre><code>  =for readme plugin version</code></pre><h2>DESCRIPTION</h2>
<p>This is a plugin for Pod::Readme that includes the release version.</p> <h2>ARGUMENTS</h2> <h3>&quot;file&quot;</h3>
<pre>  =for readme plugin version file='lib/My/App.pm'
</pre>
<p>By default, it will extract the version from the same file that the <i>README</i> is being extracted from. If this is a different file, then it should be specified.</p> <h3>&quot;title&quot;</h3>
<pre>  =for readme plugin version title='VERSION'
</pre>
<p>This argument allows you to change the title of the heading.</p>
