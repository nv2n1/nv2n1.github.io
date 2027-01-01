---
title: "Font::TTF::OldMort(3)"
name: "font-ttf-oldmort"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-oldmort/"
description: "Font::TTF::OldMort – Glyph Metamorphosis table in a font"
---

<p>Font::TTF::OldMort – Glyph Metamorphosis table in a font</p>  <h2>INSTANCE VARIABLES</h2>
<dl> 
<dt>version</dt> 
<dd>table version number (Fixed: currently 1.0)</dd> 
<dt>chains</dt> 
<dd>list of metamorphosis chains, each of which has its own fields:</dd>
</dl> <dl> 
<dt>defaultFlags</dt> 
<dd>chain's default subfeature flags (UInt32)</dd> 
<dt>featureEntries</dt> 
<dd>list of feature entries, each of which has fields:</dd>
</dl> <dl> 
<dt>type</dt> 
 
<dt>setting</dt> 
 
<dt>enable</dt> 
 
<dt>disable</dt> 

</dl> 
<dl> 
<dt>subtables</dt> 
<dd>list of metamorphosis subtables, each of which has fields:</dd>
</dl> <dl> 
<dt>type</dt> 
<dd>subtable type (0: rearrangement; 1: contextual substitution; 2: ligature; 4: non-contextual substitution; 5: insertion)</dd> 
<dt>direction</dt> 
<dd>processing direction ('LR' or 'RL')</dd> 
<dt>orientation</dt> 
<dd>applies to text in which orientation ('VH', 'V', or 'H')</dd> 
<dt>subFeatureFlags</dt> 
<dd>the subfeature flags controlling whether the table is used (UInt32)</dd>
</dl> <p>Further fields depend on the type of subtable:</p>

<p>Rearrangement table:</p><dl> 
<dt>classes</dt> 
<dd>array of lists of glyphs</dd> 
<dt>states</dt> 
<dd>array of arrays of hashes{'nextState', 'flags'}</dd>
</dl> <p>Contextual substitution table:</p>
<dl> 
<dt>classes</dt> 
<dd>array of lists of glyphs</dd> 
<dt>states</dt> 
<dd>array of array of hashes{'nextState', 'flags', 'actions'}, where &quot;actions&quot; is an array of two elements which are offsets to be added to [marked, current] glyph to get index into &quot;mappings&quot; (or &quot;undef&quot; if no mapping to be applied)</dd> 
<dt>mappings</dt> 
<dd>list of glyph codes mapped to through the state table mappings</dd>
</dl> <p>Ligature table:</p>
<p>Non-contextual substitution table:</p>
<p>Insertion table:</p>   <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the table into memory</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes the table to a file either from memory or by copying</p> <h3>$t-&gt;print($fh)</h3>
<p>Prints a human-readable representation of the table</p> <h2>BUGS</h2>
<p>None known</p> <h2>AUTHOR</h2>
<p>Jonathan Kew &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
