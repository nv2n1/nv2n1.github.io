---
title: "glmark2-es2-wayland(1)"
name: "glmark2-es2-wayland"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glmark2-es2-wayland/"
description: "glmark2-es2-wayland – OpenGL (ES) 2.0 benchmark suite"
---

<p>glmark2-es2-wayland – OpenGL (ES) 2.0 benchmark suite</p> <h2>SYNOPSIS</h2>
<pre><code>glmark2-es2-wayland [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>glmark2-es2-wayland</b> is a benchmark for OpenGL (ES) 2.0. It only uses the subset of the OpenGL 2.0 API that is compatible with OpenGL ES 2.0.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--benchmark</b> BENCH</dt> 
<dd>A benchmark to run: 'scene(:opt1=val1)*' (the option can be used multiple times)</dd> 
<dt><b>-f</b>, <b>--benchmark-file</b> FILE</dt> 
<dd>Load benchmarks to run from a file containing a list of benchmark descriptions (one per line) (the option can be used multiple times)</dd> 
<dt><b>--validate</b></dt> 
<dd>Run a quick output validation test instead of running the benchmarks</dd> 
<dt><b>--data-path</b> PATH</dt> 
<dd>Path to glmark2 models, shaders and textures</dd> 
<dt><b>--frame-end</b> METHOD</dt> 
<dd>How to end a frame [default,none,swap,finish,readpixels]</dd> 
<dt><b>--swap-mode</b> MODE</dt> 
<dd>How to swap a frame, all modes supported only in the DRM flavor, 'fifo' available in all flavors to force vsync [default,immediate,mailbox,fifo]</dd> 
<dt><b>--off-screen</b></dt> 
<dd>Render to an off-screen surface</dd> 
<dt><b>--visual-config</b></dt> 
<dd>The visual configuration to use for the rendering target: ´id=ID:red=R:green=G:blue=B:alpha=A:buffer=BUF:stencil=STENCIL:samples=SAMPLES'. The parameters may be defined in any order, and any omitted parameters assume a default value of '0' (id, stencil, samples) or '1' (red, green, blue, alpha, buffer). If 'id' is set to a non-zero value, all other parameters are ignored</dd> 
<dt><b>--reuse-context</b></dt> 
<dd>Use a single context for all scenes (by default, each scene gets its own context)</dd> 
<dt><b>-s</b>, <b>--size</b> WxH</dt> 
<dd>Size of the output window (default: 800x600)</dd> 
<dt><b>--fullscreen</b></dt> 
<dd>Run in fullscreen mode (equivalent to --size -1x-1)</dd> 
<dt><b>--results</b> RESULTS</dt> 
<dd>The types of results to report for each benchmark, as a ':' separated list [fps,cpu,shader]</dd> 
<dt><b>--results-file</b> RESULTS-FILE</dt> 
<dd>The file to save the results to, in the format determined by the file extension [csv,xml]</dd> 
<dt><b>--winsys-options</b> OPTS</dt> 
<dd>A list of 'opt=value' pairs for window system specific options, separated by ':'</dd> 
<dt><b>-l</b>, <b>--list-scenes</b></dt> 
<dd>Display information about the available scenes and their options</dd> 
<dt><b>--show-all-options</b></dt> 
<dd>Show all scene option values used for benchmarks (only explicitly set options are shown by default)</dd> 
<dt><b>--run-forever</b></dt> 
<dd>Run indefinitely, looping from the last benchmark back to the first</dd> 
<dt><b>--annotate</b></dt> 
<dd>Annotate the benchmarks with on-screen information (same as -b :show-fps=true:title=#info#)</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Display debug messages</dd> 
<dt><b>--version</b></dt> 
<dd>Display program version</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help</dd>
</dl> <h2>BENCHMARKS</h2>
<p>glmark2-es2-wayland offers a suite of scenes that can be used to measure many aspects of OpenGL (ES) 2.0 performance. The way in which each scene is rendered is configurable through a set of options. To get the available scenes and their acceptable options you can use the <b>-l</b>, <b>--list-scenes</b> command line option.</p>
<p>In glmark2-es2-wayland, a benchmark is defined as a scene plus a set of option values. You can specify the list and order of the benchmarks to run by using the <b>-b</b>, <b>--benchmark</b> command line option (possibly multiple times). If no benchmarks are specified, a default set of benchmarks is used. If a benchmark option is not specified it assumes its default value (listed with <b>-l</b>, <b>--list-scenes</b>).</p>
<p>As a special case, a benchmark description string is allowed to not contain a scene name (i.e. to start with ':'). In this case, any specified option values are used as the default values for benchmarks following this description string.</p>
 <h2>EXAMPLES</h2>
<p>To run the default benchmarks:</p>

<p><b>glmark2-es2-wayland</b></p>
<p>To run a benchmark using scene 'shading' with a 'duration' of '5.0' seconds and <br/> 'shading' of type 'phong':</p>

<p><b>glmark2-es2-wayland -b shading:duration=5.0:shading=phong</b></p>
<p>To run a series of benchmarks use the <b>-b</b>, <b>--benchmark</b> command line option multiple times:</p>

<p><b>glmark2-es2-wayland -b shading:duration=5.0 -b build:use-vbo=false -b texture</b></p>
<p>To set default option values for benchmarks:</p>

<p><b>glmark2-es2-wayland -b :duration=2.0 -b shading -b build -b :duration=5.0 -b texture</b></p> <h2>AUTHOR</h2>
<p>glmark2-es2-wayland was written by Alexandros Frantzis and Jesse Barker based on the original glmark by Ben Smith.</p>
