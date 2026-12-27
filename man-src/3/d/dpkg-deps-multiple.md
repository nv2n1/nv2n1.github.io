---
title: "Dpkg::Deps::Multiple(3)"
name: "dpkg-deps-multiple"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-deps-multiple/"
description: "Dpkg::Deps::Multiple – base module to represent multiple dependencies"
---

<p>Dpkg::Deps::Multiple – base module to represent multiple dependencies</p> <h2>DESCRIPTION</h2>
<p>The Dpkg::Deps::Multiple module provides objects implementing various types of dependencies. It is the base class for Dpkg::Deps::{AND,OR,Union}.</p> <h2>METHODS</h2>
<dl> 
<dt>$dep = Dpkg::Deps::Multiple-&gt;new(@deps);</dt> 
<dd>Creates a new object, with the list of dependencies in @deps.</dd> 
<dt>$dep-&gt;<b>reset()</b></dt> 
<dd>Clears any dependency information stored in $dep so that $dep-&gt;<b>is_empty()</b> returns true.</dd> 
<dt>$dep-&gt;add(@deps)</dt> 
<dd>Adds new dependency objects at the end of the list.</dd> 
<dt>$dep-&gt;<b>get_deps()</b></dt> 
<dd>Returns a list of sub-dependencies.</dd> 
<dt>$dep-&gt;<b>sort()</b></dt> 
<dd>Sorts alphabetically the internal list of dependencies.</dd> 
<dt>$dep-&gt;arch_is_concerned($arch)</dt> 
<dd>Returns true if at least one of the sub-dependencies apply to this architecture.</dd> 
<dt>$dep-&gt;reduce_arch($arch)</dt> 
<dd>Simplifies the dependencies to contain only information relevant to the given architecture. The non-relevant sub-dependencies are simply removed. <p>This trims off the architecture restriction list of Dpkg::Deps::Simple objects.</p> </dd> 
<dt>$dep-&gt;<b>has_arch_restriction()</b></dt> 
<dd>Returns the list of package names that have such a restriction.</dd> 
<dt>$dep-&gt;<b>profile_is_concerned()</b></dt> 
<dd>Returns true if at least one of the sub-dependencies apply to this profile.</dd> 
<dt>$dep-&gt;<b>reduce_profiles()</b></dt> 
<dd>Simplifies the dependencies to contain only information relevant to the given profile. The non-relevant sub-dependencies are simply removed. <p>This trims off the profile restriction list of Dpkg::Deps::Simple objects.</p> </dd> 
<dt>$dep-&gt;<b>is_empty()</b></dt> 
<dd>Returns true if the dependency is empty and doesn't contain any useful information. This is true when a (descendant of) Dpkg::Deps::Multiple contains an empty list of dependencies.</dd> 
<dt>$dep-&gt;merge_union($other_dep)</dt> 
<dd>This method is not meaningful for this object, and will always croak.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.02 (dpkg 1.17.10)</h3>
<p>New methods: Add $dep-&gt;<b>profile_is_concerned()</b> and $dep-&gt;<b>reduce_profiles()</b>.</p> <h3>Version 1.01 (dpkg 1.16.1)</h3>
<p>New method: Add $dep-&gt;<b>reset()</b>.</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
