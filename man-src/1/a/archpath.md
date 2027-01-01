---
title: "archpath(1)"
name: "archpath"
section: "1"
letter: "a"
url: "/docs/linux/man/1-archpath/"
description: "archpath – output arch (tla/Bazaar) archive names, with support for branches"
---

<p>archpath – output arch (tla/Bazaar) archive names, with support for branches</p> <h2>SYNOPSIS</h2>
<pre><code>archpath
archpath branch
archpath branch--version</code></pre><h2>DESCRIPTION</h2>
<p><b>archpath</b> is intended to be run in an arch (tla or Bazaar) working copy.</p>
<p>In its simplest usage, <b>archpath</b> with no parameters outputs the package name (archive/category--branch--version) associated with the working copy.</p>
<p>If a parameter is given, it may either be a branch--version, in which case <b>archpath</b> will output a corresponding package name in the current archive and category, or a plain branch name (without ‘--&quot;), in which case <b>archpath</b> will output a corresponding package name in the current archive and category and with the same version as the current working copy.</p>
<p>This is useful for branching. For example, if you're using Bazaar and you want to create a branch for a new feature, you might use a command like this:</p>
 <pre>baz branch $(archpath) $(archpath new-feature)
</pre> <p>Or if you want to tag your current code onto a ‘releases’ branch as version 1.0, you might use a command like this:</p>
 <pre>baz branch $(archpath) $(archpath releases--1.0)
</pre> <p>That's much easier than using ‘baz tree-version’ to look up the package name and manually modifying the result.</p> <h2>AUTHOR</h2>
<p><b>archpath</b> was written by Colin Watson &lt;cjwatson@debian.org&gt;. Like <b>archpath</b>, this manual page is released under the GNU General Public License, version 2 or later.</p>
