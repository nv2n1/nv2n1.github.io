---
title: "kernel-wedge-gen-control(1)"
name: "kernel-wedge-gen-control"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kernel-wedge-gen-control/"
description: "kernel-wedge-gen-control – generate debian/control file"
---

<p>kernel-wedge-gen-control – generate debian/control file</p> <h2>SYNOPSIS</h2>
<pre><code>kernel-wedge gen-control</code></pre><h2>DESCRIPTION</h2>
<p>Generate a debian/control from the control stub, the kernel-versions files, and the package-list files.</p>
<p>For each kernel version and flavour, and for each module list defined for that flavour, <b>gen-control</b> will create a binary package control paragraph. This is normally based on a template in the package-list in the default-configuration directory.</p>
<p>Templates are processed as follows:</p>

<dl> 
<dt>1.</dt> 
<dd>For each standard control field <i>name</i>, copy the template control field <i>name</i>_<i>flavour</i>, <i>name</i>_<i>arch</i>_<i>flavour</i>, <i>name</i>_<i>arch</i>, or <i>name</i> (in descending order of priority).</dd> 
<dt>2.</dt> 
<dd>Append the kernel version and flavour to package names in the Package and Depends fields.</dd> 
<dt>3.</dt> 
<dd>Stop processing the package if it has been excluded.</dd> 
<dt>4.</dt> 
<dd>Set the Architecture, Package-Type, Kernel-Version, and Section fields automatically.</dd> 
<dt>5.</dt> 
<dd>Remove any package that is not going to be built from the Depends field. This can be overridden by adding a &quot;!&quot; to the dependency name.</dd> 
<dt>6.</dt> 
<dd>Add the original (unsuffixed) package name to the Provides field.</dd> 
<dt>7.</dt> 
<dd>Emit the processed control paragraph.</dd>
</dl>
<p>The package-list in the configuration directory may add new package templates or override template field values. For example:</p>
 <pre># This file is used to build up the control file. The kernel version and
# &quot;-di&quot; are appended to the package names. Section can be left out. So can
# architecture, which is derived from the files in the modules directory.
# It overwrites specifications from /usr/share/kernel-wedge/package-list.
Package: fat-modules
Priority: standard
Package: nic-modules
Depends: kernel-image, nic-shared-modules, core-modules, firewire-core-modules
Package: other-modules
Depends: kernel-image
Description: some other modules I like to have in the installer
</pre> <p>The configuration directory may have an exclude-packages file that lists any udebs (by full package name) that would normally be built, but should be excluded from the control file.</p> <h2>AUTHOR</h2>
<p>Joey Hess, Ben Hutchings &lt;ben@decadent.org.uk&gt;</p>
