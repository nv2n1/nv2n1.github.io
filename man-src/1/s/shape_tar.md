---
title: "shape_tar(1)"
name: "shape_tar"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shape_tar/"
description: "shape_tar – shapeTools RMS bundle up subsystem in a tar or shar archive"
---

<p>shape_tar – shapeTools RMS bundle up subsystem in a tar or shar archive</p> <h2>SYNOPSIS</h2>
<p>shape tar [VERSIONS=&lt;version_selection_rule&gt;] [ARCHIVE=&lt;filename&gt;]</p><p>shape shar [VERSIONS=&lt;version_selection_rule&gt;] [ARCHIVE=&lt;filename&gt;]</p><h2>DESCRIPTION</h2>
<p><i>Shape tar</i> and <i>shape shar</i> create a tar or a shar archive containing all source components of the current node in the system tree. All source components listed in the <i>COMPONENTS</i> macro in the Makefile and the release identification file (<i>VERSIONFILE</i>) are written to the archive. Components of subsystems are <i>not</i> included in the archive file.</p>
<p>The <i>VERSIONS</i> macro may be set to specify a version selection rule to be active during archive file creation. Default is <i>most_recent</i>, selecting the most recent version of each component. See shape_stdrul(7) or the $(SHAPELIBPATH)/stdrules for other possible settings. You may also use self defined version selection rules as VERSIONS.</p>
<p><i>ARCHIVE</i> is the base name of the file where the output shall be written to. Default is <i>$(SUBSYSTEMNAME)</i>. The output file gets the filename extension <i>.tar</i> (resp. <i>.shar</i>). When ARCHIVE=- is given, data will be written to standard output.</p> <h2>SEE ALSO</h2>
<p>shape_RMS(1), shape_stdrul(7)</p> <h2>FILES</h2>
<p>$(SUBSYSTEMNAME).tar $(SUBSYSTEMNAME).shar</p>
