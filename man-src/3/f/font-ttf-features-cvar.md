---
title: "Font::TTF::Features::Cvar(3)"
name: "font-ttf-features-cvar"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-features-cvar/"
description: "Font::TTF::Features::Size – Class for Character Variants Feature Parameters"
---

<p>Font::TTF::Features::Size – Class for Character Variants Feature Parameters</p> <h2>DESCRIPTION</h2>
<p>Handles the Feature Parameters valus forCharacter Variants features</p> <h2>INSTANCE VARIABLES</h2>
<dl> 
<dt>INFILE</dt> 
<dd>The read file handle</dd> 
<dt>OFFSET</dt> 
<dd>Location of the file in the input file</dd> 
<dt>Format</dt> 
<dd>Table format - set to 0</dd> 
<dt>UINameID</dt> 
<dd>The 'name' table name ID that specifies a string (or strings, for multiple languages) for a user-interface label for this feature</dd> 
<dt>TooltipNameID</dt> 
<dd>The 'name' table name ID for tooltip text for the feature</dd> 
<dt>SampleTextNameID</dt> 
<dd>The 'name' table name ID for sample text to illustrate the feature</dd> 
<dt>NumNamedParms</dt> 
<dd>The number of named parameters</dd> 
<dt>FirstNamedParmID</dt> 
<dd>The 'name' table name ID for the first named parameter</dd> 
<dt>Characters</dt> 
<dd>An array holding the unicode values of the characters for which the feature provides glyph variants</dd>
</dl> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the Feature Params</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes the FeatureParams table to the output</p> <h3>Font::TTF::Features::Sset-&gt;<b>new()</b></h3>
<p>Creates a new FeatureParams object. Values for INFILE and OFFSET canbe passed as parameters</p> <h2>AUTHOR</h2>
<p>David Raymond &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
