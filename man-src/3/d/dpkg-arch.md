---
title: "Dpkg::Arch(3)"
name: "dpkg-arch"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-arch/"
description: "Dpkg::Arch – handle architectures"
---

<p>Dpkg::Arch – handle architectures</p> <h2>DESCRIPTION</h2>
<p>The Dpkg::Arch module provides functions to handle Debian architectures, wildcards, and mapping from and to GNU triplets.</p>
<p>No symbols are exported by default. The :all tag can be used to import all symbols. The :getters, :parsers, :mappers and :operators tags can be used to import specific symbol subsets.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$arch = <b>get_raw_build_arch()</b></dt> 
<dd>Get the raw build Debian architecture, without taking into account variables from the environment.</dd> 
<dt>$arch = <b>get_build_arch()</b></dt> 
<dd>Get the build Debian architecture, using DEB_BUILD_ARCH from the environment if available.</dd> 
<dt>$arch = <b>get_raw_host_arch()</b></dt> 
<dd>Get the raw host Debian architecture, without taking into account variables from the environment.</dd> 
<dt>$arch = <b>get_host_arch()</b></dt> 
<dd>Get the host Debian architecture, using DEB_HOST_ARCH from the environment if available.</dd> 
<dt>@arch_list = <b>get_valid_arches()</b></dt> 
<dd>Get an array with all currently known Debian architectures.</dd> 
<dt>$multiarch = gnutriplet_to_multiarch($gnutriplet)</dt> 
<dd>Map a GNU triplet into a Debian multiarch triplet.</dd> 
<dt>$multiarch = debarch_to_multiarch($arch)</dt> 
<dd>Map a Debian architecture into a Debian multiarch triplet.</dd> 
<dt>$gnutriplet = debarch_to_gnutriplet($arch)</dt> 
<dd>Map a Debian architecture into a GNU triplet.</dd> 
<dt>$arch = gnutriplet_to_debarch($gnutriplet)</dt> 
<dd>Map a GNU triplet into a Debian architecture.</dd> 
<dt>$bool = debarch_eq($arch_a, $arch_b)</dt> 
<dd>Evaluate the equality of a Debian architecture, by comparing with another Debian architecture. No wildcard matching is performed.</dd> 
<dt>$bool = debarch_is($arch, $arch_wildcard)</dt> 
<dd>Evaluate the identity of a Debian architecture, by matching with an architecture wildcard.</dd> 
<dt>$bool = debarch_is_wildcard($arch)</dt> 
<dd>Evaluate whether a Debian architecture is an architecture wildcard.</dd> 
<dt>$bool = debarch_is_invalid($arch, %opts)</dt> 
<dd>Validate an architecture name. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>positive</b></dt> 
<dd>If set to a true value, only positive architectures will be accepted, otherwise negated architectures are allowed.</dd>
</dl> 
<dl> 
<dt>$bool = debarch_is_illegal($arch, %opts)</dt> 
<dd>This is a deprecated alias for debarch_is_invalid.</dd> 
<dt>$bool = debarch_is_concerned($arch, @arches)</dt> 
<dd>Evaluate whether a Debian architecture applies to the list of architecture restrictions, as usually found in dependencies inside square brackets.</dd> 
<dt>@array = debarch_list_parse($arch_list, %opts)</dt> 
<dd>Parse an architecture list. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>positive</b></dt> 
<dd>If set to a true value, only positive architectures will be accepted, otherwise negated architectures are allowed.</dd>
</dl>  <h2>CHANGES</h2> <h3>Version 1.04 (dpkg 1.23.0)</h3>
<p>New functions: <b>debarch_is_invalid()</b>.</p>
<p>Deprecated functions: <b>debarch_is_illegal()</b>.</p> <h3>Version 1.03 (dpkg 1.19.1)</h3>
<p>New argument: Accept a &quot;positive&quot; option in <b>debarch_is_illegal()</b> and <b>debarch_list_parse()</b>.</p> <h3>Version 1.02 (dpkg 1.18.19)</h3>
<p>New import tags: &quot;:all&quot;, &quot;:getters&quot;, &quot;:parsers&quot;, &quot;:mappers&quot;, &quot;:operators&quot;.</p> <h3>Version 1.01 (dpkg 1.18.5)</h3>
<p>New functions: <b>debarch_is_illegal()</b>, <b>debarch_list_parse()</b>.</p> <h3>Version 1.00 (dpkg 1.18.2)</h3>
<p>Mark the module as public.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg-architecture/">dpkg-architecture</a></b>(1).</p>
