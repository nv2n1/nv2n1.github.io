---
title: "Font::TTF::GrFeat(3)"
name: "font-ttf-grfeat"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-grfeat/"
description: "Font::TTF::GrFeat – Graphite Font Features"
---

<p>Font::TTF::GrFeat – Graphite Font Features</p>  <h2>INSTANCE VARIABLES</h2>
<dl> 
<dt>version</dt> 
 
<dt>features</dt> 
<dd>An array of hashes of the following form</dd>
</dl> <dl> 
<dt>feature</dt> 
<dd>feature id number</dd> 
<dt>name</dt> 
<dd>name index in name table</dd> 
<dt>exclusive</dt> 
<dd>exclusive flag</dd> 
<dt>default</dt> 
<dd>the default setting number</dd> 
<dt>settings</dt> 
<dd>hash of setting number against name string index</dd>
</dl>  <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the features from the TTF file into memory</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes the features to a TTF file</p> <h3>$t-&gt;<b>minsize()</b></h3>
<p>Returns the minimum size this table can be. If it is smaller than this, then the table must be bad and should be deleted or whatever.</p> <h3>$t-&gt;print($fh)</h3>
<p>Prints a human-readable representation of the table</p> <h3>$t-&gt;tag_to_num ($feat_str)</h3>
<p>Convert an alphanumeric feature id tag (string) to a number (32-bit). Tags are normally 4 chars. Graphite ignores space padding if it is present, so we do the same here.</p> <h3>$t-&gt;num_to_tag ($feat_num)</h3>
<p>Convert a feature id number (32-bit) back to a tag (string). Trailing space or null padding is removed. Feature id numbers that do not represent alphanumeric tags are returned unchanged.</p> <h2>BUGS</h2>
<p>The version 1 Feat table ends with a feature (id 1) named NoName with zero settings but with an offset to the last entry in the setting array. This last setting has id 0 and an invalid name id. This last feature is changed to have one setting.</p> <h2>AUTHOR</h2>
<p>Alan Ward (derived from Jonathan Kew's Feat.pm).</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
