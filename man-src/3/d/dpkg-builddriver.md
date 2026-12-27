---
title: "Dpkg::BuildDriver(3)"
name: "dpkg-builddriver"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-builddriver/"
description: "Dpkg::BuildDriver – drive the build of a Debian package"
---

<p>Dpkg::BuildDriver – drive the build of a Debian package</p> <h2>DESCRIPTION</h2>
<p>This class is used by dpkg-buildpackage to drive the build of a Debian package.</p>
<p><b>Note</b>: This is a private module, its API can change at any time.</p> <h2>METHODS</h2>
<dl> 
<dt>$bd = Dpkg::BuildDriver-&gt;new(%opts)</dt> 
<dd>Create a new Dpkg::BuildDriver object. It will load a build driver module as requested in the <b>Build-Drivers</b> field in the $opts{ctrl} Dpkg::Control::Info object or if not present, it will fall back to load the default <b>debian-rules</b> driver. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>ctrl</b> (required)</dt> 
<dd>A Dpkg::Control::Info object.</dd> 
<dt><b>root_cmd</b></dt> 
<dd>A string with the gain-root-command to use when needing to execute a command with root-like rights. If needed and unset, it will default to fakeroot if it is available or the module will error out.</dd> 
<dt><b>as_root</b></dt> 
<dd>A boolean to force <i>debian/rules</i> target calls as root-like, even if they would normally not require to be executed as root-like. This option is applied to all targets globally. <p><b>Note</b>: This option is only relevant for drivers that use <i>debian/rules</i>.</p> </dd> 
<dt><b>debian_rules</b></dt> 
<dd>An array containing the command to execute the <i>debian/rules</i> file and any additional arguments. It defaults to <b>debian/rules</b>. <p><b>Note</b>: This option is only relevant for drivers that use <i>debian/rules</i>.</p> </dd> 
<dt><b>rrr_override</b></dt> 
<dd>A string that overrides the <b>Rules-Requires-Root</b> field value. <p><b>Note</b>: This option is only relevant for drivers that use <i>debian/rules</i>.</p> </dd>
</dl> 
<dl> 
<dt>$bd-&gt;<b>pre_check()</b></dt> 
<dd>Perform build driver specific checks, before anything else. <p>This will run after the <b>init</b> hook, and before &quot;dpkg-source --before-build&quot;.</p> <p><b>Note</b>: This is an optional method that can be omitted from the driver implementation.</p> </dd> 
<dt>$bool = $bd-&gt;need_build_task($build_task, binary_task)</dt> 
<dd>Returns whether we need to use the build task. <p><b>Note</b>: This method is needed as long as we support building as root-like. Once that is not needed this method will be deprecated.</p> </dd> 
<dt>$bd-&gt;run_build_task($build_task, $binary_task)</dt> 
<dd>Executes the build task for the build. <p><b>Note</b>: This is an optional method needed as long as we support building as root-like. Once that is not needed this method will be deprecated.</p> </dd> 
<dt>$bd-&gt;run_task($task)</dt> 
<dd>Executes the given task for the build.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 0.xx</h3>
<p>This is a private module.</p>
