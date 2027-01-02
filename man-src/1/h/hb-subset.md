---
title: "hb-subset(1)"
name: "hb-subset"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hb-subset/"
description: "hb-subset – Subset font to specification."
---

<p>hb-subset – Subset font to specification.</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>hb-subset [OPTION???] [FONT-FILE] [TEXT]</dd>
</dl>
<p>Subset font to specification.</p> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-face</b></dt> 
<dd>Options for the font face</dd> 
<dt><b>--help-subset-glyphset</b></dt> 
<dd>Subsetting glyph-set options</dd> 
<dt><b>--help-subset-other</b></dt> 
<dd>Subsetting other options</dd> 
<dt><b>--help-subset-flags</b></dt> 
<dd>Subsetting boolean options</dd> 
<dt><b>--help-output</b></dt> 
<dd>Options for the destination &amp; form of the output</dd>
</dl> <h3>Font-face options:</h3>
<dl> 
<dt><b>--font-file</b>=<i>filename</i></dt> 
<dd>Set font file-name</dd> 
<dt><b>-y</b>, <b>--face-index</b>=<i>index</i></dt> 
<dd>Set face index (default: 0)</dd> 
<dt><b>--face-loader</b>=<i>loader</i></dt> 
<dd>Set face loader to use (default: ot)</dd>
<dd>Supported face loaders are: ot/ft</dd></dl>
<dl> 
<dt><b>--list-face-loaders</b></dt> 
<dd>List available face loaders and quit</dd>
</dl> <h3>Subset glyph-set option:</h3>
<dl> 
<dt><b>-g</b>, <b>--gids</b>=<i>list</i> of glyph indices/ranges or *</dt> 
<dd>Specify glyph IDs or ranges to include in the subset. Use <b>--gids-=</b>... to subtract codepoints from the current set.</dd> 
<dt><b>--gids-file</b>=<i>filename</i></dt> 
<dd>Specify file to read glyph IDs or ranges from</dd> 
<dt><b>--glyphs</b>=<i>list</i> of glyph names or *</dt> 
<dd>Specify glyph names to include in the subset. Use <b>--glyphs-=</b>... to subtract glyphs from the current set.</dd> 
<dt><b>--glyphs-file</b>=<i>filename</i></dt> 
<dd>Specify file to read glyph names from</dd> 
<dt><b>-t</b>, <b>--text</b>=<i>string</i></dt> 
<dd>Specify text to include in the subset. Use <b>--text-=</b>... to subtract codepoints from the current set.</dd> 
<dt><b>--text-file</b>=<i>filename</i></dt> 
<dd>Specify file to read text from</dd> 
<dt><b>-u</b>, <b>--unicodes</b>=<i>list</i> of hex numbers/ranges or *</dt> 
<dd>Specify Unicode codepoints or ranges to include in the subset. Use * to include all codepoints. <b>--unicodes-=</b>... can be used to subtract codepoints from the current set. For example: <b>--unicodes=</b>* <b>--unicodes-</b>=<i>41</i>,42,43 would create a subset with all codepoints except for 41, 42, 43.</dd> 
<dt><b>--unicodes-file</b>=<i>filename</i></dt> 
<dd>Specify file to read Unicode codepoints or ranges from</dd>
</dl> <h3>Subset other option:</h3>
<dl> 
<dt><b>--gid-map</b>=<i>List</i> of pairs old_gid1:new_gid1,old_gid2:new_gid2,...</dt> 
<dd>Specify a glyph mapping to use, any unmapped gids will be automatically assigned.</dd> 
<dt><b>--name-IDs</b>=<i>list</i> of int numbers or *</dt> 
<dd>Subset specified nameids. Use <b>--name-IDs-=</b>... to subtract from the current set.</dd> 
<dt><b>--name-languages</b>=<i>list</i> of int numbers or *</dt> 
<dd>Subset nameRecords with specified language IDs. Use <b>--name-languages-=</b>... to subtract from the current set.</dd> 
<dt><b>--layout-features</b>=<i>list</i> of string table tags or *</dt> 
<dd>Specify set of layout feature tags that will be preserved. Use <b>--layout-features-=</b>... to subtract from the current set.</dd> 
<dt><b>--layout-scripts</b>=<i>list</i> of string table tags or *</dt> 
<dd>Specify set of layout script tags that will be preserved. Use <b>--layout-scripts-=</b>... to subtract from the current set.</dd> 
<dt><b>--drop-tables</b>=<i>list</i> of string table tags or *</dt> 
<dd>Drop the specified tables. Use <b>--drop-tables-=</b>... to subtract from the current set.</dd> 
<dt><b>--variations</b>=<i>list</i> of comma separated axis-locations.</dt> 
<dd>(Partially|Fully) Instantiate a variable font. A location consists of the tag of a variation axis, followed by '=', followed by a number or the literal string 'drop'. For example: <b>--variations=</b>&quot;wdth=100 wght=200&quot; or <b>--variations=</b>&quot;wdth=drop&quot;</dd>
</dl> <h3>Subset boolean option:</h3>
<dl> 
<dt><b>--keep-everything</b></dt> 
<dd>Keep everything by default. Options after this can override the operation.</dd> 
<dt><b>--no-hinting</b></dt> 
<dd>Whether to drop hints</dd> 
<dt><b>--retain-gids</b></dt> 
<dd>If set don't renumber glyph ids in the subset.</dd> 
<dt><b>--desubroutinize</b></dt> 
<dd>Remove CFF/CFF2 use of subroutines</dd> 
<dt><b>--name-legacy</b></dt> 
<dd>Keep legacy (non-Unicode) 'name' table entries</dd> 
<dt><b>--set-overlaps-flag</b></dt> 
<dd>Set the overlaps flag on each glyph.</dd> 
<dt><b>--notdef-outline</b></dt> 
<dd>Keep the outline of '.notdef' glyph</dd> 
<dt><b>--no-prune-unicode-ranges</b></dt> 
<dd>Don't change the 'OS/2 ulUnicodeRange*' bits.</dd> 
<dt><b>--no-layout-closure</b></dt> 
<dd>Don't perform glyph closure for layout substitution (GSUB).</dd> 
<dt><b>--no-bidi-closure</b></dt> 
<dd>Don't perform bidi closure (adding mirrored variants) for input codepoints.</dd> 
<dt><b>--glyph-names</b></dt> 
<dd>Keep PS glyph names in TT-flavored fonts.</dd> 
<dt><b>--passthrough-tables</b></dt> 
<dd>Do not drop tables that the tool does not know how to subset.</dd> 
<dt><b>--preprocess</b></dt> 
<dd>If set preprocesses the face with the add accelerator option before actually subsetting.</dd> 
<dt><b>--optimize</b></dt> 
<dd>Perform IUP delta optimization on the resulting gvar table's deltas</dd>
</dl> <h3>Output destination &amp; format options:</h3>
<dl> 
<dt><b>-o</b>, <b>--output-file</b>=<i>filename</i></dt> 
<dd>Set output file-name (default: stdout)</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>Show version numbers</dd> 
<dt><b>-n</b>, <b>--num-iterations</b>=<i>N</i></dt> 
<dd>Run subsetter N times (default: 1)</dd>
</dl>
<p>Subsets font file to a specified set of glyphs, Unicode codepoints, or text, design-space limiting, and other reductions.</p> <h2>EXIT CODES</h2>
<dl> 
 
<dd>0: Success.</dd> 
 
<dd>1: Option parsing failed.</dd> 
 
<dd>2: Failed loading font face.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
 
<dd>HB_FACE_LOADER=face-loader; Overrides the default face loader.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
 
<dd>hb-view(1), hb-shape(1), hb-subset(1), hb-info(1)</dd>
</dl>
<p>Find more information or report bugs at &lt;https://github.com/harfbuzz/harfbuzz&gt;</p>
