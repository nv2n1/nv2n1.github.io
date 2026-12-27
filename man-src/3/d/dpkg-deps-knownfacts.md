---
title: "Dpkg::Deps::KnownFacts(3)"
name: "dpkg-deps-knownfacts"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-deps-knownfacts/"
description: "Dpkg::Deps::KnownFacts – list of installed real and virtual packages"
---

<p>Dpkg::Deps::KnownFacts – list of installed real and virtual packages</p> <h2>DESCRIPTION</h2>
<p>This class represents a list of installed packages and a list of virtual packages provided (by the set of installed packages).</p> <h2>METHODS</h2>
<dl> 
<dt>$facts = Dpkg::Deps::KnownFacts-&gt;<b>new()</b>;</dt> 
<dd>Creates a new object.</dd> 
<dt>$facts-&gt;add_installed_package($package, $version, $arch, $multiarch)</dt> 
<dd>Records that the given version of the package is installed. If $version/$arch is undefined we know that the package is installed but we don't know which version/architecture it is. $multiarch is the Multi-Arch field of the package. If $multiarch is undef, it will be equivalent to &quot;Multi-Arch: no&quot;. <p>Note that $multiarch is only used if $arch is provided.</p> </dd> 
<dt>$facts-&gt;add_provided_package($virtual, $relation, $version, $by)</dt> 
<dd>Records that the &quot;$by&quot; package provides the $virtual package. $relation and $version correspond to the associated relation given in the Provides field (if present).</dd> 
<dt>$facts-&gt;<b>evaluate_simple_dep()</b></dt> 
<dd>This method is private and should not be used except from within Dpkg::Deps.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 2.00 (dpkg 1.20.0)</h3>
<p>Remove method: $facts-&gt;<b>check_package()</b>.</p> <h3>Version 1.01 (dpkg 1.16.1)</h3>
<p>New option: $facts-&gt;<b>add_installed_package()</b> now accepts 2 supplementary parameters ($arch and $multiarch).</p>
<p>Deprecated method: $facts-&gt;<b>check_package()</b> is obsolete, it should not have been part of the public API.</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
