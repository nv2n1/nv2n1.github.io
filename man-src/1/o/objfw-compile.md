---
title: "objfw-compile(1)"
name: "objfw-compile"
section: "1"
letter: "o"
url: "/docs/linux/man/1-objfw-compile/"
description: "objfw-compile – compile simple projects using ObjFW"
---

<p>objfw-compile – compile simple projects using ObjFW</p> <h2>SYNOPSIS</h2>
<pre><code>objfw-compile [options] -o outname sources</code></pre><h2>DESCRIPTION</h2>
<p><b>objfw-compile</b> is a program to compile simple projects using ObjFW.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-o</b></b> <b><i>outname</i></b></dt> 
<dd>Specify the output name (not the file name!).</dd> 
<dt><b><b>--arc</b></b></dt> 
<dd>Use automatic reference counting.</dd> 
<dt><b><b>--lib</b></b> <b><i>version</i></b></dt> 
<dd>Compile a static library (with the specified version) instead of an application.</dd> 
<dt><b><b>--plugin</b></b></dt> 
<dd>Compile a plugin instead of an application.</dd> 
<dt><b><b>--package</b></b> <b><i>name</i></b></dt> 
<dd>Use the specified package.</dd> 
<dt><b><b>--builddir</b></b> <b><i>dir</i></b></dt> 
<dd>Place built objects into the specified directory.</dd> 
<dt><b><b>-D</b><i>define</i></b>, <b><b>-D</b></b> <b><i>define</i></b></dt> 
<dd>Pass the specified define to the compiler.</dd> 
<dt><b><b>-framework</b></b> <b><i>framework</i></b></dt> 
<dd>Pass the specified -framework argument to the linker (macOS / iOS only).</dd> 
<dt><b><b>-f</b><i>flag</i></b></dt> 
<dd>Pass the specified -f flag to the compiler.</dd> 
<dt><b><b>-F</b><i>dir</i></b>, <b><b>-F</b></b> <b><i>dir</i></b></dt> 
<dd>Pass the specified -F flag to the linker (macOS / iOS only).</dd> 
<dt><b><b>-g</b><i>flag</i></b></dt> 
<dd>Pass the specified -g flag to the compiler.</dd> 
<dt><b><b>-I</b><i>dir</i></b>, <b><b>-I</b></b> <b><i>dir</i></b></dt> 
<dd>Pass the specified -I flag to the compiler.</dd> 
<dt><b><b>-l</b><i>lib</i></b>, <b><b>-l</b></b> <b><i>lib</i></b></dt> 
<dd>Pass the specified -l flag to the linker.</dd> 
<dt><b><b>-L</b><i>dir</i></b>, <b><b>-L</b></b> <b><i>dir</i></b></dt> 
<dd>Pass the specified -L flag to the linker.</dd> 
<dt><b><b>-m</b><i>flag</i></b></dt> 
<dd>Pass the specified -m flag to the compiler.</dd> 
<dt><b><b>-O</b><i>level</i></b></dt> 
<dd>Pass the specified -O flag to the compiler.</dd> 
<dt><b><b>-pthread</b></b></dt> 
<dd>Pass -pthread to the compiler and linker.</dd> 
<dt><b><b>-std=</b><i>lang</i></b></dt> 
<dd>Pass the specified -std= flag to the compiler.</dd> 
<dt><b><b>-Wl,</b><i>flag</i></b></dt> 
<dd>Pass the specified -Wl, flag to the linker.</dd> 
<dt><b><b>-W</b><i>warning</i></b></dt> 
<dd>Pass the specified -W flag to the compiler.</dd> 
<dt><b><b>--help</b></b></dt> 
<dd>Show the help.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Compile a program with two source files:</p>
<p>	objfw-compile -o myprog MyProg.m SomeClass.m</p>
<p>Compile a library with library version 1.0:</p>
<p>	objfw-compile --lib 1.0 -o mylib Class1.m Class2.m</p> <h2>SEE ALSO</h2>
<p><i>objfw-config</i>(1)</p>
