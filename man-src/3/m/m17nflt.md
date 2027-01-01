---
title: "m17nFLT(3)"
name: "m17nflt"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17nflt/"
description: "m17nFLT_-_FLT – – API provided by libm17n-flt.so"
---

<p>m17nFLT_-_FLT – - API provided by libm17n-flt.so</p>

 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct MFLTGlyph Type of information about a glyph. struct MFLTGlyphAdjustment Type of information about a glyph position adjustment. struct MFLTGlyphString Type of information about a glyph sequence. struct MFLTOtfSpec Type of specification of GSUB and GPOS OpenType tables. struct MFLTFont Type of font to be used by the FLT driver.</p><h3>Typedefs</h3><pre><code>typedef struct _MFLT MFLT
Type of FLT (Font Layout Table).</code></pre><h3>Functions</h3><p>MFLT * mflt_get (MSymbol name) Return an FLT object that has a specified name. MFLT * mflt_find (int c, MFLTFont *font) Find an FLT suitable for the specified character and font. const char * mflt_name (MFLT *flt) Return the name of an FLT. MCharTable * mflt_coverage (MFLT *flt) Return a coverage of a FLT. int mflt_run (MFLTGlyphString *gstring, int from, int to, MFLTFont *font, MFLT *flt) Layout characters with an FLT. MFLT * mdebug_dump_flt (MFLT *flt, int indent) Dump a Font Layout Table. void mflt_dump_gstring (MFLTGlyphString *gstring) Dump an MFLTGlyphString.</p><h3>Variables</h3><pre><code>int mflt_enable_new_feature
Flag to control several new OTF handling commands. int(* mflt_iterate_otf_feature )(struct _MFLTFont *font, MFLTOtfSpec *spec, int from, int to, unsigned char *table)
MSymbol(* mflt_font_id )(struct _MFLTFont *font)
int(* mflt_try_otf )(struct _MFLTFont *font, MFLTOtfSpec *spec, MFLTGlyphString *gstring, int from, int to)</code></pre><h2>Detailed Description</h2>
<p>API provided by libm17n-flt.so</p>

<p>FLT support for a window system.</p>
<p>This section defines the m17n FLT API concerning character layouting facility using FLT (Font Layout Table). The format of FLT is described in <b>mdbFLT</b>.</p>
 <h2>Data Structure Documentation</h2> <h3>MFLTGlyph</h3>
<p>Type of information about a glyph.</p>

<p><b>FIELD DOCUMENTATION:</b></p>
<p><b>int MFLTGlyph::c</b> Character code (Unicode) of the glyph.</p>
<p><b>unsigned int MFLTGlyph::code</b> Glyph ID of the glyph in the font.</p>
<p><b>int MFLTGlyph::from</b> Starting index of the run in <b>MFLTGlyphString</b> that is replaced by this glyph.</p>

<p><b>int MFLTGlyph::to</b> Ending index of the run in <b>MFLTGlyphString</b> that is replaced by this glyph.</p>

<p><b>int MFLTGlyph::xadv</b> Advance width for horizontal layout expressed in 26.6 fractional pixel format.</p>

<p><b>int MFLTGlyph::yadv</b> Advance height for vertical layout expressed in 26.6 fractional pixel format.</p>

<p><b>int MFLTGlyph::ascent</b> Ink metrics of the glyph expressed in 26.6 fractional pixel format.</p>

<p><b>int MFLTGlyph::descent</b></p>

<p><b>int MFLTGlyph::lbearing</b></p>

<p><b>int MFLTGlyph::rbearing</b></p>

<p><b>int MFLTGlyph::xoff</b> Horizontal and vertical adjustments for the glyph positioning expressed in 26.6 fractional pixel format.</p>

<p><b>int MFLTGlyph::yoff</b></p>

<p><b>unsigned MFLTGlyph::encoded</b> Flag to tell whether the member &lt;code&gt; has already been set to a glyph ID in the font.</p>

