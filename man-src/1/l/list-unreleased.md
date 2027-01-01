---
title: "list-unreleased(1)"
name: "list-unreleased"
section: "1"
letter: "l"
url: "/docs/linux/man/1-list-unreleased/"
description: "list-unreleased – display UNRELEASED packages"
---

<p>list-unreleased – display UNRELEASED packages</p> <h2>SYNOPSIS</h2>
<pre><code>list-unreleased [arg ...] [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>Searches for packages whose changelogs indicate there are pending changes (UNRELEASED) and either lists them or displays the relevant changelog entry.</p>
<p>By default it searches for packages under the current directory. If a path is specified it will look for packages under that directory instead.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Display pending changes.</dd> 
<dt><b>-R</b></dt> 
<dd>Don't recurse into subdirectories looking for packages.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>debchange</b>(1)</p> <h2>AUTHOR</h2>
<p><b>list-unreleased</b> was written by Frans Pop &lt;elendil@planet.nl&gt;. This manual page was written by Joey Hess &lt;joeyh@debian.org&gt;.</p>
