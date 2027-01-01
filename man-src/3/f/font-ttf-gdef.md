---
title: "Font::TTF::GDEF(3)"
name: "font-ttf-gdef"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-gdef/"
description: "Font::TTF::GDEF – Opentype GDEF table support"
---

<p>Font::TTF::GDEF – Opentype GDEF table support</p> <h2>DESCRIPTION</h2>
<p>The GDEF table contains various global lists of information which are apparantly used in other places in an OpenType renderer. But precisely where is open to speculation...</p> <h2>INSTANCE VARIABLES</h2>
<p>There are up to 5 tables in the GDEF table, each with their own structure:</p>
<dl> 
<dt>GLYPH</dt> 
<dd>This is an Font::TTF::Coverage Class Definition table containing information as to what type each glyph is.</dd> 
<dt>ATTACH</dt> 
<dd>The attach table consists of a coverage table and then attachment points for each glyph in the coverage table:</dd>
</dl> <dl> 
<dt>COVERAGE</dt> 
<dd>This is a coverage table</dd> 
<dt>POINTS</dt> 
<dd>This is an array of point elements. Each element is an array of curve points corresponding to the attachment points on that glyph. The order of the curve points in the array corresponds to the attachment point number specified in the MARKS coverage table (see below).</dd>
</dl> 
<dl> 
<dt>LIG</dt> 
<dd>This contains the ligature caret positioning information for ligature glyphs</dd>
</dl> <dl> 
<dt>COVERAGE</dt> 
<dd>A coverage table to say which glyphs are ligatures</dd> 
<dt>LIGS</dt> 
<dd>An array of elements for each ligature. Each element is an array of information for each caret position in the ligature (there being number of components - 1 of these, generally)</dd>
</dl> <dl> 
<dt>FMT</dt> 
<dd>This is the format of the information and is important to provide the semantics for the value. This value must be set correctly before output</dd> 
<dt>VAL</dt> 
<dd>The value which has meaning according to FMT</dd> 
<dt>DEVICE</dt> 
<dd>For FMT = 3, a device table is also referenced which is stored here</dd>
</dl>  
<dl> 
<dt>MARKS</dt> 
<dd>This class definition table defines the classes of mark glyphs that can be selected for processing using the MarkAttachmentType field of lookup FLAG words.</dd> 
<dt>MARKSETS</dt> 
<dd>Contains an array of coverage tables indexed by the FILTER value of a lookup.</dd>
</dl> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the table into the data structure</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes out this table.</p> <h3>$t-&gt;<b>minsize()</b></h3>
<p>Returns the minimum size this table can be. If it is smaller than this, then the table must be bad and should be deleted or whatever.</p> <h3>$t-&gt;update</h3>
<p>Sort COVERAGE tables.</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
