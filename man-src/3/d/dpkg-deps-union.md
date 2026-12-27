---
title: "Dpkg::Deps::Union(3)"
name: "dpkg-deps-union"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-deps-union/"
description: "Dpkg::Deps::Union – list of unrelated dependencies"
---

<p>Dpkg::Deps::Union – list of unrelated dependencies</p> <h2>DESCRIPTION</h2>
<p>This class represents a list of relationships. It inherits from Dpkg::Deps::Multiple.</p> <h2>METHODS</h2>
<dl> 
<dt>$dep-&gt;output([$fh])</dt> 
<dd>The <b>output()</b> method uses &quot;, &quot; to join the list of relationships.</dd> 
<dt>$dep-&gt;implies($other_dep)</dt> 
 
<dt>$dep-&gt;get_evaluation($other_dep)</dt> 
<dd>These methods are not meaningful for this object and always return undef.</dd> 
<dt>$dep-&gt;simplify_deps($facts)</dt> 
<dd>The simplification is done to generate an union of all the relationships. It uses $simple_dep-&gt;merge_union($other_dep) to get its job done.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
