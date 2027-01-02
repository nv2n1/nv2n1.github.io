---
title: "objfw-config(1)"
name: "objfw-config"
section: "1"
letter: "o"
url: "/docs/linux/man/1-objfw-config/"
description: "objfw-config – print flags required for compiling with ObjFW"
---

<p>objfw-config – print flags required for compiling with ObjFW</p> <h2>SYNOPSIS</h2>
<pre><code>objfw-config [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>objfw-config</b> is a program which outputs various flags needed to compile software using ObjFW.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>--all</b></b></dt> 
<dd>Outputs all flags + libs.</dd> 
<dt><b><b>--arc</b></b></dt> 
<dd>Outputs the required <b>OBJCFLAGS</b> to use ARC.</dd> 
<dt><b><b>--cflags</b></b></dt> 
<dd>Outputs the required <b>CFLAGS</b>.</dd> 
<dt><b><b>--cppflags</b></b></dt> 
<dd>Outputs the required <b>CPPFLAGS</b>.</dd> 
<dt><b><b>--cxxflags</b></b></dt> 
<dd>Outputs the required <b>CXXFLAGS</b>.</dd> 
<dt><b><b>--framework-libs</b></b></dt> 
<dd>Outputs the required <b>LIBS</b>, preferring frameworks.</dd> 
<dt><b><b>--help</b></b></dt> 
<dd>Prints the help.</dd> 
<dt><b><b>--ldflags</b></b></dt> 
<dd>Outputs the required <b>LDFLAGS</b>.</dd> 
<dt><b><b>--libs</b></b></dt> 
<dd>Outputs the required <b>LIBS</b>.</dd> 
<dt><b><b>--lib-cflags</b></b></dt> 
<dd>Outputs <b>CFLAGS</b> for building a library.</dd> 
<dt><b><b>--lib-ldflags</b></b></dt> 
<dd>Outputs <b>LDFLAGS</b> for building a library.</dd> 
<dt><b><b>--lib-prefix</b></b></dt> 
<dd>Outputs the prefix for libraries.</dd> 
<dt><b><b>--lib-suffix</b></b></dt> 
<dd>Outputs the suffix for libraries.</dd> 
<dt><b><b>--objc</b></b></dt> 
<dd>Outputs the <b>OBJC</b> used to compile ObjFW. It is required to use the same <b>OBJC</b> that was used to compile ObjFW.</dd> 
<dt><b><b>--objcflags</b></b></dt> 
<dd>Outputs the required <b>OBJCFLAGS</b>.</dd> 
<dt><b><b>--package</b></b> <b><i>name</i></b></dt> 
<dd>Additionally outputs the flags for the specified package.</dd> 
<dt><b><b>--packages-dir</b></b></dt> 
<dd>Outputs the directory where flags for packages are stored.</dd> 
<dt><b><b>--plugin-cflags</b></b></dt> 
<dd>Outputs <b>CFLAGS</b> for building a plugin.</dd> 
<dt><b><b>--plugin-ldflags</b></b></dt> 
<dd>Outputs <b>LDFLAGS</b> for building a plugin.</dd> 
<dt><b><b>--plugin-suffix</b></b></dt> 
<dd>Outputs the suffix for plugins.</dd> 
<dt><b><b>--prog-suffix</b></b></dt> 
<dd>Outputs the suffix for binaries.</dd> 
<dt><b><b>--reexport</b></b></dt> 
<dd>Outputs <b>LDFLAGS</b> to reexport ObjFW.</dd> 
<dt><b><b>--rpath</b></b></dt> 
<dd>Outputs <b>LDFLAGS</b> for using rpath.</dd> 
<dt><b><b>--static-libs</b></b></dt> 
<dd>Outputs the required <b>LIBS</b> to link ObjFW statically.</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Outputs the installed ObjFW version.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Print <b>OBJCFLAGS</b> and <b>CPPFLAGS</b>:</p>
<p>	objfw-config --objcflags --cppflags</p>
<p>Print <b>LIBS</b> and <b>LDFLAGS</b> for ObjFW and ObjFWTLS:</p>
<p>	objfw-config --libs --ldflags --package ObjFWTLS</p> <h2>SEE ALSO</h2>
<p><i>objfw-compile</i>(1)</p>