<p><b>unsigned MFLTGlyph::measured</b> Flag to tell if the metrics of the glyph (members &lt;xadv&gt; thru &lt;rbearing&gt;) are already calculated.</p>

<p><b>unsigned MFLTGlyph::adjusted</b> Flag to tell if the metrics of the glyph is adjusted, i.e. &lt;xadv&gt; or &lt;yadv&gt; is different from the normal size, or &lt;xoff&gt; or &lt;yoff&gt; is nonzero.</p>

<p><b>unsigned MFLTGlyph::internal</b> For m17n-lib's internal use only.</p>
 <h3>MFLTGlyphAdjustment</h3>
<p>Type of information about a glyph position adjustment.</p>

<p><b>FIELD DOCUMENTATION:</b></p>
<p><b>int MFLTGlyphAdjustment::xadv</b> Adjustments for advance width for horizontal layout and advance height for vertical layout expressed in 26.6 fractional pixel format.</p>

<p><b>int MFLTGlyphAdjustment::yadv</b></p>

<p><b>int MFLTGlyphAdjustment::xoff</b> Horizontal and vertical adjustments for glyph positioning expressed in 26.6 fractional pixel format.</p>

<p><b>int MFLTGlyphAdjustment::yoff</b></p>

<p><b>short MFLTGlyphAdjustment::back</b> Number of glyphs to go back for drawing a glyph.</p>
<p><b>unsigned MFLTGlyphAdjustment::advance_is_absolute</b> If nonzero, the member &lt;xadv&gt; and &lt;yadv&gt; are absolute, i.e., they should not be added to a glyph's origianl advance width and height.</p>

<p><b>unsigned MFLTGlyphAdjustment::set</b> Should be set to 1 if at least one of the other members has a nonzero value.</p>

 <h3>MFLTGlyphString</h3>
<p>Type of information about a glyph sequence.</p>

<p><b>FIELD DOCUMENTATION:</b></p>
<p><b>int MFLTGlyphString::glyph_size</b> The actual byte size of elements of the array pointed by the member <b>glyphs</b>. It must be equal to or greater than 'sizeof (MFLTGlyph)'.</p>

<p><b></b><b>MFLTGlyph</b><b>* MFLTGlyphString::glyphs</b><b></b> <b>Array of glyphs.</b></p>
<p><b>int MFLTGlyphString::allocated</b> Number of elements allocated in <b>glyphs</b>.</p>
<p><b>int MFLTGlyphString::used</b> Number of elements in <b>glyphs</b> in use.</p>
<p><b>unsigned int MFLTGlyphString::r2l</b> Flag to tell if the glyphs should be drawn from right-to-left or not.</p>

 <h3>MFLTOtfSpec</h3>
<p>Type of specification of GSUB and GPOS OpenType tables.</p>

<p><b>FIELD DOCUMENTATION:</b></p>
<p><b>MSymbol MFLTOtfSpec::sym</b> Unique symbol representing the spec. This is the same as the <b>OTF-SPEC</b> of the FLT.</p>

<p><b>unsigned int MFLTOtfSpec::script</b> Tags for script and language system.</p>
<p><b>unsigned int MFLTOtfSpec::langsys</b></p>

<p><b>unsigned int* MFLTOtfSpec::features[2]</b> Array of GSUB (1st element) and GPOS (2nd element) feature tag arrays. Each array is terminated by 0. It may be NULL if there is no feature to specify.</p>
<p>(1) The case of using this information for selecting which features to apply to a glyph string. If the array is NULL, apply no feature. If the first element is 0xFFFFFFFF, apply all available features except for what appear in the second and following elements (if any). Otherwise, apply all listed features.</p>
<p>(2) The case of using this information for checking if a a font can be drived by a specific FLT. If the array is NULL, the font should not have any features. Otherwize, the font should have all features before 0xFFFFFFFF element (if any) and should not have any features after that element.</p>

 <h3>MFLTFont</h3>
<p>Type of font to be used by the FLT driver.</p>

