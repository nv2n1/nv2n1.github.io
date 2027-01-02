---
title: "zzat(1)"
name: "zzat"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zzat/"
description: "zzat – concatenate files using different instruction sequences"
---

<p>zzat – concatenate files using different instruction sequences</p> <h2>SYNOPSIS</h2>
<pre><code>zzat [-AbdeEntTv] [-r loops] [-x sequence] [FILE]...
zzat -l | --list
zzat -h | --help
zzat -V | --version</code></pre><h2>DESCRIPTION</h2>
<p>The <b>zzat</b> utility reads files sequentially, writing them to the standard output. The user can decide which sequence of library calls is used to seek and read data.</p>
<p><b>zzat</b> is primarily used as a debugging tool for <b>zzuf</b>, because it can emulate different programs' ways to read files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b>, <b>--show-all</b></dt> 
<dd>Equivalent to <b>-vET</b>.</dd> 
<dt><b>-b</b>, <b>--number-nonblank</b></dt> 
<dd>Number nonempty output lines.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Output debugging information.</dd> 
<dt><b>-e</b></dt> 
<dd>Equivalent to <b>-vET</b>.</dd> 
<dt><b>-E</b>, <b>--show-ends</b></dt> 
<dd>Display $ at end of each line.</dd> 
<dt><b>-n</b>, <b>--number</b></dt> 
<dd>Number all output lines.</dd> 
<dt><b>-r</b>, <b>--repeat</b>=<i>loops</i></dt> 
<dd>Concatenate all files <i>loops</i> times.</dd> 
<dt><b>-t</b></dt> 
<dd>Equivalent to <b>-vT</b>.</dd> 
<dt><b>-T</b>, <b>--show-tabs</b></dt> 
<dd>Display TAB characters as ^I.</dd> 
<dt><b>-v</b>, <b>--show-nonprinting</b></dt> 
<dd>Use ^ and M- notation, except for LFD and TAB.</dd> 
<dt><b>-x</b>, <b>--execute</b>=<i>sequence</i></dt> 
<dd>Read a file or a stream using the instruction sequence specified in <i>sequence</i>. <p>Instructions are executed sequentially until the end of the program. End-of-file is not an exit condition, except where the <b>feof</b> keyword is used:</p> <p><b> fread(1,10); feof(1); fread(1,10)</b></p> <p>Loops are permitted using the <b>repeat</b> keyword. Again, <b>feof</b> can be used to prematurely break out of a loop:</p> <p><b> repeat(10000, fgetc() feof(1))</b></p> <p>Instructions can be separated by spaces, commas or semicolons. A list of all available instructions and control keywords can be obtained using this command:</p> <p><b> zzat -l</b></p> <p>If no sequence is specified, the following default sequence is used:</p> <p><b> repeat(-1, fread(1,32768), feof(1))</b></p>  </dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>Display the list of supported keywords and functions and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a short help message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Read the first 1000 bytes of f, then exit:</p>
<p><b> zzat -x 'fread(1,1000)' f</b></p>
<p>Read the first four bytes of f, using four different instructions:</p>
<p><b> zzat -x 'getc(),fgetc(),getc_unlocked(),_IO_getc()' f</b></p>
<p>Read f entirely, by calling <b>getc()</b> repeatedly until end-of-file is reached:</p>
<p><b> zzat -x 'repeat(-1, getc(), feof(1))' </b>f</p>
<p>Read f entirely, in chunks of 32768 bytes until end-of-file is reached:</p>
<p><b> zzat -x 'repeat(-1, fread(1,32768), feof(1))' </b>f</p> <h2>SEE ALSO</h2>
<p><b>zzuf(3)</b>, <b>libzzuf(3)</b></p> <h2>AUTHOR</h2>
<p>Copyright © 2002-2015 Sam Hocevar &lt;sam@hocevar.net&gt;.</p>
<p><b>zzat</b> and this manual page are free software. They come without any warranty, to the extent permitted by applicable law. You can redistribute them and/or modify them under the terms of the Do What the Fuck You Want to Public License, Version 2, as published by the WTFPL Task Force. See <b>http://www.wtfpl.net/</b> for more details.</p>
<p><b>zzuf</b>'s webpage can be found at <b>http://caca.zoy.org/wiki/zzuf</b>. An overview of the architecture and inner works is at <b>http://caca.zoy.org/wiki/zzuf/internals</b>.</p>
