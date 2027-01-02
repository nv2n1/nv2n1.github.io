---
title: "hb-info(1)"
name: "hb-info"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hb-info/"
description: "hb-info – Query font information."
---

<p>hb-info – Query font information.</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>hb-info [OPTION???] [FONT-FILE]</dd>
</dl>
<p>Query font information.</p> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-face</b></dt> 
<dd>Options for the font face</dd> 
<dt><b>--help-font</b></dt> 
<dd>Options for the font instance</dd> 
<dt><b>--help-variations</b></dt> 
<dd>Options for font variations used</dd> 
<dt><b>--help-misc</b></dt> 
<dd>Miscellaneous options affecting queries</dd> 
<dt><b>--help-query</b></dt> 
<dd>Options to query the font instance</dd>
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
</dl> <h3>Font-instance options:</h3>
<dl> 
<dt><b>--font-size</b>=<i>1</i>/2 integers or 'upem'</dt> 
<dd>Font size (default: upem)</dd> 
<dt><b>--font-ppem</b>=<i>1</i>/2 integers</dt> 
<dd>Set x,y pixels per EM (default: 0; disabled)</dd> 
<dt><b>--font-ptem</b>=<i>point-size</i></dt> 
<dd>Set font point-size (default: 0; disabled)</dd> 
<dt><b>--font-bold</b>=<i>1</i>/2 numbers; eg. 0.05</dt> 
<dd>Set synthetic bold (default: 0)</dd> 
<dt><b>--font-grade</b>=<i>1</i>/2 numbers; eg. 0.05</dt> 
<dd>Set synthetic grade (default: 0)</dd> 
<dt><b>--font-slant</b>=<i>slant</i> ratio; eg. 0.2</dt> 
<dd>Set synthetic slant (default: 0)</dd> 
<dt><b>--font-funcs</b>=<i>impl</i></dt> 
<dd>Set font functions implementation to use (default: ot)</dd>
<dd>Supported font function implementations are: ot/ft</dd></dl>
<dl> 
<dt><b>--list-font-funcs</b></dt> 
<dd>List available font functions and quit</dd> 
<dt><b>--ft-load-flags</b>=<i>integer</i></dt> 
<dd>Set FreeType load-flags (default: 2)</dd>
</dl> <h3>Variations options:</h3>
<dl> 
<dt><b>--named-instance</b>=<i>index</i></dt> 
<dd>Set named-instance index (default: none)</dd> 
<dt><b>--variations</b>=<i>list</i></dt> 
<dd>Comma-separated list of font variations</dd>
<dd>Variations are set globally. The format for specifying variation settings follows. All valid CSS font-variation-settings values other than 'normal' and 'inherited' are also accepted, though, not documented below.</dd> 
 
<dd>The format is a tag, optionally followed by an equals sign, followed by a number. For example:</dd> 
 
