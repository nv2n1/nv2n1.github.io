---
title: "Dpkg::Deps::Simple(3)"
name: "dpkg-deps-simple"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-deps-simple/"
description: "Dpkg::Deps::Simple – represents a single dependency statement"
---

<p>Dpkg::Deps::Simple – represents a single dependency statement</p> <h2>DESCRIPTION</h2>
<p>This class represents a single dependency statement. It has several interesting properties:</p>
<dl> 
<dt>package</dt> 
<dd>The package name (can be undef if the dependency has not been initialized or if the simplification of the dependency lead to its removal).</dd> 
<dt>relation</dt> 
<dd>The relational operator: &quot;=&quot;, &quot;&lt;&lt;&quot;, &quot;&lt;=&quot;, &quot;&gt;=&quot; or &quot;&gt;&gt;&quot;. It can be undefined if the dependency had no version restriction. In that case the following field is also undefined.</dd> 
<dt>version</dt> 
<dd>The version.</dd> 
<dt>arches</dt> 
<dd>The list of architectures where this dependency is applicable. It is undefined when there's no restriction, otherwise it is an array ref. It can contain an exclusion list, in that case each architecture is prefixed with an exclamation mark.</dd> 
<dt>archqual</dt> 
<dd>The arch qualifier of the dependency (can be undef if there is none). In the dependency &quot;python:any (&gt;= 2.6)&quot;, the arch qualifier is &quot;any&quot;.</dd> 
<dt>restrictions</dt> 
<dd>The restrictions formula for this dependency. It is undefined when there is no restriction formula. Otherwise it is an array ref.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$dep = Dpkg::Deps::Simple-&gt;new([$dep[, %opts]]);</dt> 
<dd>Creates a new object. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>host_arch</b></dt> 
<dd>Sets the host architecture.</dd> 
<dt><b>build_arch</b></dt> 
<dd>Sets the build architecture.</dd> 
<dt><b>build_dep</b></dt> 
<dd>Specifies whether the parser should consider it a build dependency. Defaults to 0.</dd> 
<dt><b>tests_dep</b></dt> 
<dd>Specifies whether the parser should consider it a tests dependency. Defaults to 0. <p>This option implicitly (and forcibly) enables &quot;build_dep&quot; because test dependencies are based on build dependencies (since dpkg 1.22.1).</p> </dd>
</dl> 
<dl> 
<dt>$dep-&gt;<b>reset()</b></dt> 
<dd>Clears any dependency information stored in $dep so that $dep-&gt;<b>is_empty()</b> returns true.</dd> 
<dt>$dep-&gt;parse_string($dep_string)</dt> 
<dd>Parses the dependency string and modifies internal properties to match the parsed dependency.</dd> 
<dt>$dep-&gt;parse($fh, $desc)</dt> 
<dd>Parse a dependency line from a filehandle.</dd> 
<dt>$dep-&gt;load($filename)</dt> 
<dd>Parse a dependency line from $filename.</dd> 
<dt>$dep-&gt;output([$fh])</dt> 
 
<dt>&quot;$dep&quot;</dt> 
<dd>Returns a string representing the dependency. If $fh is set, it prints the string to the filehandle.</dd> 
<dt>$dep-&gt;save($filename)</dt> 
<dd>Save the dependency into the given $filename.</dd> 
<dt>$dep-&gt;implies($other_dep)</dt> 
<dd>Returns 1 when $dep implies $other_dep. Returns 0 when $dep implies NOT($other_dep). Returns undef when there is no implication. $dep and $other_dep do not need to be of the same type.</dd> 
<dt>$dep-&gt;<b>get_deps()</b></dt> 
<dd>Returns a list of sub-dependencies, which for this object it means it returns itself.</dd> 
<dt>$dep-&gt;<b>sort()</b></dt> 
<dd>This method is a no-op for this object.</dd> 
<dt>$dep-&gt;arch_is_concerned($arch)</dt> 
<dd>Returns true if the dependency applies to the indicated architecture.</dd> 
<dt>$dep-&gt;reduce_arch($arch)</dt> 
<dd>Simplifies the dependency to contain only information relevant to the given architecture. This object can be left empty after this operation. This trims off the architecture restriction list of these objects.</dd> 
<dt>$dep-&gt;<b>has_arch_restriction()</b></dt> 
<dd>Returns the package name if the dependency applies only to a subset of architectures.</dd> 
<dt>$dep-&gt;<b>profile_is_concerned()</b></dt> 
<dd>Returns true if the dependency applies to the indicated profile.</dd> 
<dt>$dep-&gt;<b>reduce_profiles()</b></dt> 
<dd>Simplifies the dependency to contain only information relevant to the given profile. This object can be left empty after this operation. This trims off the profile restriction list of this object.</dd> 
<dt>$dep-&gt;get_evaluation($facts)</dt> 
<dd>Evaluates the dependency given a list of installed packages and a list of virtual packages provided. These lists are part of the Dpkg::Deps::KnownFacts object given as parameters. <p>Returns 1 when it's true, 0 when it's false, undef when some information is lacking to conclude.</p> </dd> 
<dt>$dep-&gt;simplify_deps($facts, @assumed_deps)</dt> 
<dd>Simplifies the dependency as much as possible given the list of facts (see class Dpkg::Deps::KnownFacts) and a list of other dependencies that are known to be true.</dd> 
<dt>$dep-&gt;<b>is_empty()</b></dt> 
<dd>Returns true if the dependency is empty and doesn't contain any useful information. This is true when the object has not yet been initialized.</dd> 
<dt>$dep-&gt;merge_union($other_dep)</dt> 
<dd>Returns true if $dep could be modified to represent the union of both dependencies. Otherwise returns false.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.02 (dpkg 1.17.10)</h3>
<p>New methods: Add $dep-&gt;<b>profile_is_concerned()</b> and $dep-&gt;<b>reduce_profiles()</b>.</p> <h3>Version 1.01 (dpkg 1.16.1)</h3>
<p>New method: Add $dep-&gt;<b>reset()</b>.</p>
<p>New property: recognizes the arch qualifier &quot;any&quot; and stores it in the &quot;archqual&quot; property when present.</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
