---
title: "mapnik-render(1)"
name: "mapnik-render"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mapnik-render/"
description: "mapnik-render – Mapnik Maps on the Command-Line"
---

<p>mapnik-render – Mapnik Maps on the Command-Line</p> <h2>SYNOPSIS</h2>
<pre><code>mapnik-render
[options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mapnik-render</b> is a third-party program that allows you to easily generate mapnik graphics from Mapnik xml or Cascadenik mml.</p>
<dl> 
<dt>•</dt> 
<dd>No python coding is required, only a working Mapnik installation and an XML mapfile.</dd> 
<dt>•</dt> 
<dd><b>mapnik-render</b> has a variety of options that make it a useful mapfile debugger.</dd> 
<dt>•</dt> 
<dd>Using <b>mapnik-render</b> is an easy way to test and develop your xml mapfiles before launching on a server.</dd> 
<dt>•</dt> 
<dd><b>mapnik-render</b> should automatically open the rendered map once completed.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>produce usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version string</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbose output</dd> 
<dt><b>--open</b></dt> 
<dd>automatically open the file after rendering (os x only)</dd> 
<dt><b>--xml</b> <i>file</i></dt> 
<dd>xml map to read</dd> 
<dt><b>--img</b> <i>file</i></dt> 
<dd>image to render</dd> 
<dt><b>--scale-factor</b> <i>number</i></dt> 
<dd>scale factor for rendering</dd> 
<dt><b>--variables</b></dt> 
<dd>make map parameters available as render-time variables</dd>
</dl>
