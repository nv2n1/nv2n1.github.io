---
title: "shape_stdrul(7)"
name: "shape_stdrul"
section: "7"
letter: "s"
url: "/docs/linux/man/7-shape_stdrul/"
description: "shape_stdrul – shapeTools RMS general version selection rules"
---

<p>shape_stdrul – shapeTools RMS general version selection rules</p> <h2>DESCRIPTION</h2>
<p>The shape release management system requires a set of standard version selection rules to be accessible project wide. These are defined in the <i>stdrules</i> file, which is to be included into the Shapefiles of any part of the system controlled by the shapeTools release management system. Version selection rules drive the binding of component names in the Shapefile to specific versions during a build or release process (or better: any process performed by invocation of shape(1) ). Some functions of shape_RMS allow definition of the version binding rule being active by defining the VERSIONS macro on the command line. This may be set to any of the rule names listed below.</p>
<p>If you want to introduce new version selection rules for project wide use, you may add them to the stdrules file. You should be very careful, when altering this file. Do not remove any of the rules defined in the original version of stdrules (as it comes from the shapeTools distribution tape) because these are essential for the release management system. When altering one of the original selection rules, you should be very concious of what you are doing, as you may affect the operationality of shape RMS. For a description of the syntax of rule definitions, see the shape(1) manual.</p>
<p>The standard version selection rules are:</p>
<dl> 
<dt>most_recent</dt> 
<dd>For each component select a busy version if available, the most recent saved version otherwise.</dd> 
<dt>last_proposed</dt> 
<dd>Use the last proposed version of each component. This rule fails, if no proposed version is available</dd> 
<dt>last_released</dt> 
<dd>Select versions from the last generated release.</dd> 
<dt>last_prereleased</dt> 
<dd>Select versions from the last generated prerelease.</dd> 
<dt>recent_release</dt> 
<dd>Select versions included in the last release or prerelease, whichever is newer.</dd> 
<dt>from_release</dt> 
<dd>Select versions from a specific release or prerelease. When using this rule the value of the macro <i>RELEASENAME</i> has to be set to the name of the desired (pre)release.</dd> 
<dt>extern</dt> 
<dd>Always select a busy version (a regular UNIX file). This rule should be applied to all extern components that are not under control of the shapeTools version control system.</dd>
</dl> <h2>FILES</h2>
<p>$(SHAPELIBPATH)/stdrules</p> <h2>SEE ALSO</h2>
<p>shape_RMS(1), shape(1)</p>
