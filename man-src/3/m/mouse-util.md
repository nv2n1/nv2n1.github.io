---
title: "Mouse::Util(3)"
name: "mouse-util"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mouse-util/"
description: "Mouse::Util – Utilities for working with Mouse classes"
---

<p>Mouse::Util – Utilities for working with Mouse classes</p> <h2>VERSION</h2>
<p>This document describes Mouse version v2.6.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mouse::Util; # turns on strict and warnings</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a set of utility functions. Many of these functions are intended for use in Mouse itself or MouseX modules, but some of them may be useful for use in your own code.</p> <h2>IMPLEMENTATIONS FOR</h2> <h3>Moose::Util functions</h3>
<p>The following functions are exportable.</p>
<p><i>find_meta($class_or_obj)</i><i></i></p>
<p>The same as Mouse::Util::class_of().</p>
<p><i>&quot;does_role($class_or_obj, $role_or_obj)&quot;</i><i></i></p>
<p><i>&quot;resolve_metaclass_alias($category, $name, %options)&quot;</i><i></i></p>
<p><i>&quot;apply_all_roles($applicant, @roles)&quot;</i><i></i></p>
<p><i>english_listi(@items)</i><i></i></p> <h3>Class::MOP functions</h3>
<p>The following functions are not exportable.</p>
<p><i>&quot;Mouse::Util::is_class_loaded($classname) -&gt; Bool&quot;</i><i></i></p>
<p>Returns whether <i>$classname</i><i></i> is actually loaded or not. It uses a heuristic which involves checking for the existence of $VERSION, @ISA, and any locally-defined method.</p>
<p><i>&quot;Mouse::Util::load_class($classname) -&gt; ClassName&quot;</i><i></i></p>
<p>This will load a given <i>$classname</i><i></i> (or die if it is not loadable). This function can be used in place of tricks like &quot;eval &quot;use $module ()&quot;&quot; or using &quot;require&quot;.</p>
<p><i>&quot;Mouse::Util::class_of($classname_or_object) -&gt; MetaClass&quot;</i><i></i></p>
<p><i>&quot;Mouse::Util::get_metaclass_by_name($classname) -&gt; MetaClass&quot;</i><i></i></p>
<p><i>&quot;Mouse::Util::get_all_metaclass_instances() -&gt; (MetaClasses)&quot;</i><i></i></p>
<p><i>&quot;Mouse::Util::get_all_metaclass_names() -&gt; (ClassNames)&quot;</i><i></i></p> <h3>mro (or MRO::Compat)</h3>
<p><i>&quot;get_linear_isa&quot;</i><i></i></p> <h3>Sub::Identify</h3>
<p><i>&quot;get_code_info&quot;</i><i></i></p> <h2>Mouse specific utilities</h2>
<p><i>&quot;not_supported&quot;</i><i></i></p>
<p><i>&quot;get_code_package&quot;</i><i></i></p>
<p><i>&quot;get_code_ref&quot;</i><i></i></p> <h2>SEE ALSO</h2>
<p>Moose::Util</p>
<p>Class::MOP</p>
<p>Sub::Identify</p>
<p>mro</p>
<p>MRO::Compat</p>
