---
title: "platform(3)"
name: "platform"
section: "3"
letter: "p"
url: "/docs/linux/man/3-platform/"
description: "platform – System identification support code and utilities"
---

<p>platform – System identification support code and utilities</p> <h2>SYNOPSIS</h2>
<pre><code>package require platform ?1.0.10?
platform::generic
platform::identify
platform::patterns identifier
</code></pre><h2>DESCRIPTION</h2>
<p>The <b>platform</b> package provides several utility commands useful for the identification of the architecture of a machine running Tcl.</p>
<p>Whilst Tcl provides the <b>tcl_platform</b> array for identifying the current architecture (in particular, the platform and machine elements) this is not always sufficient. This is because (on Unix machines) <b>tcl_platform</b> reflects the values returned by the <b>uname</b> command and these are not standardized across platforms and architectures. In addition, on at least one platform (AIX) the <b>tcl_platform(machine)</b> contains the CPU serial number.</p>
<p>Consequently, individual applications need to manipulate the values in <b>tcl_platform</b> (along with the output of system specific utilities) - which is both inconvenient for developers, and introduces the potential for inconsistencies in identifying architectures and in naming conventions.</p>
<p>The <b>platform</b> package prevents such fragmentation - i.e., it establishes a standard naming convention for architectures running Tcl and makes it more convenient for developers to identify the current architecture a Tcl program is running on.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>platform::identify</b></dt> 
<dd>This command returns an identifier describing the platform the Tcl core is running on. The returned identifier has the general format <i>OS</i>-<i>CPU</i>. The <i>OS</i> part of the identifier may contain details like kernel version, libc version, etc., and this information may contain dashes as well. The <i>CPU</i> part will not contain dashes, making the preceding dash the last dash in the result.</dd> 
<dt><b>platform::generic</b></dt> 
<dd>This command returns a simplified identifier describing the platform the Tcl core is running on. In contrast to <b>platform::identify</b> it leaves out details like kernel version, libc version, etc. The returned identifier has the general format <i>OS</i>-<i>CPU</i>.</dd> 
<dt><b>platform::patterns </b><i>identifier</i></dt> 
<dd>This command takes an identifier as returned by <b>platform::identify</b> and returns a list of identifiers describing compatible architectures.</dd>
</dl> <h2>EXAMPLE</h2>
<p>This can be used to allow an application to be shipped with multiple builds of a shared library, so that the same package works on many versions of an operating system. For example:</p>
 <pre><b>package require platform</b>
# Assume that app script is .../theapp/bin/theapp.tcl
set binDir [file dirname [file normalize [info script]]]
set libDir [file join $binDir .. lib]
set platLibDir [file join $libDir [<b>platform::identify</b>]]
load [file join $platLibDir support[info sharedlibextension]]</pre> <h2>KEYWORDS</h2>
<p>operating system, cpu architecture, platform, architecture</p>
