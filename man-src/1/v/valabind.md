---
title: "valabind(1)"
name: "valabind"
section: "1"
letter: "v"
url: "/docs/linux/man/1-valabind/"
description: "valabind – converts vapi files to SWIG, C++, GIR or GEAR files"
---

<p>valabind – converts vapi files to SWIG, C++, GIR or GEAR files</p> <h2>SYNOPSIS</h2>
<pre><code>valabind [options] FILES</code></pre><h2>DESCRIPTION</h2>
<p>valabind is a tool to parse vala or vapi files and transform them into SWIG interface files, C++ source files, GIR or GEAR.</p>
<p>It allows easy, fully automatic generation of language bindings for vala code.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Show help options  </dd> 
<dt><b>-D SYMBOL</b></dt> 
 
<dt><b>--define=SYMBOL</b></dt> 
<dd>define SYMBOL  </dd> 
<dt><b>--pkg=PACKAGE</b></dt> 
<dd>include binding for PACKAGE  </dd> 
<dt><b>-V VAPIDIR</b></dt> 
 
<dt><b>--vapidir=VAPIDIR</b></dt> 
<dd>define alternative vapi directory  </dd> 
<dt><b>-I INCLUDEDIR</b></dt> 
 
<dt><b>--include-dir=INCLUDEDIR</b></dt> 
<dd>add include path  </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>show version information  </dd> 
<dt><b>-o OUTPUT</b></dt> 
 
<dt><b>--output=OUTPUT</b></dt> 
<dd>specify output file name  </dd> 
<dt><b>-m NAME</b></dt> 
 
<dt><b>--module=NAME</b></dt> 
<dd>specify module name  </dd> 
<dt><b>-N NSPACE</b></dt> 
 
<dt><b>--namespace=NSPACE</b></dt> 
<dd>include namespace in the output  </dd> 
<dt><b>-x</b></dt> 
 
<dt><b>--cxx-swig</b></dt> 
<dd>generate C++ code for SWIG  </dd> 
<dt><b>--glib</b></dt> 
<dd>call g_type_init before any constructor  </dd> 
<dt><b>--swig</b></dt> 
<dd>generate swig interface code  </dd> 
<dt><b>--camel-getters</b></dt> 
<dd>translate {get,set}_foo into {get,set}Foo  </dd> 
<dt><b>--node-ffi</b></dt> 
<dd>generate node-ffi interface  </dd> 
<dt><b>-l</b></dt> 
 
<dt><b>--library</b></dt> 
<dd>library to link  </dd> 
<dt><b>--ctypes</b></dt> 
<dd>generate python ctypes interface  </dd> 
<dt><b>--gir</b></dt> 
<dd>generate GIR (GObject-Introspection-Runtime)  </dd> 
<dt><b>--cxx</b></dt> 
<dd>generate C++ interface code  </dd> 
<dt><b>--dlang</b></dt> 
<dd>generate D bindings  </dd> 
<dt><b>--go</b></dt> 
<dd>generate Go bindings</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>valac(1)</b></p> <h2>AUTHOR</h2>
<p>valabind was written by Pancake.</p>
<p>This manual page was written by Sebastian Reichel &lt;sre@debian.org&gt;, for the Debian project (but may be used by others).</p>
