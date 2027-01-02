---
title: "bundt(1)"
name: "bundt"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundt/"
description: "index.js – A simple bundler for your delicious modules"
---

<p>index.js – A simple bundler for your delicious modules</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>Usage</dd> 
 
<dd>$ bundt [entry] [options]</dd> 
 
<dd>Config</dd> 
 
<dd>If no [entry] was provided, then src/index.js is used.</dd> 
 
<dd>Configuration lives within your package.json file as these keys:</dd> 
 
<dd>??? &quot;main&quot; ??? the output path for your CommonJS file (default: dist/browserify-lite.js) ??? &quot;module&quot; ??? the output path for your ES Module file not built if undefined ??? &quot;unpkg&quot; or &quot;umd:main&quot; ??? the output path for your UMD file not built if undefined ??? &quot;browser&quot; ??? the output path for your browser-specific entrypoint not built if undefined ??? &quot;umd:name&quot; ??? the name of your UMD factory (default: &quot;browserify-lite&quot;) ??? &quot;modes&quot; ??? a mapping of custom mode names to their entries ??? &quot;terser&quot; ??? a config object to customize Terser behavior</dd> 
 
<dd>You may use a .terserrc file to store configuration instead of the &quot;terser&quot; key.</dd> 
 
<dd>Options</dd> 
 
<dd>All files are built unless 1+ limits are defined</dd>
</dl>
<dl> 
<dt><b>--main</b></dt> 
<dd>Builds the &quot;main&quot; file</dd> 
<dt><b>--unpkg</b></dt> 
<dd>Builds the &quot;unpkg&quot; or &quot;umd:main&quot; file</dd> 
<dt><b>--module</b></dt> 
<dd>Builds the &quot;module&quot; file</dd> 
<dt><b>--browser</b></dt> 
<dd>Builds the &quot;browser&quot; file</dd> 
<dt><b>--minify</b></dt> 
<dd>Minify all file formats</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Displays this message</dd>
<dd>Examples</dd> 
 
<dd>$ bundt <br/> $ bundt lib/index.js <br/> $ bundt src/browser.js --browser --unpkg</dd></dl>
