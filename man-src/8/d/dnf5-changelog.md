---
title: "dnf5-changelog(8)"
name: "dnf5-changelog"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-changelog/"
description: "dnf5-changelog – Changelog Command"
---

<p>dnf5-changelog – Changelog Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 changelog [options] [&lt;package-spec-NI&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Show package changelogs.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--since=&lt;YYYY-MM-DD&gt;</b></b></dt> 
<dd> <pre>Show only changelog entries since <b>YYYY-MM-DD 00:00:00 UTC</b>.</pre>  </dd> 
<dt><b><b>--count=VALUE</b></b></dt> 
<dd> <pre>Limit the number of changelog entries shown per package to <b>VALUE</b>.</pre>  </dd> 
<dt><b><b>--upgrades</b></b></dt> 
<dd> <pre>Show only new changelog entries for packages that provide upgrades for already installed packages.</pre>  </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 changelog --since=2023-04-01</b></b></dt> 
<dd> <pre>Display changelog entries since April 1, 2023 for all packages.</pre>  </dd> 
<dt><b><b>dnf5 changelog --count=5 bash</b></b></dt> 
<dd> <pre>Display the 3 latest changelogs for the <b>bash</b> package.</pre>  </dd>
</dl><h2>SEE ALSO</h2> <pre><b>dnf5-specs(7)</b>, Patterns specification</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
