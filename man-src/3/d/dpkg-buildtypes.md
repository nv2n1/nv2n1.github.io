---
title: "Dpkg::BuildTypes(3)"
name: "dpkg-buildtypes"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-buildtypes/"
description: "Dpkg::BuildTypes – track build types"
---

<p>Dpkg::BuildTypes – track build types</p> <h2>DESCRIPTION</h2>
<p>The Dpkg::BuildTypes module is used by various tools to track and decide what artifacts need to be built.</p>
<p>The build types are bit constants that are exported by default. Multiple types can be ORed.</p>
<p><b>Note</b>: This is a private module, its API can change at any time.</p> <h2>CONSTANTS</h2>
<dl> 
<dt>BUILD_DEFAULT</dt> 
<dd>This build is the default.</dd> 
<dt>BUILD_SOURCE</dt> 
<dd>This build includes source artifacts.</dd> 
<dt>BUILD_ARCH_DEP</dt> 
<dd>This build includes architecture dependent binary artifacts.</dd> 
<dt>BUILD_ARCH_INDEP</dt> 
<dd>This build includes architecture independent binary artifacts.</dd> 
<dt>BUILD_BINARY</dt> 
<dd>This build includes binary artifacts.</dd> 
<dt>BUILD_FULL</dt> 
<dd>This build includes source and binary artifacts.</dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt>build_has_any($bits)</dt> 
<dd>Return a boolean indicating whether the current build type has any of the specified $bits.</dd> 
<dt>build_has_all($bits)</dt> 
<dd>Return a boolean indicating whether the current build type has all the specified $bits.</dd> 
<dt>build_has_none($bits)</dt> 
<dd>Return a boolean indicating whether the current build type has none of the specified $bits.</dd> 
<dt>build_is($bits)</dt> 
<dd>Return a boolean indicating whether the current build type is the specified set of $bits.</dd> 
<dt>set_build_type($build_type, $build_option, %opts)</dt> 
<dd>Set the current build type to $build_type, which was specified via the $build_option command-line option. <p>The function will check and abort on incompatible build type assignments, this behavior can be disabled by using the boolean option &quot;no_check&quot;.</p> </dd> 
<dt>set_build_type_from_options($build_types, $build_option, %opts)</dt> 
<dd>Set the current build type from a list of comma-separated build type components. <p>The function will check and abort on incompatible build type assignments, this behavior can be disabled by using the boolean option &quot;no_check&quot;.</p> </dd> 
<dt>set_build_type_from_targets($build_targets, $build_option, %opts)</dt> 
<dd>Set the current build type from a list of comma-separated build target components. <p>The function will check and abort on incompatible build type assignments, this behavior can be disabled by using the boolean option &quot;no_check&quot;.</p> </dd> 
<dt><b>get_build_options_from_type()</b></dt> 
<dd>Get the current build type as a set of comma-separated string options.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 0.xx</h3>
<p>This is a private module.</p>
