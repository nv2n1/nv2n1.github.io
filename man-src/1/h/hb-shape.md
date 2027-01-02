---
title: "hb-shape(1)"
name: "hb-shape"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hb-shape/"
description: "hb-shape – Shape text with given font."
---

<p>hb-shape – Shape text with given font.</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>hb-shape [OPTION???] [FONT-FILE] [TEXT]</dd>
</dl>
<p>Shape text with given font.</p> <h3>Help Options:</h3>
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
<dt><b>--help-text</b></dt> 
<dd>Options for the input text</dd> 
<dt><b>--help-text-context</b></dt> 
<dd>Options for the input context text</dd> 
<dt><b>--help-shape</b></dt> 
<dd>Options for the shaping process</dd> 
<dt><b>--help-features</b></dt> 
<dd>Options for font features used</dd> 
<dt><b>--help-output</b></dt> 
<dd>Options for the destination &amp; form of the output</dd> 
<dt><b>--help-output-syntax</b></dt> 
<dd>Options for the syntax of the output</dd>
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
 
<dd>&quot;wght=500&quot; &quot;slnt=-7.5&quot;</dd></dl>
<p>Text options:</p>
<p>If no text is provided, standard input is used for input.</p>
<dl> 
<dt><b>--text</b>=<i>string</i></dt> 
<dd>Set input text</dd> 
<dt><b>--text-file</b>=<i>filename</i></dt> 
<dd>Set input text file-name</dd> 
<dt><b>-u</b>, <b>--unicodes</b>=<i>list</i> of hex numbers</dt> 
<dd>Set input Unicode codepoints</dd> 
<dt><b>--single-par</b></dt> 
<dd>Treat text as single paragraph</dd>
</dl> <h3>Textual context options:</h3>
<dl> 
<dt><b>--text-before</b>=<i>string</i></dt> 
<dd>Set text context before each line</dd> 
<dt><b>--text-after</b>=<i>string</i></dt> 
<dd>Set text context after each line</dd> 
<dt><b>--unicodes-before</b>=<i>list</i> of hex numbers</dt> 
<dd>Set Unicode codepoints context before each line</dd> 
<dt><b>--unicodes-after</b>=<i>list</i> of hex numbers</dt> 
<dd>Set Unicode codepoints context after each line</dd>
</dl> <h3>Shape options:</h3>
<dl> 
<dt><b>--shapers</b>=<i>comma-separated</i> list</dt> 
<dd>Set shapers to use (default: graphite2)</dd>
<dd>Supported shapers are: graphite2/ot/fallback</dd></dl>
<dl> 
<dt><b>--list-shapers</b></dt> 
<dd>List available shapers and quit</dd> 
<dt><b>--direction</b>=<i>ltr</i>/rtl/ttb/btt</dt> 
<dd>Set text direction (default: auto)</dd> 
<dt><b>--language</b>=<i>BCP</i> 47 tag</dt> 
<dd>Set text language (default: $LANG)</dd> 
<dt><b>--script</b>=<i>ISO-15924</i> tag</dt> 
<dd>Set text script (default: auto)</dd> 
<dt><b>--bot</b></dt> 
<dd>Treat text as beginning-of-paragraph</dd> 
<dt><b>--eot</b></dt> 
<dd>Treat text as end-of-paragraph</dd> 
<dt><b>--preserve-default-ignorables</b></dt> 
<dd>Preserve Default-Ignorable characters</dd> 
<dt><b>--remove-default-ignorables</b></dt> 
<dd>Remove Default-Ignorable characters</dd> 
<dt><b>--invisible-glyph</b></dt> 
<dd>Glyph value to replace Default-Ignorables with</dd> 
<dt><b>--not-found-glyph</b></dt> 
<dd>Glyph value to replace not-found characters with</dd> 
<dt><b>--not-found-variation-selector-glyph</b></dt> 
<dd>Glyph value to replace not-found variation-selector characters with</dd> 
<dt><b>--utf8-clusters</b></dt> 
<dd>Use UTF8 byte indices, not char indices</dd> 
<dt><b>--cluster-level</b>=<i>0</i>/1/2/3</dt> 
<dd>Cluster merging level (default: 0)</dd> 
<dt><b>--normalize-glyphs</b></dt> 
<dd>Rearrange glyph clusters in nominal order</dd> 
<dt><b>--unsafe-to-concat</b></dt> 
<dd>Produce unsafe-to-concat glyph flag</dd> 
<dt><b>--safe-to-insert-tatweel</b></dt> 
<dd>Produce safe-to-insert-tatweel glyph flag</dd> 
<dt><b>--glyphs</b></dt> 
<dd>Interpret input as glyph string</dd> 
<dt><b>--verify</b></dt> 
<dd>Perform sanity checks on shaping results</dd>
</dl> <h3>Features options:</h3>
<dl> 
<dt><b>--features</b>=<i>list</i></dt> 
<dd>Comma-separated list of font features</dd>
<dd>Features can be enabled or disabled, either globally or limited to specific character ranges. The format for specifying feature settings follows. All valid CSS font-feature-settings values other than 'normal' and the global values are also accepted, though not documented below. CSS string escapes are not supported. The range indices refer to the positions between Unicode characters, unless the <b>--utf8-clusters</b> is provided, in which case range indices refer to UTF-8 byte indices. The position before the first character is always 0.</dd></dl>
<dl> 
<dt>The format is Python-esque.</dt> 
<dd>Here is how it all works:</dd> 
<dt>Syntax:</dt> 
<dd>Value: Start: End:</dd>
<dd>Setting value:</dd></dl>
<dl> 
<dt>&quot;kern&quot;</dt> 
<dd>1 0 ??? # Turn feature on</dd> 
<dt>&quot;+kern&quot;</dt> 
<dd>1 0 ??? # Turn feature on</dd> 
<dt>&quot;-kern&quot;</dt> 
<dd>0 0 ??? # Turn feature off</dd> 
<dt>&quot;kern=0&quot;</dt> 
<dd>0 0 ??? # Turn feature off</dd> 
<dt>&quot;kern=1&quot;</dt> 
<dd>1 0 ??? # Turn feature on</dd> 
<dt>&quot;aalt=2&quot;</dt> 
<dd>2 0 ??? # Choose 2nd alternate</dd>
<dd>Setting index:</dd></dl>
<dl> 
<dt>&quot;kern[]&quot;</dt> 
<dd>1 0 ??? # Turn feature on</dd> 
<dt>&quot;kern[:]&quot;</dt> 
<dd>1 0 ??? # Turn feature on</dd> 
<dt>&quot;kern[5:]&quot;</dt> 
<dd>1 5 ??? # Turn feature on, partial</dd> 
<dt>&quot;kern[:5]&quot;</dt> 
<dd>1 0 5 # Turn feature on, partial</dd> 
<dt>&quot;kern[3:5]&quot;</dt> 
<dd>1 3 5 # Turn feature on, range</dd> 
<dt>&quot;kern[3]&quot;</dt> 
<dd>1 3 3+1 # Turn feature on, single char</dd>
<dd>Mixing it all:</dd></dl>
<dl> 
<dt>&quot;aalt[3:5]=2&quot; 2</dt> 
<dd>3 5 # Turn 2nd alternate on for range</dd>
</dl> <h3>Output destination &amp; format options:</h3>
<dl> 
<dt><b>-o</b>, <b>--output-file</b>=<i>filename</i></dt> 
<dd>Set output file-name (default: stdout)</dd> 
<dt><b>-O</b>, <b>--output-format</b>=<i>format</i></dt> 
<dd>Set output format</dd>
<dd>Supported output formats are: text/json</dd></dl> <h3>Output syntax:</h3>
<dl> 
 
