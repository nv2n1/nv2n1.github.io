---
title: "handlebars(1)"
name: "handlebars"
section: "1"
letter: "h"
url: "/docs/linux/man/1-handlebars/"
description: "handlebars – Extension to the Mustache templating language"
---

<p>handlebars – Extension to the Mustache templating language</p> <h2>SYNOPSIS</h2>
<pre><code>handlebars [template|directory]...</code></pre><h2>DESCRIPTION</h2>
<p>Precompile handlebar templates.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--output</b></dt> 
<dd>Output File [string]</dd> 
<dt><b>--map</b></dt> 
<dd>Source Map File [string]</dd> 
<dt><b>-a</b>, <b>--amd</b></dt> 
<dd>Exports amd style (require.js) [boolean]</dd> 
<dt><b>-c</b>, <b>--commonjs</b></dt> 
<dd>Exports CommonJS style, path to Handlebars module [string] [default: null]</dd> 
<dt><b>-h</b>, <b>--handlebarPath</b></dt> 
<dd>Path to handlebar.js (only valid for amd-style) [string] [default: &quot;&quot;]</dd> 
<dt><b>-k</b>, <b>--known</b></dt> 
<dd>Known helpers [string]</dd> 
<dt><b>-o</b>, <b>--knownOnly</b></dt> 
<dd>Known helpers only [boolean]</dd> 
<dt><b>-m</b>, <b>--min</b></dt> 
<dd>Minimize output [boolean]</dd> 
<dt><b>-n</b>, <b>--namespace</b></dt> 
<dd>Template namespace [string] [default: &quot;Handlebars.templates&quot;]</dd> 
<dt><b>-s</b>, <b>--simple</b></dt> 
<dd>Output template function only. [boolean]</dd> 
<dt><b>-N</b>, <b>--name</b></dt> 
<dd>Name of passed string templates. Optional if running in a simple mode. Required when operating on multiple templates. [string]</dd> 
<dt><b>-i</b>, <b>--string</b></dt> 
<dd>Generates a template from the passed CLI argument. &quot;-&quot; is treated as a special value and causes stdin to be read for the template value. [string]</dd> 
<dt><b>-r</b>, <b>--root</b></dt> 
<dd>Template root. Base value that will be stripped from template names. [string]</dd> 
<dt><b>-p</b>, <b>--partial</b></dt> 
<dd>Compiling a partial template [boolean]</dd> 
<dt><b>-d</b>, <b>--data</b></dt> 
<dd>Include data when compiling [boolean]</dd> 
<dt><b>-e</b>, <b>--extension</b></dt> 
<dd>Template extension. [string] [default: &quot;handlebars&quot;]</dd> 
<dt><b>-b</b>, <b>--bom</b></dt> 
<dd>Removes the BOM (Byte Order Mark) from the beginning of the templates. [boolean]</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Prints the current compiler version [boolean]</dd> 
<dt><b>--help</b></dt> 
<dd>Outputs this message [boolean]</dd>
</dl>
