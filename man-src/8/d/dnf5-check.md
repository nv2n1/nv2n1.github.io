---
title: "dnf5-check(8)"
name: "dnf5-check"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-check/"
description: "dnf5-check – Check Command"
---

<p>dnf5-check – Check Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 check [options]</code></pre><h2>DESCRIPTION</h2>
<p>Checks the local packagedb and produces information on any problems it finds. The set of checks performed can be specified with options.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--dependencies</b></b></dt> 
<dd> <pre>Show missing dependencies and conflicts.</pre>  </dd> 
<dt><b><b>--duplicates</b></b></dt> 
<dd> <pre>Show duplicated packages.</pre>  </dd> 
<dt><b><b>--obsoleted</b></b></dt> 
<dd> <pre>Show obsoleted packages.</pre>  </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 check</b></b></dt> 
<dd> <pre>Show all problems.</pre>  </dd> 
<dt><b><b>dnf5 check --dependencies --obsoleted</b></b></dt> 
<dd> <pre>Show missing dependencies, conflicts and obsoleted packages.</pre>  </dd>
</dl><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
