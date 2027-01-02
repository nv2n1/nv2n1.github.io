---
title: "sprockets(1)"
name: "sprockets"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sprockets/"
description: "sprockets – command line tool for Sprockets library."
---

<p>sprockets – command line tool for Sprockets library.</p>
<p>Sprockets is a Ruby library for compiling and serving web assets. It features declarative dependency management for JavaScript and CSS assets, as well as a powerful preprocessor pipeline that allows you to write assets in languages like CoffeeScript, Sass, SCSS and LESS.</p> <h2>SYNOPSIS</h2>
<pre><code>sprockets [options] filename [filename ...]</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-r</b>, <b>--require</b> LIBRARY</dt> 
<dd>Require the LIBRARY before doing anything</dd> 
<dt><b>-I</b>, <b>--include</b>=<i>DIRECTORY</i></dt> 
<dd>Adds the directory to the Sprockets load path</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>DIRECTORY</i></dt> 
<dd>Copy provided assets into DIRECTORY</dd> 
<dt><b>--css-compressor</b>=<i>COMPRESSOR</i></dt> 
<dd>Use CSS compressor</dd> 
<dt><b>--js-compressor</b>=<i>COMPRESSOR</i></dt> 
<dd>Use JavaScript compressor</dd> 
<dt><b>--noenv</b></dt> 
<dd>Disables .sprocketsrc file</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Shows this help message</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Shows version</dd>
</dl>
