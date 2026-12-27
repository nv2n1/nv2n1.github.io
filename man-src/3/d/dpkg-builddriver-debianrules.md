---
title: "Dpkg::BuildDriver::DebianRules(3)"
name: "dpkg-builddriver-debianrules"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-builddriver-debianrules/"
description: "Dpkg::BuildDriver::DebianRules – build a Debian package using debian/rules"
---

<p>Dpkg::BuildDriver::DebianRules – build a Debian package using debian/rules</p> <h2>DESCRIPTION</h2>
<p>This class is used by dpkg-buildpackage to drive the build of a Debian package, using <i>debian/rules</i>.</p>
<p><b>Note</b>: This is a private module, its API can change at any time.</p> <h2>METHODS</h2>
<dl> 
<dt>$bd = Dpkg::BuildDriver::DebianRules-&gt;new(%opts)</dt> 
<dd>Create a new Dpkg::BuildDriver::DebianRules object. <p>Supports or requires the same Dpkg::BuildDriver-&gt;<b>new()</b> options.</p> </dd> 
<dt>$bd-&gt;<b>pre_check()</b></dt> 
<dd>Perform build driver specific checks, before anything else. <p>This checks whether the <i>debian/rules</i> file is executable, and if not then make it so.</p> </dd> 
<dt>$bool = $bd-&gt;need_build_task($build_task, $binary_task)</dt> 
<dd>Returns whether we need to use the build task. <p><b>Note</b>: This method is needed as long as we support building as root-like. Once that is not needed this method will be deprecated.</p> </dd> 
<dt>$bd-&gt;run_build_task($build_task, $binary_task)</dt> 
<dd>Executes the build task for the build. <p><b>Note</b>: This method is needed as long as we support building as root-like. Once that is not needed this method will be deprecated.</p> </dd> 
<dt>$bd-&gt;run_task($task)</dt> 
<dd>Executes the given task for the build.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 0.xx</h3>
<p>This is a private module.</p>
