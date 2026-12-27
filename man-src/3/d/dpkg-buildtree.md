---
title: "Dpkg::BuildTree(3)"
name: "dpkg-buildtree"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-buildtree/"
description: "Dpkg::BuildTree – handle build tree actions"
---

<p>Dpkg::BuildTree – handle build tree actions</p> <h2>DESCRIPTION</h2>
<p>The Dpkg::BuildTree module provides functions to handle build tree actions.</p>
<p><b>Note</b>: This is a private module, its API can change at any time.</p> <h2>METHODS</h2>
<dl> 
<dt>$bt = Dpkg::BuildTree-&gt;new(%opts)</dt> 
<dd>Create a new Dpkg::BuildTree object. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>dir</b></dt> 
<dd>The build tree directory. If not specified, it assumes the current working directory.</dd>
</dl> 
<dl> 
<dt>$bt-&gt;<b>clean()</b></dt> 
<dd>Clean the build tree, by removing any dpkg generated artifacts.</dd> 
<dt>$bt-&gt;<b>needs_root()</b></dt> 
<dd>Check whether the build tree needs root to build.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 0.xx</h3>
<p>This is a private module.</p>
