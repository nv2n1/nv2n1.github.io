---
title: "Dpkg::BuildProfiles(3)"
name: "dpkg-buildprofiles"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-buildprofiles/"
description: "Dpkg::BuildProfiles – handle build profiles"
---

<p>Dpkg::BuildProfiles – handle build profiles</p> <h2>DESCRIPTION</h2>
<p>The Dpkg::BuildProfiles module provides functions to handle the build profiles.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>@profiles = <b>get_build_profiles()</b></dt> 
<dd>Get an array with the currently active build profiles, taken from the environment variable <b>DEB_BUILD_PROFILES</b>.</dd> 
<dt>set_build_profiles(@profiles)</dt> 
<dd>Set @profiles as the current active build profiles, by setting the environment variable <b>DEB_BUILD_PROFILES</b>.</dd> 
<dt>$bool = build_profile_is_invalid($string)</dt> 
<dd>Validate a build profile formula.</dd> 
<dt>@profiles = parse_build_profiles($string)</dt> 
<dd>Parses a build profiles specification, into an array of array references. <p>It will die on invalid syntax.</p> </dd> 
<dt>evaluate_restriction_formula(\@formula, \@profiles)</dt> 
<dd>Evaluate whether a restriction formula of the form &quot;&lt;foo bar&gt; &lt;baz&gt;&quot;, given as a nested array, is true or false, given the array of enabled build profiles.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.01 (dpkg 1.23.0)</h3>
<p>New functions: <b>build_profile_is_invalid()</b>.</p> <h3>Version 1.00 (dpkg 1.17.17)</h3>
<p>Mark the module as public.</p>
