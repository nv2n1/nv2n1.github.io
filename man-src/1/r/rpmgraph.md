---
title: "rpmgraph(1)"
name: "rpmgraph"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpmgraph/"
description: "rpmgraph – Generate an RPM Package Dependency Graph"
---

<p>rpmgraph – Generate an RPM Package Dependency Graph</p> <h2>SYNOPSIS</h2>
<pre><code>rpmgraph [options] PACKAGE_FILE ...</code></pre><h2>DESCRIPTION</h2>
<p><b>rpmgraph</b> reads <b>rpm</b> packages passed as arguments, sorts them as for installation with <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8), and produces a dependency graph on the standard output.</p>
<p>Nodes in the dependency graph are package names, and edges in the directed graph point to the parent of each node. The parent node is defined as the last predecessor of a package when partially ordered using the package dependencies as a relation. That means that the parent of a given package is the package's last prerequisite.</p>
<p>The output is in <b><a href="/docs/linux/man/1-dot/">dot</a></b>(1) directed graph format, and can be displayed or printed using the <b><a href="/docs/linux/man/1-dotty/">dotty</a></b>(1) graph editor from the <b>Graphviz</b> project.</p> <h2>ARGUMENTS</h2>
<p><i>PACKAGE_FILE</i></p>
<p>Either an <b>rpm</b> package or an <b>rpm-manifest</b>(5) file.</p> <h2>OPTIONS</h2>
<p>See <b>rpm-common</b>(8) for the options common to all rpm commands.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a nonzero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dot/">dot</a></b>(1), <b><a href="/docs/linux/man/1-dotty/">dotty</a></b>(1)</p>
<p><b>http://www.graphviz.org/</b></p>