<dd>&quot;wght=500&quot; &quot;slnt=-7.5&quot;</dd></dl> <h3>Miscellaneous options:</h3>
<dl> 
<dt><b>--direction</b>=<i>ltr</i>/rtl/ttb/btt</dt> 
<dd>Set direction (default: ltr)</dd> 
<dt><b>--script</b>=<i>ISO-15924</i> tag; eg. 'Latn'</dt> 
<dd>Set script (default: none)</dd> 
<dt><b>--language</b>=<i>BCP</i> 47 tag; eg. 'en'</dt> 
<dd>Set language (default: $LANG)</dd> 
<dt><b>--ot-script</b>=<i>tag</i>; eg. 'latn'</dt> 
<dd>Set OpenType script tag (default: none)</dd> 
<dt><b>--ot-language</b>=<i>tag</i>; eg. 'ENG'</dt> 
<dd>Set OpenType language tag (default: none)</dd>
</dl> <h3>Query options:</h3>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Show everything</dd> 
<dt><b>--show-all</b></dt> 
<dd>Show all short information (default)</dd> 
<dt><b>--show-face-count</b></dt> 
<dd>Show face count</dd> 
<dt><b>--show-family</b></dt> 
<dd>Show family name</dd> 
<dt><b>--show-subfamily</b></dt> 
<dd>Show subfamily name</dd> 
<dt><b>--show-unique-name</b></dt> 
<dd>Show unique name</dd> 
<dt><b>--show-full-name</b></dt> 
<dd>Show full name</dd> 
<dt><b>--show-postscript-name</b></dt> 
<dd>Show Postscript name</dd> 
<dt><b>--show-version</b></dt> 
<dd>Show version</dd> 
<dt><b>--show-technology</b></dt> 
<dd>Show technology</dd> 
<dt><b>--show-unicode-count</b></dt> 
<dd>Show Unicode count</dd> 
<dt><b>--show-glyph-count</b></dt> 
<dd>Show glyph count</dd> 
<dt><b>--show-upem</b></dt> 
<dd>Show Units-Per-EM</dd> 
<dt><b>--show-extents</b></dt> 
<dd>Show extents</dd> 
<dt><b>--get-name</b>=<i>name</i> id; eg. '13'</dt> 
<dd>Get name</dd> 
<dt><b>--get-style</b>=<i>style</i> tag; eg. 'wght'</dt> 
<dd>Get style</dd> 
<dt><b>--get-metric</b>=<i>metric</i> tag; eg. 'hasc'</dt> 
<dd>Get metric</dd> 
<dt><b>--get-baseline</b>=<i>baseline</i> tag; eg. 'hang'</dt> 
<dd>Get baseline</dd> 
<dt><b>--get-meta</b>=<i>tag</i> tag; eg. 'dlng'</dt> 
<dd>Get meta information</dd> 
<dt><b>--get-table</b>=<i>table</i> tag; eg. 'cmap'</dt> 
<dd>Get font table</dd> 
<dt><b>--list-all</b></dt> 
<dd>List all long information</dd> 
<dt><b>--list-names</b></dt> 
<dd>List names</dd> 
<dt><b>--list-style</b></dt> 
<dd>List style</dd> 
<dt><b>--list-metrics</b></dt> 
<dd>List metrics</dd> 
<dt><b>--list-baselines</b></dt> 
<dd>List baselines</dd> 
<dt><b>-l</b>, <b>--list-tables</b></dt> 
<dd>List tables</dd> 
<dt><b>--list-unicodes</b></dt> 
<dd>List characters</dd> 
<dt><b>--list-glyphs</b></dt> 
<dd>List glyphs</dd> 
<dt><b>--list-scripts</b></dt> 
<dd>List layout scripts</dd> 
<dt><b>--list-features</b></dt> 
<dd>List layout features</dd> 
<dt><b>--list-variations</b></dt> 
<dd>List variations</dd> 
<dt><b>--list-palettes</b></dt> 
<dd>List color palettes</dd> 
<dt><b>--list-meta</b></dt> 
<dd>List meta information</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Generate machine-readable output</dd> 
<dt><b>--version</b></dt> 
<dd>Show version numbers</dd>
</dl>
<p>Queries font file for various information. If no query option is specified, <b>--show-all</b> is assumed.</p> <h2>EXIT CODES</h2>
<dl> 
 
<dd>0: Success.</dd> 
 
<dd>1: Option parsing failed.</dd> 
 
<dd>2: Failed loading font face.</dd> 
 
<dd>4: Failed setting font functions.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
 
<dd>HB_FACE_LOADER=face-loader; Overrides the default face loader.</dd> 
 
<dd>HB_FONT_FUNCS=font-funcs; Overrides the default font-funcs.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
 
<dd>hb-view(1), hb-shape(1), hb-subset(1), hb-info(1)</dd>
</dl>
<p>Find more information or report bugs at &lt;https://github.com/harfbuzz/harfbuzz&gt;</p>
