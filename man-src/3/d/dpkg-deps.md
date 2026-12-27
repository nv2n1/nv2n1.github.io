---
title: "Dpkg::Deps(3)"
name: "dpkg-deps"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-deps/"
description: "Dpkg::Deps – parse and manipulate dependencies of Debian packages"
---

<p>Dpkg::Deps – parse and manipulate dependencies of Debian packages</p> <h2>DESCRIPTION</h2>
<p>The Dpkg::Deps module provides classes implementing various types of dependencies.</p>
<p>The most important function is <b>deps_parse()</b>, it turns a dependency line in a set of Dpkg::Deps::{Simple,AND,OR,Union} objects depending on the case.</p> <h2>FUNCTIONS</h2>
<p>All the deps_* functions are exported by default.</p>
<dl> 
<dt>deps_eval_implication($rel_p, $v_p, $rel_q, $v_q)</dt> 
<dd>($rel_p, $v_p) and ($rel_q, $v_q) express two dependencies as (relation, version). The relation variable can have the following values that are exported by Dpkg::Version: REL_EQ, REL_LT, REL_LE, REL_GT, REL_GT. <p>This functions returns 1 if the &quot;p&quot; dependency implies the &quot;q&quot; dependency. It returns 0 if the &quot;p&quot; dependency implies that &quot;q&quot; is not satisfied. It returns undef when there's no implication.</p> <p>The $v_p and $v_q parameter should be Dpkg::Version objects.</p> </dd> 
<dt>$dep = deps_concat(@dep_list)</dt> 
<dd>This function concatenates multiple dependency lines into a single line, joining them with &quot;, &quot; if appropriate, and always returning a valid string.</dd> 
<dt>$dep = deps_parse($line, %opts)</dt> 
<dd>This function parses the dependency line and returns an object, either a Dpkg::Deps::AND or a Dpkg::Deps::Union. Various options can alter the behavior of that function.</dd>
</dl> <dl> 
<dt>use_arch (defaults to 1)</dt> 
<dd>Take into account the architecture restriction part of the dependencies. Set to 0 to completely ignore that information.</dd> 
<dt>host_arch (defaults to the current architecture)</dt> 
<dd>Define the host architecture. By default it uses <b>Dpkg::Arch::get_host_arch()</b> to identify the proper architecture.</dd> 
<dt>build_arch (defaults to the current architecture)</dt> 
<dd>Define the build architecture. By default it uses <b>Dpkg::Arch::get_build_arch()</b> to identify the proper architecture.</dd> 
<dt>reduce_arch (defaults to 0)</dt> 
<dd>If set to 1, ignore dependencies that do not concern the current host architecture. This implicitly strips off the architecture restriction list so that the resulting dependencies are directly applicable to the current architecture.</dd> 
<dt>use_profiles (defaults to 1)</dt> 
<dd>Take into account the profile restriction part of the dependencies. Set to 0 to completely ignore that information.</dd> 
<dt>build_profiles (defaults to no profile)</dt> 
<dd>Define the active build profiles. By default no profile is defined.</dd> 
<dt>reduce_profiles (defaults to 0)</dt> 
<dd>If set to 1, ignore dependencies that do not concern the current build profile. This implicitly strips off the profile restriction formula so that the resulting dependencies are directly applicable to the current profiles.</dd> 
<dt>reduce_restrictions (defaults to 0)</dt> 
<dd>If set to 1, ignore dependencies that do not concern the current set of restrictions. This implicitly strips off any architecture restriction list or restriction formula so that the resulting dependencies are directly applicable to the current restriction. This currently implies &quot;reduce_arch&quot; and &quot;reduce_profiles&quot;, and overrides them if set.</dd> 
<dt>union (defaults to 0)</dt> 
<dd>If set to 1, returns a Dpkg::Deps::Union instead of a Dpkg::Deps::AND. Use this when parsing non-dependency fields like Conflicts.</dd> 
<dt>virtual (defaults to 0)</dt> 
<dd>If set to 1, allow only virtual package version relations, that is none, or &quot;=&quot;. This should be set whenever working with Provides fields.</dd> 
<dt>build_dep (defaults to 0)</dt> 
<dd>If set to 1, allow build-dep only arch qualifiers, that is &quot;:native&quot;. This should be set whenever working with build-deps.</dd> 
<dt>tests_dep (defaults to 0)</dt> 
<dd>If set to 1, allow tests-specific package names in dependencies, that is &quot;@&quot; and &quot;@builddeps@&quot; (since dpkg 1.18.7). This should be set whenever working with dependency fields from <i>debian/tests/control</i>. <p>This option implicitly (and forcibly) enables &quot;build_dep&quot; because test dependencies are based on build dependencies (since dpkg 1.22.1).</p> </dd>
</dl> 
<dl> 
<dt>$bool = deps_iterate($deps, $callback_func)</dt> 
<dd>This function visits all elements of the dependency object, calling the callback function for each element. <p>The callback function is expected to return true when everything is fine, or false if something went wrong, in which case the iteration will stop.</p> <p>Return the same value as the callback function.</p> </dd> 
<dt>deps_compare($a, $b)</dt> 
<dd>Implements a comparison operator between two dependency objects. This function is mainly used to implement the <b>sort()</b> method.</dd>
</dl> <h2>CLASSES - Dpkg::Deps::*</h2>
<p>There are several kind of dependencies. A Dpkg::Deps::Simple dependency represents a single dependency statement (it relates to one package only). Dpkg::Deps::Multiple dependencies are built on top of this class and combine several dependencies in different manners. Dpkg::Deps::AND represents the logical &quot;AND&quot; between dependencies while Dpkg::Deps::OR represents the logical &quot;OR&quot;. Dpkg::Deps::Multiple objects can contain Dpkg::Deps::Simple object as well as other Dpkg::Deps::Multiple objects.</p>
<p>In practice, the code is only meant to handle the realistic cases which, given Debian's dependencies structure, imply those restrictions: AND can contain Simple or OR objects, OR can only contain Simple objects.</p>
<p>Dpkg::Deps::KnownFacts is a special class that is used while evaluating dependencies and while trying to simplify them. It represents a set of installed packages along with the virtual packages that they might provide.</p> <h2>CHANGES</h2> <h3>Version 1.07 (dpkg 1.20.0)</h3>
<p>New option: Add virtual option to <b>deps_parse()</b>.</p> <h3>Version 1.06 (dpkg 1.18.7; module version bumped on dpkg 1.18.24)</h3>
<p>New option: Add tests_dep option to <b>deps_parse()</b>.</p> <h3>Version 1.05 (dpkg 1.17.14)</h3>
<p>New function: <b>deps_iterate()</b>.</p> <h3>Version 1.04 (dpkg 1.17.10)</h3>
<p>New options: Add use_profiles, build_profiles, reduce_profiles and reduce_restrictions to <b>deps_parse()</b>.</p> <h3>Version 1.03 (dpkg 1.17.0)</h3>
<p>New option: Add build_arch option to <b>deps_parse()</b>.</p> <h3>Version 1.02 (dpkg 1.17.0)</h3>
<p>New function: <b>deps_concat()</b></p> <h3>Version 1.01 (dpkg 1.16.1)</h3>
<p>&lt;Used to document changes to Dpkg::Deps::* modules before they were split.&gt;</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
