---
title: "dpkg-buildapi(1)"
name: "dpkg-buildapi"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-buildapi/"
description: "dpkg-buildapi – returns the build API level to use during package build"
---

<p>dpkg-buildapi – returns the build API level to use during package build</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-buildapi [option...] [command]</code></pre><h2>DESCRIPTION</h2>
<p><b>dpkg-buildapi</b> is a tool to retrieve the <b>dpkg-build-api</b>(7) level to use during build of source Debian packages.</p>
<p>This program was introduced in dpkg 1.22.0.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b><i>control-file</i></dt> 
<dd>Specifies the main source control file to read information from. The default is <i>debian/control</i>.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DPKG_BUILD_API</b></dt> 
<dd>The build API level to use. This is intended to be used internally by the tools executed from <i>debian/rules</i> to avoid having to parse <i>debian/control</i> multiple times, and not to set the global build API level from <i>debian/rules</i>, otherwise build drivers (such as <b><a href="/docs/linux/man/1-dpkg-buildpackage/">dpkg-buildpackage</a></b>(1)) cannot access it.</dd> 
<dt><b>DPKG_COLORS</b></dt> 
<dd>Sets the color mode. The currently accepted values are: <b>auto</b> (default), <b>always</b> and <b>never</b>.</dd> 
<dt><b>DPKG_NLS</b></dt> 
<dd>If set, it will be used to decide whether to activate Native Language Support, also known as internationalization (or i18n) support. The accepted values are: <b>0</b> and <b>1</b> (default).</dd>
</dl> <h2>FILES</h2> <h3>Packaging support</h3>
<dl> 
<dt><b>/usr/share/dpkg/buildapi.mk</b></dt> 
<dd>Makefile snippet that parses the build API level into a variable.</dd>
</dl>