<dd>text: [&lt;glyph name or index&gt;=&lt;glyph cluster index within input&gt;@&lt;horizontal displacement&gt;,&lt;vertical displacement&gt;+&lt;horizontal advance&gt;,&lt;vertical advance&gt;|...] json: [{&quot;g&quot;: &lt;glyph name or index&gt;, &quot;ax&quot;: &lt;horizontal advance&gt;, &quot;ay&quot;: &lt;vertical advance&gt;, &quot;dx&quot;: &lt;horizontal displacement&gt;, &quot;dy&quot;: &lt;vertical displacement&gt;, &quot;cl&quot;: &lt;glyph cluster index within input&gt;}, ...]</dd>
</dl> <h3>Output syntax options:</h3>
<dl> 
<dt><b>--show-text</b></dt> 
<dd>Prefix each line of output with its corresponding input text</dd> 
<dt><b>--show-unicode</b></dt> 
<dd>Prefix each line of output with its corresponding input codepoint(s)</dd> 
<dt><b>--show-line-num</b></dt> 
<dd>Prefix each line of output with its corresponding input line number</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Prefix each line of output with all of the above</dd> 
<dt><b>--no-glyph-names</b></dt> 
<dd>Output glyph indices instead of names</dd> 
<dt><b>--no-positions</b></dt> 
<dd>Do not output glyph positions</dd> 
<dt><b>--no-advances</b></dt> 
<dd>Do not output glyph advances</dd> 
<dt><b>--no-clusters</b></dt> 
<dd>Do not output cluster indices</dd> 
<dt><b>--show-extents</b></dt> 
<dd>Output glyph extents</dd> 
<dt><b>--show-flags</b></dt> 
<dd>Output glyph flags</dd> 
<dt><b>--ned</b></dt> 
<dd>No Extra Data; Do not output clusters or advances</dd> 
<dt><b>-V</b>, <b>--trace</b></dt> 
<dd>Output interim shaping results</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>Show version numbers</dd> 
<dt><b>-n</b>, <b>--num-iterations</b>=<i>N</i></dt> 
<dd>Run shaper N times (default: 1)</dd>
</dl>
<p>Shows results of shaping text with a given font in textual or JSON format.</p> <h2>EXIT CODES</h2>
<dl> 
 
<dd>0: Success.</dd> 
 
<dd>1: Option parsing failed.</dd> 
 
<dd>2: Failed loading font face.</dd> 
 
<dd>3: Operation failed.</dd> 
 
<dd>4: Failed setting font functions.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
 
<dd>HB_FACE_LOADER=face-loader; Overrides the default face loader.</dd> 
 
<dd>HB_FONT_FUNCS=font-funcs; Overrides the default font-funcs.</dd> 
 
<dd>HB_SHAPER_LIST=shaper-list; Overrides the default shaper list.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
 
<dd>hb-view(1), hb-shape(1), hb-subset(1), hb-info(1)</dd>
</dl>
<p>Find more information or report bugs at &lt;https://github.com/harfbuzz/harfbuzz&gt;</p>
