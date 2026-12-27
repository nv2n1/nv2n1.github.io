---
title: "Dpkg::Deps::OR(3)"
name: "dpkg-deps-or"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-deps-or/"
description: "Dpkg::Deps::OR – list of OR dependencies"
---

<p>Dpkg::Deps::OR – list of OR dependencies</p> <h2>DESCRIPTION</h2>
<p>This class represents a list of dependencies of which only one must be met for the dependency to be true. It inherits from Dpkg::Deps::Multiple.</p> <h2>METHODS</h2>
<dl> 
<dt>$dep-&gt;output([$fh])</dt> 
<dd>The <b>output()</b> method uses &quot; | &quot; to join the list of sub-dependencies.</dd> 
<dt>$dep-&gt;implies($other_dep)</dt> 
<dd>Returns 1 when $dep implies $other_dep. Returns 0 when $dep implies NOT($other_dep). Returns undef when there's no implication. $dep and $other_dep do not need to be of the same type.</dd> 
<dt>$dep-&gt;get_evaluation($facts)</dt> 
<dd>Evaluates the dependency given a list of installed packages and a list of virtual packages provided. These lists are part of the Dpkg::Deps::KnownFacts object given as parameters. <p>Returns 1 when it's true, 0 when it's false, undef when some information is lacking to conclude.</p> </dd> 
<dt>$dep-&gt;simplify_deps($facts, @assumed_deps)</dt> 
<dd>Simplifies the dependency as much as possible given the list of facts (see object Dpkg::Deps::KnownFacts) and a list of other dependencies that are known to be true.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
