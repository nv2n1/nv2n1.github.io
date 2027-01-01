---
title: "Font::TTF::Features::Sset(3)"
name: "font-ttf-features-sset"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-features-sset/"
description: "Font::TTF::Features::Sset – Class for Stylistic Set Feature Parameters"
---

<p>Font::TTF::Features::Sset – Class for Stylistic Set Feature Parameters</p> <h2>DESCRIPTION</h2>
<p>Handles the Feature Parameters valus for Stylistic Sets</p> <h2>INSTANCE VARIABLES</h2>
<dl> 
<dt>INFILE</dt> 
<dd>The read file handle</dd> 
<dt>OFFSET</dt> 
<dd>Location of the file in the input file</dd> 
<dt>Version</dt> 
<dd>The minor version number, currently always 0</dd> 
<dt>UINameID</dt> 
<dd>The 'name' table name ID that specifies a string (or strings, for multiple languages) for a user-interface label for this feature</dd>
</dl> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the Feature Params</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes the FeatureParams table to the output</p> <h3>Font::TTF::Features::Sset-&gt;<b>new()</b></h3>
<p>Creates a new FeatureParams object. Values for INFILE and OFFSET canbe passed as parameters</p> <h2>AUTHOR</h2>
<p>David Raymond &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
