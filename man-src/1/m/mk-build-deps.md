---
title: "mk-build-deps(1)"
name: "mk-build-deps"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mk-build-deps/"
description: "mk-build-deps – build a package satisfying a package's build-dependencies"
---

<p>mk-build-deps – build a package satisfying a package's build-dependencies</p> <h2>SYNOPSIS</h2>
<p>mk-build-deps --help|--version</p><p>mk-build-deps [options] control file | package name ...</p><h2>DESCRIPTION</h2>
<p>Given a <i>package name</i> and/or <i>control file</i>, <b>mk-build-deps</b> will use <b>equivs</b> to generate a binary package which may be installed to satisfy all the build dependencies of the given package.</p>
<p>If <b>--build-dep</b> and/or <b>--build-indep</b> are given, then the resulting binary package(s) will depend solely on the Build-Depends/Build-Depends-Indep dependencies, respectively.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b>, <b>--install</b></dt> 
<dd>Install the generated packages and its build-dependencies.</dd> 
<dt><b>-t</b>, <b>--tool</b></dt> 
<dd>When installing the generated package use the specified tool. (default: <b>apt-get -o Debug::pkgProblemResolver=yes --no-install-recommends</b>)</dd> 
<dt><b>-r</b>, <b>--remove</b></dt> 
<dd>Remove the package file after installing it. Ignored if used without the <b>--install</b> switch.</dd> 
<dt><b>-a</b> <i>foo</i>, <b>--arch</b> <i>foo</i></dt> 
<dd>Set the architecture of the produced binary package to <i>foo</i>. If this option is not given, fall back to the value given by <b>--host-arch</b>. If neither this option nor <b>--host-arch</b> are given but the Build-Depends contain architecture restrictions, use the value printed by `dpkg-architecture -qDEB_HOST_ARCH`. Otherwise, use <i>all</i>. <p>The package architecture must be equal to the host architecture except if the package architecture is <i>all</i>.</p> <p>The package architecture cannot be <i>all</i> if the build and host architecture differ.</p> </dd> 
<dt><b>--host-arch</b> <i>foo</i></dt> 
<dd>Set the host architecture the binary package is built for. This defaults to the value printed by `dpkg-architecture -qDEB_HOST_ARCH`. Use this option to create a binary package that is able to satisfy crossbuild dependencies. <p>If this option is used together with <b>--arch</b>, then they must be equal except if the value of <b>--arch</b> is <i>all</i>.</p> <p>If <b>--arch</b> is not given, then this option also sets the package architecture.</p> </dd> 
<dt><b>--build-arch</b> <i>foo</i></dt> 
<dd>Set the build architecture the binary package is built for. This defaults to the value printed by `dpkg-architecture -qDEB_BUILD_ARCH`. Use this option to create a binary package that is able to satisfy crossbuild dependencies.</dd> 
<dt><b>-B</b>, <b>--build-dep</b></dt> 
<dd>Generate a package which only depends on the source package's Build-Depends dependencies.</dd> 
<dt><b>-A</b>, <b>--build-indep</b></dt> 
<dd>Generate a package which only depends on the source package's Build-Depends-Indep dependencies.</dd> 
<dt><b>-P</b>, <b>--build-profiles</b> <i>profile[,...]</i></dt> 
<dd>Generate a package which only depends on build dependencies with the build profile(s), given as a comma-separated list. The default behavior is to use no specific profile. Setting this option will override the <b>DEB_BUILD_PROFILES</b> environment variable.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a summary of options.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show version and copyright information.</dd> 
<dt><b>-s</b>, <b>--root-cmd</b></dt> 
<dd>Use the specified tool to gain root privileges before installing. Ignored if used without the <b>--install</b> switch.</dd>
</dl> <h2>ENVIRONMENT</h2> <h3>External environment</h3>
<dl> 
<dt><b>DEB_BUILD_PROFILES</b></dt> 
<dd>If set, it will be used as the active build profile(s) for the build dependencies to be installed. It is a space separated list of profile names. Overridden by the <b>-P</b> option.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>mk-build-deps</b> is copyright by Vincent Fourmond and was modified for the devscripts package by Adam D. Barratt &lt;adam@adam-barratt.org.uk&gt;.</p>
<p>This program comes with ABSOLUTELY NO WARRANTY. You are free to redistribute this code under the terms of the GNU General Public License, version 2 or later.</p>