<p><b>FIELD DOCUMENTATION:</b></p>
<p><b>MSymbol MFLTFont::family</b> Family name of the font. It may be <b>Mnil</b> if the family name is not important in finding a Font Layout Table suitable for the font (for instance, in the case that the font is an OpenType font).</p>

<p><b>int MFLTFont::x_ppem</b> Horizontal font sizes in pixels per EM.</p>
<p><b>int MFLTFont::y_ppem</b> Vertical font sizes in pixels per EM.</p>
<p><b>int(* MFLTFont::get_glyph_id) (struct _MFLTFont *font, </b><b>MFLTGlyphString</b><b> *gstring, int from, int to)</b><b></b> <b>Callback function to get glyph IDs for glyphs between FROM (inclusive) and TO (exclusive) of GSTRING. If the member &lt;encoded&gt; of a glyph is zero, the member &lt;code&gt; of that glyph is a character code. The function must convert it to the glyph ID of FONT.</b></p>

<p><b>int(* MFLTFont::get_metrics) (struct _MFLTFont *font, </b><b>MFLTGlyphString</b><b> *gstring, int from, int to)</b><b></b> <b>Callback function to get metrics of glyphs between FROM (inclusive) and TO (exclusive) of GSTRING. If the member &lt;measured&gt; of a glyph is zero, the function must set the members &lt;xadv&gt;, &lt;yadv&gt;, &lt;ascent&gt;, &lt;descent&gt;, &lt;lbearing&gt;, and &lt;rbearing&gt; of the glyph.</b></p>

<p><b>int(* MFLTFont::check_otf) (struct _MFLTFont *font, </b><b>MFLTOtfSpec</b><b> *spec)</b><b></b> <b>Callback function to check if the font has OpenType GSUB/GPOS features for a specific script/language. The function must return 1, if the font satisfies SPEC, or 0. It must be NULL if the font does not have OpenType tables.</b></p>

<p><b>int(* MFLTFont::drive_otf) (struct _MFLTFont *font, </b><b>MFLTOtfSpec</b><b> *spec, </b><b>MFLTGlyphString</b><b> *in, int from, int to, </b><b>MFLTGlyphString</b><b> *out, </b><b>MFLTGlyphAdjustment</b><b> *adjustment)</b><b></b> <b>Callback function to apply OpenType features in SPEC to glyphs between FROM (inclusive) and TO (exclusive) of IN. The resulting glyphs are appended to the tail of OUT. If OUT does not have a room to store all the resulting glyphs, it must return -2. It must be NULL if the font does not have OpenType tables.</b></p>

<p><b>void* MFLTFont::internal</b> For m17n-lib's internal use only. It should be initialized to NULL.</p>

 <h2>Typedef Documentation</h2> <h3>typedef struct _MFLT <b>MFLT</b></h3>
<p>Type of FLT (Font Layout Table). The type <b>MFLT</b> is for an FLT object. Its internal structure is concealed from application programs.</p>
 <h2>Variable Documentation</h2> <h3>int mflt_enable_new_feature</h3>
<p>Flag to control several new OTF handling commands. If the variable mflt_enable_new_feature is nonzero, the function <b>mflt_run()</b> can drive a Font Layout Table that contains the new OTF-related commands ':otf?' and/or OTF feature specification in a category table.</p>
 <h3>int(* mflt_iterate_otf_feature) (struct _MFLTFont *font, <b>MFLTOtfSpec</b> *spec, int from, int to, unsigned char *table) (struct _MFLTFont * font, <b>MFLTOtfSpec</b> * spec, int from, int to, unsigned char * table)</h3> <h3>MSymbol(* mflt_font_id) (struct _MFLTFont *font) (struct _MFLTFont * font)</h3> <h3>int(* mflt_try_otf) (struct _MFLTFont *font, <b>MFLTOtfSpec</b> *spec, <b>MFLTGlyphString</b> *gstring, int from, int to) (struct _MFLTFont * font, <b>MFLTOtfSpec</b> * spec, <b>MFLTGlyphString</b> * gstring, int from, int to)</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
