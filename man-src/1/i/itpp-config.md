---

title: "itpp-config(1)"
name: "itpp-config"
section: "1"
letter: "i"
url: "/docs/linux/man/1-itpp-config/"
description: "itpp-config – script to get information about intalled IT++ library prefix, compiler flags and its version"
---

<p>itpp-config – script to get information about intalled IT++ library prefix, compiler flags and its version</p>
 <h2>SYNOPSIS</h2>
<pre><code>itpp-config [--prefix] [--exec-prefix] [--debug] [--static]
[--cflags] [--libs] [--help] [--version]</code></pre><h2>DESCRIPTION</h2>
<p><i>itpp-config</i> is a tool that can be used to determine the compiler and linker flags required for compiling and linking programs that use IT++. It can be also used for checking the intalled libitpp library version.</p>
 <h2>OPTIONS</h2>
<p><i>itpp-config</i> accepts the following options:</p>

<dl> 
<dt><b>--prefix</b></dt> 
<dd>output libitpp installation prefix</dd> 
<dt><b>--exec-prefix</b></dt> 
<dd>output libitpp installation exec prefix</dd> 
<dt><b>--debug</b></dt> 
<dd>use debugging pre-processor, compiler and linker flags (needs to be used in front of <b>--cflags</b> and <b>--libs</b>)</dd> 
<dt><b>--static</b></dt> 
<dd>use static linker flags (needs to be used in front of <b>--libs</b>)</dd> 
<dt><b>--cflags</b></dt> 
<dd>output pre-processor and compiler flags</dd> 
<dt><b>--libs</b></dt> 
<dd>output linker flags</dd> 
<dt><b>--help</b></dt> 
<dd>display brief help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version number  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Adam Piatyszek &lt;ediap@users.sourceforge.net&gt; as a text file, then converted to man format by txt2tags.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 1995-2013 (see AUTHORS file for a list of contributors)</p>

<p>This file is part of IT++ - a C++ library of mathematical, signal processing, speech processing, and communications classes and functions.</p>

<p>IT++ is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>

<p>IT++ is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>

<p>You should have received a copy of the GNU General Public License along with IT++. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
